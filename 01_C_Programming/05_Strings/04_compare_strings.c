#include <stdio.h>

int main()
{
    char s1[51], s2[51];
    int i = 0;

    printf("请输入第1个字符串：");
    scanf("%50s", s1);
    printf("请输入第2个字符串：");
    scanf("%50s", s2);

    /* 逐字符比较，直到遇到不同字符或串结束 */
    while (s1[i] != '\0' && s2[i] != '\0' && s1[i] == s2[i])
        i++;

    if (s1[i] > s2[i])
        printf("第1个字符串大\n");
    else if (s1[i] < s2[i])
        printf("第2个字符串大\n");
    else
        printf("两个字符串相等\n");

    return 0;
}
