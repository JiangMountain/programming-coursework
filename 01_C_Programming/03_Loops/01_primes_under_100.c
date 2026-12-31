#include <stdio.h>

int main() {
    int i, j, n = 0, flag;
    printf("100以内的素数:\n");
    for (i = 2; i <= 100; i++) {
        flag = 1;
        for (j = 2; j * j <= i; j++) {
            if (i % j == 0) {
                flag = 0;
                break;
            }
        }
        if (flag) {
            printf("%d ", i);
            n++;
        }
    }
    printf("\n素数个数: %d\n", n);
    return 0;
}
