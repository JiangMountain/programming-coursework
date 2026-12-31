#include <stdio.h>
struct Book {
    int no;
    char title[50];
    char author[20];
    float price;
};
int main(void)
{
    struct Book b[3];
    float sum = 0;
    int i;
    for (i = 0; i < 3; i++)
    {
        printf("输入第%d本：编号 书名 作者 价格：", i + 1);
        scanf("%d %s %s %f", &b[i].no, b[i].title, b[i].author, &b[i].price);
        sum += b[i].price;
    }
    printf("\n=====购书清单=====\n");
    for (i = 0; i < 3; i++)
    {
        printf("%d %s %s %.2f\n", b[i].no, b[i].title, b[i].author, b[i].price);
    }
    printf("图书总价：%.2f\n", sum);
    return 0;
}

