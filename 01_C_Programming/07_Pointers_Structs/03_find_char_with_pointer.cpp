#include <stdio.h>
char *findChar(char *str, char ch)
{
    while (*str != '\0')
    {
        if (*str == ch)
            return str;
        str++;
    }
    return NULL;
}
int main(void)
{
    char s[100];
    char c;
    char *res;
    printf("输入字符串：");
    scanf("%s", s);
    getchar();
    printf("输入要查找的字符：");
    scanf("%c", &c);

    res = findChar(s, c);
    if (res != NULL)
    {
        printf("找到，位置：%ld\n", res - s + 1);
    }
    else
    {
        printf("未找到\n");
    }
    return 0;
}

