#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main(int argc, char *argv[])
{
	int a, b, c;
	
	printf("input: ");
	scanf("%d %d %d", &a, &b, &c);
	
	if(a + b > c && a + c > b && b + c > a)
	{
		if(a == b && a == c && b == c)
		{
			printf("等边三角形");
		}
		else if(a == b || a == c || b == c)
		{
			printf("等腰三角形");
		}
		else if(a * a + b * b == c * c || a * a + c * c == b * b || b * b + c * c == a * a)
		{
			printf("直角三角形");
		}
		else
			printf("普通三角形");
	}
	else
	{
		printf("it can not be a triangle");
	}
	
	return 0;
}
