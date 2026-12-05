/* nogate_batch: same engine, --batch listfile processes many blocks.bin with one wordlist load.
 * listfile lines: <blocks.bin> <expected_total>
 * prints per job: JOB <path> HIT|MISS DONE a b
 * Never prints phrases. FOUND path is argv.
 * v2 (5 Dec 2026): chain node computed once per phrase and reused across the gap; derive failures counted
 * (atomic) and printed as "FAILS <job> n" after each JOB line (single-template mode: "FAILS n" before DONE).
 */
/* nogate_c: full BIP84 address derivation over every template combination.
 * No clue-9 gate. Never prints a phrase. On hit: writes FOUND_SECRET (arg) and "HIT\n".
 * usage: ./nogate_c blocks.bin english.txt target_h160_hex win_idx gap found_path
 * blocks.bin format matches hunt.py run_fast packing (nl, base[4], sc, expected[8], lists).
 * sc/expected ignored. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <openssl/evp.h>
#include <openssl/hmac.h>
#include <secp256k1.h>

typedef struct { uint32_t n; uint64_t *v; } List;
static List *lists; static uint32_t nl;
static uint64_t base[4];
static uint64_t outer_total; static volatile uint64_t outer_done;
static volatile int g_hit = 0;
static volatile uint64_t g_fail = 0; /* derive failures (atomic), reported as a FAILS line */
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static int nthreads;
static char *words[2048];
static int win_idx;
static int gap;
static uint8_t target_h160[20];
static char found_path[512];
static secp256k1_context *ctx;

static int bech_hex(const char *s, uint8_t *out, int n) {
    for (int i = 0; i < n; i++) {
        unsigned v;
        if (sscanf(s + 2*i, "%2x", &v) != 1) return -1;
        out[i] = (uint8_t)v;
    }
    return 0;
}

static void load_words(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "open english: %s\n", strerror(errno)); exit(2); }
    char buf[64];
    for (int i = 0; i < 2048; i++) {
        if (!fgets(buf, sizeof buf, f)) { fprintf(stderr, "short wordlist\n"); exit(2); }
        size_t n = strlen(buf); while (n && (buf[n-1]=='\n'||buf[n-1]=='\r')) buf[--n]=0;
        words[i] = strdup(buf);
    }
    fclose(f);
}

/* RIPEMD160 via OpenSSL EVP */
static void hash160(const uint8_t *in, size_t inlen, uint8_t out[20]) {
    uint8_t sha[32];
    EVP_MD_CTX *c = EVP_MD_CTX_new();
    EVP_DigestInit_ex(c, EVP_sha256(), NULL);
    EVP_DigestUpdate(c, in, inlen);
    EVP_DigestFinal_ex(c, sha, NULL);
    EVP_DigestInit_ex(c, EVP_ripemd160(), NULL);
    EVP_DigestUpdate(c, sha, 32);
    EVP_DigestFinal_ex(c, out, NULL);
    EVP_MD_CTX_free(c);
}

static void hmac_sha512(const uint8_t *key, size_t klen, const uint8_t *data, size_t dlen, uint8_t out[64]) {
    unsigned int len = 64;
    HMAC(EVP_sha512(), key, (int)klen, data, dlen, out, &len);
}

static void pbkdf2_mnemonic(const char *mn, uint8_t seed[64]) {
    PKCS5_PBKDF2_HMAC(mn, (int)strlen(mn), (const unsigned char *)"mnemonic", 8, 2048, EVP_sha512(), 64, seed);
}

/* ser256 big-endian */
static void ser256(uint8_t out[32], const uint8_t in[32]) { memcpy(out, in, 32); }

