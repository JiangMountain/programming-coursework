#include <stdio.h>
#include <string.h>

int main()
{
    char s[51];
    int i, j, len, flag = 1;

    printf("请输入字符串：");
    scanf("%50s", s);

    len = strlen(s);
    for (i = 0, j = len - 1; i < j; i++, j--)
    {
        if (s[i] != s[j])
        {
            flag = 0;
            break;
        }
    }

    if (flag)
        printf("是回文串\n");
    else
        printf("不是回文串\n");

    return 0;
}
