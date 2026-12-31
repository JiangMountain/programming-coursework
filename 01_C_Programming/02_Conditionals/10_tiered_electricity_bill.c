#include <stdio.h>

int main() {
    double d, f;
    printf("请输入本月用电量(千瓦时): ");
    scanf("%lf", &d);
    if (d < 0) {
        printf("输入错误\n");
    } else if (d <= 180) {
        f = d * 0.52;
        printf("应缴电费: %.2f元\n", f);
    } else if (d <= 280) {
        f = 180 * 0.52 + (d - 180) * 0.67;
        printf("应缴电费: %.2f元\n", f);
    } else {
        f = 180 * 0.52 + 100 * 0.67 + (d - 280) * 0.92;
        printf("应缴电费: %.2f元\n", f);
    }
    return 0;
}
