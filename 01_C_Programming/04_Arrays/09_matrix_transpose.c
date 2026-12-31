#include <stdio.h>

int main()
{
    int a[3][3], b[3][3], i, j;

    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            scanf("%d", &a[i][j]);

    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            b[j][i] = a[i][j];   

    printf("原矩阵：\n");
    for (i = 0; i < 3; i++)
    {
        for (j = 0; j < 3; j++)
            printf("%5d", a[i][j]);
        printf("\n");
    }

    printf("转置矩阵：\n");
    for (i = 0; i < 3; i++)
    {
        for (j = 0; j < 3; j++)
            printf("%5d", b[i][j]);
        printf("\n");
    }

    return 0;
}
