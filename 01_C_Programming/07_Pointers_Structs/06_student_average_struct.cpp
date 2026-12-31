#include <stdio.h>
struct Student {
    int id;
    char name[20];
    float score1, score2, score3;
};
int main(void)
{
    struct Student s;
    float avg;
    printf("输入学号 姓名 三门成绩：");
    scanf("%d %s %f %f %f", &s.id, s.name, &s.score1, &s.score2, &s.score3);
    avg = (s.score1 + s.score2 + s.score3) / 3.0;
    printf("学号：%d\n姓名：%s\n成绩：%.2f %.2f %.2f\n平均分：%.2f\n",
           s.id, s.name, s.score1, s.score2, s.score3, avg);
    return 0;
}

