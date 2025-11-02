#include <stdio.h>
#include <string.h>
#include <unistd.h> // for sleep()

#define SF "sender_buffer.txt"
#define RF "receiver_buffer.txt"

void send_frames(int start, int end, char msg[]) {
    FILE *f = fopen(SF, "w");
    for (int i = start; i < end; i++) {
        fprintf(f, "%d:%c\n", i, msg[i]);
    }
    fclose(f);
}

int main() {
    int win, base = 0;
    char msg[100];

    printf("Enter the number of frames to send: ");
    scanf("%s", msg);
    int n = strlen(msg);

    printf("Enter the window size: ");
    scanf("%d", &win);
    getchar();

    while (base < n) {
        int end = base + win;
        send_frames(base, end, msg);
        printf("\nSent frames %d to %d\n", base, end - 1);

        sleep(1);

        char type[10];
        printf("\nEnter ACK/NACK: ");
        scanf("%s", type);

        if (strcmp(type, "ACK") == 0) {
            base = end;
        } else if (strcmp(type, "NACK") == 0) {
            printf("Resending from frame %d\n", base);
            continue;
        }
    }

    printf("\nAll frames sent successfully!\n");
    return 0;
}
