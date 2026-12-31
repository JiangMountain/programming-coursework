#include <stdio.h>
typedef struct {
    int h;
    int m;
    int s;
} Time;
long calcSec(Time t) {
	return t.h * 3600 + t.m * 60 + t.s;
}
int main(void) {
    Time t;
    printf("输入时 分 秒：");
    scanf("%d %d %d", &t.h, &t.m, &t.s);
    printf("一共是：%ld 秒\n", calcSec(t));
    return 0;
}
