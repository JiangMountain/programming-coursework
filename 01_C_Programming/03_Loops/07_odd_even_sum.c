#include <stdio.h>

int main() {
    int i = 1, so = 0, se = 0;
    do {
        if (i % 2 != 0)
            so += i;
        else
            se += i;
        i++;
    } while (i <= 100);
    printf("1~100奇数之和: %d\n", so);
    printf("1~100偶数之和: %d\n", se);
    return 0;
}
