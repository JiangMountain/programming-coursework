#include <stdio.h>

int main()
{
    int a[3][3], i, j, flag = 1;

    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            scanf("%d", &a[i][j]);

    for (i = 0; i < 3 && flag; i++)
        for (j = 0; j < 3; j++)
            if (a[i][j] != a[j][i])
            {
                flag = 0;
                break;
            }

    if (flag)
        printf("是对称矩阵\n");
    else
        printf("不是对称矩阵\n");

    return 0;
}
