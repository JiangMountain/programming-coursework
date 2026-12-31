#include <stdio.h>

#define N 10

double average(int score[], int n)
{
    int i, sum = 0;
    for (i = 0; i < n; i++)
        sum += score[i];
    return (double)sum / n;
}

int countFail(int score[], int n)
{
    int i, count = 0;
    for (i = 0; i < n; i++)
        if (score[i] < 60)
            count++;
    return count;
}

int main(void)
{
    int score[N], i;
    printf("请输入 10 个学生的成绩:\n");
    for (i = 0; i < N; i++)
        scanf("%d", &score[i]);
    printf("平均分: %.2f\n", average(score, N));
    printf("不及格人数: %d\n", countFail(score, N));
    return 0;
}
