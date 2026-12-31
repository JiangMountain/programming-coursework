#include <stdio.h>
#include <string.h>

int main()
{
    char s[51];
    int i, j, len;
    char t;

    printf("请输入字符串：");
    scanf("%50s", s);

    len = strlen(s);
    for (i = 0, j = len - 1; i < j; i++, j--)
    {
        t = s[i];
        s[i] = s[j];
        s[j] = t;
    }

    printf("逆序后：%s\n", s);

    return 0;
}
