#include <stdio.h>
enum weekday {
    MON = 1,
    TUE,
    WED,
    THU,
    FRI,
    SAT,
    SUN
};
int main(void) {
	int n;
	printf("输入1~7: ");
	scanf("%d", &n);
	switch(n) {
		case MON: printf("MON\n"); break;
        case TUE: printf("TUE\n"); break;
        case WED: printf("WED\n"); break;
        case THU: printf("THU\n"); break;
        case FRI: printf("FRI\n"); break;
        case SAT: printf("SAT\n"); break;
        case SUN: printf("SUN\n"); break;
        default: printf("输入错误\n");
	}
	return 0;
}
