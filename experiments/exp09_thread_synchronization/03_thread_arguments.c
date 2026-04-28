#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int number;
    const char *label;
} ThreadArg;

void *print_argument(void *arg) {
    ThreadArg *data = (ThreadArg *)arg;
    printf("%s: number=%d, square=%d\n", data->label, data->number, data->number * data->number);
    return NULL;
}

int main(void) {
    pthread_t threads[3];
    ThreadArg args[3] = {
        {2, "First"},
        {4, "Second"},
        {6, "Third"},
    };

    for (int i = 0; i < 3; i++) {
        if (pthread_create(&threads[i], NULL, print_argument, &args[i]) != 0) {
            perror("pthread_create");
            return EXIT_FAILURE;
        }
    }
    for (int i = 0; i < 3; i++) {
        pthread_join(threads[i], NULL);
    }
    return EXIT_SUCCESS;
}
