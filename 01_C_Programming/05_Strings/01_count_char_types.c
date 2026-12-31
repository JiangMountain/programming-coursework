#include <stdio.h>

int main()
{
    char s[81];
    int i = 0, upper = 0, lower = 0, digit = 0, space = 0, other = 0;

    while ((s[i] = getchar()) != '\n' && s[i] != EOF)
        i++;
    s[i] = '\0';

    for (i = 0; s[i] != '\0'; i++)
    {
        if (s[i] >= 'A' && s[i] <= 'Z')      upper++;
        else if (s[i] >= 'a' && s[i] <= 'z') lower++;
        else if (s[i] >= '0' && s[i] <= '9') digit++;
        else if (s[i] == ' ')                space++;
        else                                 other++;
    }

    printf("大写字母：%d\n", upper);
    printf("小写字母：%d\n", lower);
    printf("数字字符：%d\n", digit);
    printf("空格：%d\n", space);
    printf("其他字符：%d\n", other);

    return 0;
}
