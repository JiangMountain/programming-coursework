#include <stdio.h>

int main()
{
    char ch;

    printf("请输入一个大写字母：");
    scanf("%c", &ch);

    printf("ASCII值：%d\n", ch);
    printf("小写字母：%c\n", ch + 32);

    return 0;
}
