#include <stdio.h>

int main() {
    int x, odd = 0, even = 0;
    char c;
    printf("请输入一组整数(以回车结束): ");
    while (scanf("%d", &x) == 1) {
        if (x % 2 == 0)
            even++;
        else
            odd++;
        c = getchar();
        if (c == '\n')
            break;
        ungetc(c, stdin);
    }
    printf("奇数个数: %d\n", odd);
    printf("偶数个数: %d\n", even);
    return 0;
}
