// nogate.c - no-gate full-derivation engine for the Alice hunt.
// For every combination: 23 words + final -> BIP39 seed (PBKDF2-HMAC-SHA512, 2048, salt "mnemonic",
// NO checksum check) -> BIP32 m/84'/0'/0'/0/{0..gap-1} -> hash160(compressed pubkey), compare to target.
// usage: ./nogate blocks.bin english.txt target_h160_hex gap final_idx[,final_idx...] [nthreads]
// On match prints "HIT <outer> <inner> <final> <addr_index>" (indices only, never words). Prints "DONE a b" at end.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <unistd.h>
#include <openssl/evp.h>
#include <openssl/hmac.h>
#include <openssl/sha.h>
#include <openssl/ripemd.h>
#include <secp256k1.h>

typedef struct { uint32_t n; uint64_t *v; } List;
static List *lists; static uint32_t nl;
static uint64_t base[4];
static char words[2048][16]; static int wlen[2048];
static uint8_t target[20];
static int gap; static int nfin; static int fins[16];
static uint64_t outer_total; static volatile uint64_t outer_done;
static volatile uint64_t derived;
static int nthreads;
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;

static void hmac512(const uint8_t *key, int klen, const uint8_t *d, int dlen, uint8_t out[64]) {
    unsigned int ol = 64;
    HMAC(EVP_sha512(), key, klen, d, dlen, out, &ol);
}

// derive child private key (hardened if
