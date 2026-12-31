#include <stdio.h>
int main(void)
{
	int arr[12];
	int *p = arr;
	int i;
	printf("输入12个整数: ");
	for (i = 0; i < 12; i++)
	{
		scanf("%d", p);
		p++;
	}
	p = arr;
	for (i = 0; i < 12; i++)
	{
		printf("%d ", *p);
		p++;
		if ((i + 1) % 4 == 0)
		printf("\n");
	}
	return 0;
}