static int ckd(uint8_t k[32], uint8_t c[32], uint32_t i) {
    uint8_t data[37], I[64];
    if (i & 0x80000000u) {
        data[0] = 0;
        memcpy(data + 1, k, 32);
        data[33] = (i >> 24) & 0xff; data[34] = (i >> 16) & 0xff;
        data[35] = (i >> 8) & 0xff; data[36] = i & 0xff;
        hmac_sha512(c, 32, data, 37, I);
    } else {
        secp256k1_pubkey pub;
        if (!secp256k1_ec_pubkey_create(ctx, &pub, k)) return -1;
        size_t outlen = 33;
        if (!secp256k1_ec_pubkey_serialize(ctx, data, &outlen, &pub, SECP256K1_EC_COMPRESSED)) return -1;
        data[33] = (i >> 24) & 0xff; data[34] = (i >> 16) & 0xff;
        data[35] = (i >> 8) & 0xff; data[36] = i & 0xff;
        hmac_sha512(c, 32, data, 37, I);
    }
    /* k' = parse256(IL) + k  (mod n) via secp256k1_ec_seckey_tweak_add */
    uint8_t kn[32];
    memcpy(kn, k, 32);
    if (!secp256k1_ec_seckey_tweak_add(ctx, kn, I)) return -1;
    memcpy(k, kn, 32);
    memcpy(c, I + 32, 32);
    return 0;
}

/* v2 (5 Dec 2026): seed reuse. PBKDF2 + master + m/84'/0'/0'/0 once per phrase,
 * then one CKD + hash160 per address index. Same results as the old derive_h160. */
static int derive_chain(const char *mn, uint8_t k[32], uint8_t c[32]) {
    uint8_t seed[64], I[64];
    pbkdf2_mnemonic(mn, seed);
    hmac_sha512((const uint8_t *)"Bitcoin seed", 12, seed, 64, I);
    memcpy(k, I, 32); memcpy(c, I + 32, 32);
    uint32_t path[4] = { 84u | 0x80000000u, 0u | 0x80000000u, 0u | 0x80000000u, 0u };
    for (int s = 0; s < 4; s++) if (ckd(k, c, path[s]) != 0) return -1;
    return 0;
}

/* ckd() modifies k and c in place, so work on copies of the chain node. */
static int derive_child_h160(const uint8_t k0[32], const uint8_t c0[32], uint32_t idx, uint8_t out[20]) {
    uint8_t k[32], c[32];
    memcpy(k, k0, 32); memcpy(c, c0, 32);
    if (ckd(k, c, idx) != 0) return -1;
    secp256k1_pubkey pub;
    if (!secp256k1_ec_pubkey_create(ctx, &pub, k)) return -1;
    uint8_t ser[33]; size_t outlen = 33;
    if (!secp256k1_ec_pubkey_serialize(ctx, ser, &outlen, &pub, SECP256K1_EC_COMPRESSED)) return -1;
    hash160(ser, 33, out);
    return 0;
}

