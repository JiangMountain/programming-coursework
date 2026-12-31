#include <stdio.h>

#define N 10

void sort(int a[], int n)
{
    int i, j, t;
    for (i = 0; i < n - 1; i++) {
        for (j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                t = a[j];
                a[j] = a[j + 1];
                a[j + 1] = t;
            }
        }
    }
}

int main(void)
{
    int a[N], i;
    printf("请输入 10 个整数:\n");
    for (i = 0; i < N; i++)
        scanf("%d", &a[i]);
    sort(a, N);
    printf("排序结果:\n");
    for (i = 0; i < N; i++)
        printf("%d ", a[i]);
    printf("\n");
    return 0;
}
