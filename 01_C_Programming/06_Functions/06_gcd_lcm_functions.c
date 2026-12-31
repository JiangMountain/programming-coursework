#include <stdio.h>

int gcd(int a, int b)
{
    int t;
    while (b != 0) {
        t = a % b;
        a = b;
        b = t;
    }
    return a;
}

int lcm(int a, int b)
{
    return a / gcd(a, b) * b;
}

int main(void)
{
    int a, b;
    printf("请输入两个正整数: ");
    scanf("%d %d", &a, &b);
    printf("最大公约数: %d\n", gcd(a, b));
    printf("最小公倍数: %d\n", lcm(a, b));
    return 0;
}

