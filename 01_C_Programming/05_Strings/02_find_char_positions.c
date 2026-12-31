#include <stdio.h>

int main()
{
    char s[51], ch;
    int i, count = 0;

    printf("请输入字符串：");
    scanf("%50s", s);          
    printf("请输入要查找的字符：");
    scanf(" %c", &ch);         

    printf("出现位置：");
    for (i = 0; s[i] != '\0'; i++)
    {
        if (s[i] == ch)
        {
            count++;
            printf("%d ", i + 1);   
        }
    }
    printf("\n该字符共出现 %d 次\n", count);

    return 0;
}
