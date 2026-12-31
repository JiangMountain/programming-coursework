#include <stdio.h>
struct Stu {
    int id;
    char name[20];
    float score;
};
int main(void)
{
    struct Stu s[20], *p;
    int n, i, maxIdx = 0;
    float total = 0, avg;
    printf("输入学生人数 n(1~20)：");
    scanf("%d", &n);
    p = s;
    for (i = 0; i < n; i++, p++)
    {
        printf("学号 姓名 成绩：");
        scanf("%d %s %f", &p->id, p->name, &p->score);
        total += p->score;
    }
    avg = total / n;
    p = s;
    for (i = 0; i < n; i++, p++)
    {
        if (p->score > s[maxIdx].score)
            maxIdx = i;
    }
    printf("\n平均成绩：%.2f\n", avg);
    printf("最高分学生：%d %s %.2f\n", s[maxIdx].id, s[maxIdx].name, s[maxIdx].score);
    return 0;
}

