#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

void *worker(void *arg) {
    int value = *(int *)arg;
    printf("Thread received value %d\n", value);
    pthread_exit(NULL);
}

int main(void) {
    pthread_t thread;
    int value = 25;

    if (pthread_create(&thread, NULL, worker, &value) != 0) {
        perror("pthread_create");
        return EXIT_FAILURE;
    }

    pthread_join(thread, NULL);
    printf("Thread completed and main exits.\n");
    return EXIT_SUCCESS;
}
