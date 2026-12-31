#include <stdio.h>
#include <stdlib.h>

int main()
{
    int a[3][4], i, j, max, min, row, col;

    for (i = 0; i < 3; i++)
        for (j = 0; j < 4; j++)
            scanf("%d", &a[i][j]);

    max = min = a[0][0];
    int maxRow = 1, maxCol = 1, minRow = 1, minCol = 1;

    for (i = 0; i < 3; i++)
        for (j = 0; j < 4; j++)
        {
            if (a[i][j] > max) 
            {
                max = a[i][j];
                maxRow = i + 1;
                maxCol = j + 1;
            }
            if (a[i][j] < min) 
            {
                min = a[i][j];
                minRow = i + 1;
                minCol = j + 1;
            }
        }

    printf("最大值=%d，位置：第%d行第%d列\n", max, maxRow, maxCol);
    printf("最小值=%d，位置：第%d行第%d列\n", min, minRow, minCol);

    return 0;
}
