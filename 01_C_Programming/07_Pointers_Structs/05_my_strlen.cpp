#include <stdio.h>
int myStrlen(char *str)
{
    int len = 0;
    while (*str != '\0')
    {
        len++;
        str++;
    }
    return len;
}
int main(void)
{
    char s[100];
    printf("输入字符串：");
    scanf("%s", s);
    printf("字符串长度：%d\n", myStrlen(s));
    return 0;
}

