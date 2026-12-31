#include <stdio.h>

int main() {
    int n = 1, i;
    for (i = 9; i >= 1; i--) {
        n = (n + 1) * 2;
    }
    printf("第一天共摘了 %d 个桃子\n", n);
    return 0;
}
