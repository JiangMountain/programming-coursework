#include <stdio.h>

void convert(char str[])
{
    int i;
    for (i = 0; str[i] != '\0'; i++) {
        if (str[i] >= 'A' && str[i] <= 'Z')
            str[i] = str[i] - 'A' + 'a';
    }
}

int main(void)
{
    char str[100];
    printf("请输入一个字符串: ");
    fgets(str, sizeof(str), stdin);
    convert(str);
    printf("转换结果: %s", str);
    return 0;
}
