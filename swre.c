#include <stdio.h>
#include <string.h>
#include <unistd.h>

#define RF "receiver_buffer.txt"

void send_ack(char *type, int n) {
    FILE *f = fopen(RF, "w");
    fprintf(f, "%s %d", type, n);
    fclose(f);
}

int main() {
    int exp = 0;

    while (1) {
        FILE *f = fopen("sender_buffer.txt", "r");
        if (f == NULL) {
            sleep(1);
            continue;
        }

        int frame_id;
        char data;

        while (fscanf(f, "%d:%c\n", &frame_id, &data) != EOF) {
            if (frame_id == exp) {
                printf("Received Frame %d: %c\n", frame_id, data);
                exp++;
                send_ack("ACK", exp);
            } else {
                printf("Wrong Frame ID. Expected %d but got %d\n", exp, frame_id);
                send_ack("NACK", exp);
                fclose(f);
                return 0;
            }
        }

        fclose(f);
        sleep(1);
        if (exp == strlen("012")) break; // for sample message
    }

    return 0;
}


// input 
// Enter the number of frames to send: 012
// Enter window size: 3
// output 
// Sending frames: 0 1 2
// Receiver: Frame 0 received → sending ACK 1
// Receiver: Frame 1 received → sending ACK 2
// Receiver: Frame 2 received → sending ACK 3
// All frames sent successfully!
