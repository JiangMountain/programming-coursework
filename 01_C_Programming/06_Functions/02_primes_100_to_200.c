#include<stdio.h>

int isPrime(int n)
{
	if(n <= 1) 
		return 0;
	for(int i = 2; i * i <= n; i++)
	{
		if(n % i == 0)
			return 0;
	}
	return 1;
}
int main(void)
{
	int  count, len = 0, total = 0;
	for(int i = 100; i <= 200; i++)
	{
		count = isPrime(i);
		if(count == 1)
		{
			len++;
			total++;
			printf("%d ", i);
			
			if(len % 5 == 0)
			{
				len = 0;
				printf("\n");
			}
		}
	}
	printf("\n all is %d",total);
	
	return 0;
}

