#include <stdio.h>

int main() {
    int a, b, m, n, r, g, l;
    printf("请输入两个正整数: ");
    scanf("%d %d", &a, &b);
    m = a;
    n = b;
    while (n != 0) {
        r = m % n;
        m = n;
        n = r;
    }
    g = m;
    l = a / g * b;
    printf("最大公约数: %d\n", g);
    printf("最小公倍数: %d\n", l);
    return 0;
}
