#include <stdio.h>

int main()
{
    int n;
    int a, b, c;

    printf("请输入一个三位数：");
    scanf("%d", &n);

    a = n / 100;
    b = n / 10 % 10;
    c = n % 10;

    printf("逆序输出：%d%d%d\n", c, b, a);

    return 0;
}