static void extract_idxs(const uint64_t w[4], uint32_t idxs[23]) {
    /* reconstruct 256-bit big-endian from 4 little limbs as hunt packs them,
       then take (v >> ((23-p)*11)) & 2047. The packed value lives in the
       low 253 bits of a big-endian 32-byte number built like:
       m[0]=(w[3]>>32) ... same as fastsolve load_msg, then v = big-endian int of those 32 bytes >> 0, with low 3 bits used for staff in gated mode.
       In hunt packing, contribs are (index << ((23-pos)*11)), OR'd, then for gate: (v<<3)|sb.
       Looking at run_fast: parts pack (c << 3) — so the blocks.bin stores values ALREADY shifted left by 3!
       And HIT decode: ent = ..., v = ent >> 3, idxs from v.
       So stored limbs are (v<<3). For nogate we shift right by 3 to get v. */
    uint64_t limbs[4] = { w[0], w[1], w[2], w[3] };
    /* build big-endian 32 bytes then interpret as 256-bit, >>3 */
    uint8_t be[32];
    be[0] = (uint8_t)(limbs[3] >> 56); be[1] = (uint8_t)(limbs[3] >> 48);
    be[2] = (uint8_t)(limbs[3] >> 40); be[3] = (uint8_t)(limbs[3] >> 32);
    be[4] = (uint8_t)(limbs[3] >> 24); be[5] = (uint8_t)(limbs[3] >> 16);
    be[6] = (uint8_t)(limbs[3] >> 8);  be[7] = (uint8_t)limbs[3];
    be[8] = (uint8_t)(limbs[2] >> 56); be[9] = (uint8_t)(limbs[2] >> 48);
    be[10]= (uint8_t)(limbs[2] >> 40); be[11]= (uint8_t)(limbs[2] >> 32);
    be[12]= (uint8_t)(limbs[2] >> 24); be[13]= (uint8_t)(limbs[2] >> 16);
    be[14]= (uint8_t)(limbs[2] >> 8);  be[15]= (uint8_t)limbs[2];
    be[16]= (uint8_t)(limbs[1] >> 56); be[17]= (uint8_t)(limbs[1] >> 48);
    be[18]= (uint8_t)(limbs[1] >> 40); be[19]= (uint8_t)(limbs[1] >> 32);
    be[20]= (uint8_t)(limbs[1] >> 24); be[21]= (uint8_t)(limbs[1] >> 16);
    be[22]= (uint8_t)(limbs[1] >> 8);  be[23]= (uint8_t)limbs[1];
    be[24]= (uint8_t)(limbs[0] >> 56); be[25]= (uint8_t)(limbs[0] >> 48);
    be[26]= (uint8_t)(limbs[0] >> 40); be[27]= (uint8_t)(limbs[0] >> 32);
    be[28]= (uint8_t)(limbs[0] >> 24); be[29]= (uint8_t)(limbs[0] >> 16);
    be[30]= (uint8_t)(limbs[0] >> 8);  be[31]= (uint8_t)limbs[0];
    /* Now be is (v<<3) as 32-byte big-endian. Shift right 3 bits. */
    uint8_t out[32];
    uint32_t carry = 0;
    for (int i = 0; i < 32; i++) {
        uint32_t cur = be[i];
        out[i] = (uint8_t)((carry << 5) | (cur >> 3)); /* wait: >>3 means high bits from previous */
        /* correct: processing from high byte: each byte contributes its low 3 bits as high of next */
    }
    /* redo properly: shift entire 256-bit BE right by 3 */
    uint32_t rem = 0;
    for (int i = 0; i < 32; i++) {
        uint32_t cur = be[i];
        out[i] = (uint8_t)((rem << 5) | (cur >> 3));
        rem = cur & 7;
        /* rem<<5? 8-3=5 yes for bringing low 3 bits of previous into top of this after >>3 of current... 
           Actually: previous_byte's low 3 bits should become the high 3 bits of current after shift.
           After >>3 of current: top 5 bits = current>>3. Need top 3 from prev's low 3: prev_low3 << 5.
           Yes. First byte rem starts 0. */
    }
    for (int p = 1; p <= 23; p++) {
        /* bit offset from MSB of the 253-bit v: position p uses bits at ((23-p)*11) from LSB of v.
           v is in out[0..31] big-endian. Bit from LSB: bit ((23-p)*11) .. +10.
           Absolute bit from MSB (bit 255): 255 - (((23-p)*11) + 10)  through ... 
           Easier: treat as big int, extract. */
        int bit_from_lsb = (23 - p) * 11;
        /* start byte from LSB end */
        int bit_pos = bit_from_lsb; /* in the 256-bit number */
        uint32_t val = 0;
        for (int b = 0; b < 11; b++) {
            int abs = bit_pos + b; /* from LSB */
            int byte_from_msb = 31 - (abs / 8);
            int bit_in_byte = abs % 8;
            if (out[byte_from_msb] & (1u << bit_in_byte)) val |= (1u << b);
        }
        idxs[p - 1] = val & 2047;
    }
}

static void build_mnemonic(const uint32_t idxs[23], char *buf, size_t buflen) {
    size_t off = 0;
    for (int i = 0; i < 23; i++) {
        const char *w = words[idxs[i]];
        size_t n = strlen(w);
        if (off + n + 2 >= buflen) { buf[0]=0; return; }
        memcpy(buf + off, w, n); off += n;
        buf[off++] = ' ';
    }
    const char *w = words[win_idx];
    size_t n = strlen(w);
    if (off + n + 1 >= buflen) { buf[0]=0; return; }
    memcpy(buf + off, w, n); off += n;
    buf[off] = 0;
}

