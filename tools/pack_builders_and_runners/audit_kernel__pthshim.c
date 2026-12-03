#define _GNU_SOURCE
#include <dlfcn.h>
#include <pthread.h>
#include <errno.h>
#include <stdlib.h>
static int calls = 0;
int pthread_create(pthread_t *t, const pthread_attr_t *a, void *(*f)(void *), void *arg) {
    int (*real)(pthread_t *, const pthread_attr_t *, void *(*)(void *), void *) = dlsym(RTLD_NEXT, "pthread_create");
    calls++;
    const char *fail = getenv("FAIL_CALL");
    if (fail && calls == atoi(fail)) return EAGAIN;
    return real(t, a, f, arg);
}
