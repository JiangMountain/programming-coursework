#include <stdio.h>
#define MAX(a,b) ((a)>(b)?(a):(b))
#define SQR(x) ((x)*(x))

int main(void) {
    int a,b;
    printf("输入两个整数：");
    scanf("%d %d", &a, &b);
    int maxv = MAX(a,b);
    printf("较大值：%d\n", maxv);
    printf("较大值的平方：%d\n", SQR(maxv));
    return 0;
}

