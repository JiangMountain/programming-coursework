#include <stdio.h>

int main(void)
{
    int max3(int a, int b, int c);
	
	int x, y, z,max;
	printf("输入三个整数");
	scanf("%d %d %d", &x, &y, &z);
	
	max = max3(x,y,z);
	printf("最大是的:%d",max);
	return 0;
}
int max3(int a, int b, int c)
{
	
	int max;
	max = a;
	
	if(max < b)
	{
		max = b;		
	}
	if(max < c)
		max = c;
		
	return max;
}
