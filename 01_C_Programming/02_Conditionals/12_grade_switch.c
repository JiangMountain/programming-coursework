#include <stdio.h>

int main() {
    int s, t;
    printf("请输入成绩(0~100): ");
    scanf("%d", &s);
    if (s < 0 || s > 100) {
        printf("成绩输入错误\n");
        return 0;
    }
    t = s / 10;
    switch (t) {
        case 10:
        case 9:
            printf("等级: A\n");
            break;
        case 8:
            printf("等级: B\n");
            break;
        case 7:
            printf("等级: C\n");
            break;
        case 6:
            printf("等级: D\n");
            break;
        default:
            printf("等级: E\n");
    }
    return 0;
}
