#include<stdio.h>
void swap(int *a,int *b)
{
	int t = *a;
	*a = *b;
	*b = t;
}
int main(void)
{
	int x, y, z;
	int *p1 = &x, *p2 = &y, *p3 = &z;
	printf("输入三个整数: ");
	scanf("%d%d%d", p1, p2, p3);
	if (*p1 < *p2) swap(p1, p2);
    if (*p1 < *p3) swap(p1, p3);
    if (*p2 < *p3) swap(p2, p3);
	printf("从大到小: %d %d %d\n", *p1, *p2, *p3);
	return 0;
}
