#include <stdio.h>

int main()
{
    int a[3][4], i, j;

    for (i = 0; i < 3; i++)
        for (j = 0; j < 4; j++)
            scanf("%d", &a[i][j]);

    printf("每行元素之和：\n");
    for (i = 0; i < 3; i++)
    {
        int sum = 0;
        for (j = 0; j < 4; j++)
            sum += a[i][j];
        printf("第%d行：%d\n", i + 1, sum);
    }

    printf("每列元素之和：\n");
    for (j = 0; j < 4; j++)
    {
        int sum = 0;
        for (i = 0; i < 3; i++)
            sum += a[i][j];
        printf("第%d列：%d\n", j + 1, sum);
    }

    return 0;
}
