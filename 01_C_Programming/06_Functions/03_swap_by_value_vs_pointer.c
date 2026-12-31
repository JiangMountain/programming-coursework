#include <stdio.h>

void swap1(int a, int b)
{
    int t = a;
    a = b;
    b = t;
}

void swap2(int *a, int *b)
{
    int t = *a;
    *a = *b;
    *b = t;
}

int main(void)
{
    int x, y;
    printf("请输入两个整数: ");
    scanf("%d %d", &x, &y);
    printf("调用前: x=%d, y=%d\n", x, y);
    swap1(x, y);
    printf("调用 swap1 后: x=%d, y=%d\n", x, y);
    swap2(&x, &y);
    printf("调用 swap2 后: x=%d, y=%d\n", x, y);
    return 0;
}
