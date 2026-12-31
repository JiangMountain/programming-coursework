#include <stdio.h>

int main() {
    double a, b, r;
    char op;
    printf("请输入表达式(如: 3 + 5): ");
    scanf("%lf %c %lf", &a, &op, &b);
    switch (op) {
        case '+':
            r = a + b;
            printf("%.2f + %.2f = %.2f\n", a, b, r);
            break;
        case '-':
            r = a - b;
            printf("%.2f - %.2f = %.2f\n", a, b, r);
            break;
        case '*':
            r = a * b;
            printf("%.2f * %.2f = %.2f\n", a, b, r);
            break;
        case '/':
            if (b == 0)
                printf("除数不能为0\n");
            else {
                r = a / b;
                printf("%.2f / %.2f = %.2f\n", a, b, r);
            }
            break;
        default:
            printf("运算符输入错误\n");
    }
    return 0;
}
