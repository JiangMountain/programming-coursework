#include <stdio.h>
struct Student {
	int id;
	char name[20];
	float score;
};
void swapStudent(struct Student *p1, struct Student *p2) {
	struct Student temp = *p1;
	*p1 = *p2;
	*p2 = temp;
}
int main(void) {
	struct Student s1, s2;
	printf("请输入第1名学生：学号 姓名 成绩：");
    scanf("%d %s %f", &s1.id, s1.name, &s1.score);
    printf("请输入第2名学生：学号 姓名 成绩：");
    scanf("%d %s %f", &s2.id, s2.name, &s2.score);

    swapStudent(&s1, &s2);
    printf("\n交换后：\n");
    printf("学生1：%d %s %.2f\n", s1.id, s1.name, s1.score);
    printf("学生2：%d %s %.2f\n", s2.id, s2.name, s2.score);
    return 0;
}
