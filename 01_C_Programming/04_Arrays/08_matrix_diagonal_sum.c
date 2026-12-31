#include <stdio.h>

int main()
{
    int a[4][4], i, j, mainSum = 0, subSum = 0;

    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            scanf("%d", &a[i][j]);

    for (i = 0; i < 4; i++)
    {
        mainSum += a[i][i];      
        subSum  += a[i][3 - i];   
    }

    printf("主对角线元素之和：%d\n", mainSum);
    printf("副对角线元素之和：%d\n", subSum);

    return 0;
}
