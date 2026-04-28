#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

static volatile sig_atomic_t keep_running = 1;

void handle_signal(int signal_number) {
    if (signal_number == SIGUSR1) {
        printf("Received SIGUSR1 custom signal.\n");
    } else if (signal_number == SIGTERM) {
        printf("Received SIGTERM, exiting.\n");
        keep_running = 0;
    }
}

int main(void) {
    signal(SIGUSR1, handle_signal);
    signal(SIGTERM, handle_signal);

    printf("PID: %ld\n", (long)getpid());
    printf("Try: kill -USR1 %ld\n", (long)getpid());
    printf("SIGKILL and SIGSTOP cannot be caught or handled by a program.\n");

    while (keep_running) {
        pause();
    }
    return EXIT_SUCCESS;
}
