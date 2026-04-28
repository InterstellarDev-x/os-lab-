#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void *show_ids(void *arg) {
    (void)arg;
    printf("Inside thread: PID=%ld, TID=%lu\n", (long)getpid(), (unsigned long)pthread_self());
    return NULL;
}

int main(void) {
    pthread_t thread;
    printf("Main thread: PID=%ld, TID=%lu\n", (long)getpid(), (unsigned long)pthread_self());

    if (pthread_create(&thread, NULL, show_ids, NULL) != 0) {
        perror("pthread_create");
        return EXIT_FAILURE;
    }
    pthread_join(thread, NULL);
    return EXIT_SUCCESS;
}
