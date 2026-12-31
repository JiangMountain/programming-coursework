#include <stdio.h>

int main(void)
{
	int a;
	int b;
	printf("请输入两个数字,要隔开");
	scanf("%d%d",&a,&b);
	
	if(a<b)
	{
		printf("%d\n",b);
		printf("%d",a);
		
	} 
	else
	{
		printf("%d\n",a);
		printf("%d",b);
	}
	while(1);
}
