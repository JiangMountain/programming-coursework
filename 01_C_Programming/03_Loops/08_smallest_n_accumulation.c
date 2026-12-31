#include <stdio.h>

int main() {
    int n = 0, sum = 0;
    do {
        n++;
        sum += n;
    } while (sum < 1000);
    printf("最小的n值: %d\n", n);
    printf("此时的累加和: %d\n", sum);
    return 0;
}