static void report_hit(const char *mn) {
    pthread_mutex_lock(&mu);
    if (!g_hit) {
        int fd = open(found_path, O_WRONLY | O_CREAT | O_TRUNC, 0600);
        if (fd >= 0) {
            size_t n = strlen(mn);
            if (write(fd, mn, n) == (ssize_t)n) write(fd, "\n", 1);
            close(fd);
        }
        g_hit = 1;
        printf("HIT\n");
        fflush(stdout);
    }
    pthread_mutex_unlock(&mu);
}

static void *worker(void *arg) {
    int t = (int)(intptr_t)arg;
    List *last = &lists[nl - 1];
    uint64_t report = outer_total / 100; if (report == 0) report = 1;
    char mn[2048];
    uint32_t idxs[23];
    uint8_t h[20];
    for (uint64_t o = t; o < outer_total && !g_hit; o += nthreads) {
        uint64_t v[4] = { base[0], base[1], base[2], base[3] };
        uint64_t r = o;
        for (uint32_t li = 0; li + 1 < nl; li++) {
            uint64_t idx = r % lists[li].n; r /= lists[li].n;
            const uint64_t *x = &lists[li].v[idx * 4];
            v[0] |= x[0]; v[1] |= x[1]; v[2] |= x[2]; v[3] |= x[3];
        }
        for (uint32_t j = 0; j < last->n && !g_hit; j++) {
            const uint64_t *x = &last->v[(uint64_t)j * 4];
            uint64_t w[4] = { v[0] | x[0], v[1] | x[1], v[2] | x[2], v[3] | x[3] };
            extract_idxs(w, idxs);
            build_mnemonic(idxs, mn, sizeof mn);
            if (!mn[0]) continue;
            uint8_t ck[32], cc[32];
            if (derive_chain(mn, ck, cc) != 0) { __sync_add_and_fetch(&g_fail, 1); continue; }
            for (int gi = 0; gi < gap; gi++) {
                if (derive_child_h160(ck, cc, (uint32_t)gi, h) != 0) { __sync_add_and_fetch(&g_fail, 1); continue; }
                if (memcmp(h, target_h160, 20) == 0) {
                    report_hit(mn);
                    break;
                }
            }
        }
        uint64_t d = __sync_add_and_fetch(&outer_done, 1);
        if (d % report == 0) fprintf(stderr, "  %llu%%\r", (unsigned long long)(100 * d / outer_total));
    }
    return NULL;
}

/* single-phrase mode for validation: argv style --one MNEMONIC */
static int mode_one(const char *mn, int gap_n) {
    uint8_t h[20], ck[32], cc[32];
    if (derive_chain(mn, ck, cc) != 0) { printf("DERIVE_FAIL chain\n"); return 1; }
    for (int gi = 0; gi < gap_n; gi++) {
        if (derive_child_h160(ck, cc, (uint32_t)gi, h) != 0) { printf("DERIVE_FAIL %d\n", gi); return 1; }
        for (int i = 0; i < 20; i++) printf("%02x", h[i]);
        printf("\n");
    }
    return 0;
}


static int run_job(const char *binpath, int *out_hit) {
    FILE *f = fopen(binpath, "rb");
    if (!f) { fprintf(stderr, "open blocks: %s\n", strerror(errno)); return 2; }
    uint8_t scb; uint8_t exb[8];
    if (fread(&nl, 4, 1, f) != 1 || fread(base, 8, 4, f) != 4 || fread(&scb, 1, 1, f) != 1 || fread(exb, 1, 8, f) != 8) {
        fprintf(stderr, "bad file\n"); fclose(f); return 2;
    }
    lists = calloc(nl, sizeof(List));
    for (uint32_t i = 0; i < nl; i++) {
        if (fread(&lists[i].n, 4, 1, f) != 1) { fprintf(stderr, "bad list\n"); return 2; }
        lists[i].v = malloc((size_t)lists[i].n * 32 + 1);
        if (!lists[i].v) return 6;
        if (fread(lists[i].v, 8, (size_t)lists[i].n * 4, f) != (size_t)lists[i].n * 4) return 2;
    }
    fclose(f);
    outer_total = 1; outer_done = 0; g_hit = 0; g_fail = 0;
    for (uint32_t i = 0; i + 1 < nl; i++) {
        if (__builtin_mul_overflow(outer_total, (uint64_t)lists[i].n, &outer_total)) return 5;
    }
    pthread_t *th = calloc(nthreads, sizeof(pthread_t));
    for (int t = 0; t < nthreads; t++) {
        int rc = pthread_create(&th[t], NULL, worker, (void *)(intptr_t)t);
        if (rc != 0) { fprintf(stderr, "pthread_create failed\n"); return 3; }
    }
    for (int t = 0; t < nthreads; t++) pthread_join(th[t], NULL);
    *out_hit = g_hit;
    for (uint32_t i = 0; i < nl; i++) free(lists[i].v);
    free(lists); lists = NULL; free(th);
    return (outer_done == outer_total) ? 0 : 4;
}

