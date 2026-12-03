// fastsolve.c - multi-threaded brute force for hunt.py (BIP39 "eight valid last words" test)
// usage: ./fastsolve blocks.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <unistd.h>

static const uint32_t K[64] = {
0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};

static inline uint32_t rotr(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

// first byte of SHA-256 of a 32-byte message given as 8 big-endian words
static inline uint32_t sha_first_byte(const uint32_t m[8]) {
    uint32_t w[64];
    int i;
    for (i = 0; i < 8; i++) w[i] = m[i];
    w[8] = 0x80000000u;
    for (i = 9; i < 15; i++) w[i] = 0;
    w[15] = 256;
    for (i = 16; i < 64; i++) {
        uint32_t s0 = rotr(w[i-15], 7) ^ rotr(w[i-15], 18) ^ (w[i-15] >> 3);
        uint32_t s1 = rotr(w[i-2], 17) ^ rotr(w[i-2], 19) ^ (w[i-2] >> 10);
        w[i] = w[i-16] + s0 + w[i-7] + s1;
    }
    uint32_t a = 0x6a09e667, b = 0xbb67ae85, c = 0x3c6ef372, d = 0xa54ff53a;
    uint32_t e = 0x510e527f, f = 0x9b05688c, g = 0x1f83d9ab, h = 0x5be0cd19;
    for (i = 0; i < 64; i++) {
        uint32_t S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
        uint32_t ch = (e & f) ^ (~e & g);
        uint32_t t1 = h + S1 + ch + K[i] + w[i];
        uint32_t S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
        uint32_t mj = (a & b) ^ (a & c) ^ (b & c);
        uint32_t t2 = S0 + mj;
        h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    }
    return (0x6a09e667u + a) >> 24;
}

typedef struct { uint32_t n; uint64_t *v; } List;   // v has 4 limbs per entry
static List *lists; static uint32_t nl;
static uint64_t base[4]; static uint32_t sc; static uint32_t expected[8];
static uint64_t outer_total; static volatile uint64_t outer_done;
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static int nthreads;

static void load_msg(const uint64_t w[4], uint32_t m[8]) {
    m[0] = (uint32_t)(w[3] >> 32); m[1] = (uint32_t)w[3];
    m[2] = (uint32_t)(w[2] >> 32); m[3] = (uint32_t)w[2];
    m[4] = (uint32_t)(w[1] >> 32); m[5] = (uint32_t)w[1];
    m[6] = (uint32_t)(w[0] >> 32); m[7] = (uint32_t)w[0];
}

static void *worker(void *arg) {
    int t = (int)(intptr_t)arg;
    List *last = &lists[nl - 1];
    uint64_t report = outer_total / 100; if (report == 0) report = 1;
    for (uint64_t o = t; o < outer_total; o += nthreads) {
        uint64_t v[4] = { base[0], base[1], base[2], base[3] };
        uint64_t r = o;
        for (uint32_t li = 0; li + 1 < nl; li++) {
            uint64_t idx = r % lists[li].n; r /= lists[li].n;
            const uint64_t *x = &lists[li].v[idx * 4];
            v[0] |= x[0]; v[1] |= x[1]; v[2] |= x[2]; v[3] |= x[3];
        }
        for (uint32_t j = 0; j < last->n; j++) {
            const uint64_t *x = &last->v[(uint64_t)j * 4];
            uint64_t w[4] = { v[0] | x[0], v[1] | x[1], v[2] | x[2], v[3] | x[3] };
            uint32_t m[8];
            load_msg(w, m);
            if (sha_first_byte(m) != sc) continue;
            int ok = 1;
            for (uint32_t b = 0; b < 8 && ok; b++) {
                m[7] = (uint32_t)((w[0] & ~7ULL) | b);
                if (sha_first_byte(m) != expected[b]) ok = 0;
            }
            if (ok) {
                pthread_mutex_lock(&mu);
                printf("HIT %016llx%016llx%016llx%016llx\n", (unsigned long long)w[3], (unsigned long long)w[2],
                       (unsigned long long)w[1], (unsigned long long)w[0]);
                fflush(stdout);
                pthread_mutex_unlock(&mu);
            }
        }
        uint64_t d = __sync_add_and_fetch(&outer_done, 1);
        if (d % report == 0) { fprintf(stderr, "  %llu%%\r", (unsigned long long)(100 * d / outer_total)); }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: fastsolve blocks.bin\n"); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("open"); return 2; }
    uint8_t scb; uint8_t exb[8];
    if (fread(&nl, 4, 1, f) != 1 || fread(base, 8, 4, f) != 4 || fread(&scb, 1, 1, f) != 1 || fread(exb, 1, 8, f) != 8) { fprintf(stderr, "bad file\n"); return 2; }
    sc = scb; for (int i = 0; i < 8; i++) expected[i] = exb[i];
    lists = calloc(nl, sizeof(List));
    for (uint32_t i = 0; i < nl; i++) {
        if (fread(&lists[i].n, 4, 1, f) != 1) { fprintf(stderr, "bad list\n"); return 2; }
        lists[i].v = malloc((size_t)lists[i].n * 32);
        if (fread(lists[i].v, 8, (size_t)lists[i].n * 4, f) != (size_t)lists[i].n * 4) { fprintf(stderr, "bad list data\n"); return 2; }
    }
    fclose(f);
    outer_total = 1;
    for (uint32_t i = 0; i + 1 < nl; i++) outer_total *= lists[i].n;
    nthreads = (int)sysconf(_SC_NPROCESSORS_ONLN); if (nthreads < 1) nthreads = 1; if (nthreads > 16) nthreads = 16;
    fprintf(stderr, "fastsolve: %u lists, %llu outer x %u inner, %d threads\n", nl,
            (unsigned long long)outer_total, lists[nl - 1].n, nthreads);
    pthread_t th[16];
    for (int t = 0; t < nthreads; t++) pthread_create(&th[t], NULL, worker, (void *)(intptr_t)t);
    for (int t = 0; t < nthreads; t++) pthread_join(th[t], NULL);
    fprintf(stderr, "\nfastsolve: done\n");
    return 0;
}
