
#define main fs_main
#include "fs_prod_extract.c"
#undef main
int main(void) {
    uint64_t w[4]; uint32_t m[8];
    while (fread(w, 8, 4, stdin) == 4) {
        load_msg(w, m);
        uint8_t o = (uint8_t)sha_first_byte(m);
        fwrite(&o, 1, 1, stdout);
        for (int b = 0; b < 8; b++) { m[7] = (uint32_t)((w[0] & ~7ULL) | b); o = (uint8_t)sha_first_byte(m); fwrite(&o, 1, 1, stdout); }
    }
    return 0;
}