int main(int argc, char **argv) {
    if (argc >= 2 && strcmp(argv[1], "--one") == 0) {
        if (argc < 4) return 2;
        ctx = secp256k1_context_create(SECP256K1_CONTEXT_NONE);
        return mode_one(argv[2], atoi(argv[3]));
    }
    if (argc >= 2 && strcmp(argv[1], "--batch") == 0) {
        /* usage: nogate_batch --batch listfile english.txt h160hex win_idx gap found_path */
        if (argc < 7) { fprintf(stderr, "usage: --batch listfile english h160 win gap found\n"); return 2; }
        load_words(argv[3]);
        if (bech_hex(argv[4], target_h160, 20) != 0) return 2;
        win_idx = atoi(argv[5]);
        gap = atoi(argv[6]);
        snprintf(found_path, sizeof found_path, "%s", argv[7]);
        nthreads = (int)sysconf(_SC_NPROCESSORS_ONLN); if (nthreads < 1) nthreads = 1;
        ctx = secp256k1_context_create(SECP256K1_CONTEXT_NONE);
        FILE *lf = fopen(argv[2], "r");
        if (!lf) return 2;
        char line[1024], binpath[768];
        uint64_t exp;
        int job = 0;
        while (fgets(line, sizeof line, lf)) {
            if (line[0]=='#' || line[0]=='\n') continue;
            if (sscanf(line, "%767s %llu", binpath, (unsigned long long*)&exp) != 2) continue;
            job++;
            int hit = 0;
            int rc = run_job(binpath, &hit);
            if (rc != 0) { printf("JOBFAIL %s rc=%d\n", binpath, rc); return rc; }
            printf("JOB %d %s %s DONE %llu %llu\n", job, binpath, hit?"HIT":"MISS",
                   (unsigned long long)outer_done, (unsigned long long)outer_total);
            printf("FAILS %d %llu\n", job, (unsigned long long)g_fail);
            if (g_fail) fprintf(stderr, "nogate_batch: WARNING job %d: %llu derive failures\n", job, (unsigned long long)g_fail);
            fflush(stdout);
            if (hit) { /* keep going per user: keep running after any finding */ }
        }
        fclose(lf);
        printf("BATCHDONE %d\n", job);
        return 0;
    }
    if (argc < 7) {
        fprintf(stderr, "usage: nogate_c blocks.bin english.txt h160hex win_idx gap found_path\n");
        return 2;
    }
    load_words(argv[2]);
    if (bech_hex(argv[3], target_h160, 20) != 0) return 2;
    win_idx = atoi(argv[4]); gap = atoi(argv[5]);
    snprintf(found_path, sizeof found_path, "%s", argv[6]);
    nthreads = (int)sysconf(_SC_NPROCESSORS_ONLN); if (nthreads < 1) nthreads = 1;
    ctx = secp256k1_context_create(SECP256K1_CONTEXT_NONE);
    int hit = 0;
    int rc = run_job(argv[1], &hit);
    if (rc != 0) return rc;
    if (hit) { printf("HIT\n"); }
    if (g_fail) fprintf(stderr, "nogate_batch: WARNING %llu derive failures\n", (unsigned long long)g_fail);
    printf("FAILS %llu\n", (unsigned long long)g_fail);
    printf("DONE %llu %llu\n", (unsigned long long)outer_done, (unsigned long long)outer_total);
    return 0;
}
