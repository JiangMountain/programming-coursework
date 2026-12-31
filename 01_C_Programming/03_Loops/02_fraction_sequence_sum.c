#include <stdio.h>

int main() {
    double a = 2, b = 1, t, sum = 0;
    int i;
    for (i = 1; i <= 20; i++) {
        sum += a / b;
        t = a + b;   /* 下一项分子 = 当前分子+分母 */
        b = a;       /* 下一项分母 = 当前分子 */
        a = t;
    }
    printf("前20项之和: %.2f\n", sum);
    return 0;
}
