#include <stdio.h>

int digitSum(int n)
{
    int sum = 0;
    if (n < 0)
        n = -n;
    while (n > 0) {
        sum += n % 10;
        n /= 10;
    }
    return sum;
}

int main(void)
{
    int n;
    printf("请输入一个整数: ");
    scanf("%d", &n);
    printf("各位数字之和: %d\n", digitSum(n));
    return 0;
}
