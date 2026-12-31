#include <stdio.h>

long long power(int x, int n)
{
    long long result = 1;
    int i;
    for (i = 0; i < n; i++)
        result *= x;
    return result;
}

int main(void)
{
    int x, n;
    printf("请输入 x 和 n: ");
    scanf("%d %d", &x, &n);
    if (n < 0) {
        printf("n 必须大于等于 0\n");
        return 1;
    }
    printf("%d 的 %d 次方 = %lld\n", x, n, power(x, n));
    return 0;
}
