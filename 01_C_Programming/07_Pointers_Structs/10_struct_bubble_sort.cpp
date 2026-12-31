#include <stdio.h>
struct Student {
    int id;
    char name[20];
    float score;
};
int main(void)
{
    struct Student s[5], temp;
    int i, j;
    for (i = 0; i < 5; i++)
    {
        printf("输入第%d名：学号 姓名 成绩：", i + 1);
        scanf("%d %s %f", &s[i].id, s[i].name, &s[i].score);
    }
    for (i = 0; i < 4; i++)
    {
        for (j = 0; j < 4 - i; j++)
        {
            if (s[j].score < s[j + 1].score)
            {
                temp = s[j];
                s[j] = s[j + 1];
                s[j + 1] = temp;
            }
        }
    }
    printf("\n=====按成绩从高到低=====\n");
    for (i = 0; i < 5; i++)
    {
        printf("%d %s %.2f\n", s[i].id, s[i].name, s[i].score);
    }
    return 0;
}

