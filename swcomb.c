#include <stdio.h>
#include <string.h>
#include <unistd.h>

void send_frame(int start, int end, char msg[]) {
    for (int i = start; i < end && msg[i] != '\0'; i++) {
        printf("Sent frame %d: %c\n", i, msg[i]);
        sleep(1);
    }
}

int main() {
    int win, base = 0;
    char msg[100];
    printf("Enter window size: ");
    scanf("%d", &win);
    printf("Enter message: ");
    scanf("%s", msg);
    int n = strlen(msg);

    while (base < n) {
        int end = base + win;
        send_frame(base, end, msg);
        printf("Waiting for ACK...\n");
        sleep(1);
        printf("ACK received for frame %d\n", base);
        base++;
    }

    printf("\nAll frames sent successfully.\n");
    return 0;
}

//output: 


// Enter number of frames to send: 3
// Enter window size: 2

// Sending frames: 0 1
// Receiver: Frame 0 received → Sending ACK 1
// Receiver: Frame 1 received → Sending ACK 2
// Sending frames: 2
// Receiver: Frame 2 received → Sending ACK 3

// All frames sent successfully.
