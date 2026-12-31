#include <stdio.h>
union Data {
    int i;
    unsigned char c[4];
};
int main(void) {
    union Data d;
    printf("输入一个整数：");
    scanf("%d", &d.i);
    printf("4字节十六进制：");
    for(int k = 0; k < 4; k++) {
        printf("%02x ", d.c[k]);
    }
    printf("\n");
    return 0;
}

