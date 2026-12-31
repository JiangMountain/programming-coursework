#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() 
{
	int year, month;
	int m[] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
	
	while(1)
	{
		printf("input year and month :");
		scanf("%d %d", &year, &month);
		
		if(month < 1 || month > 12){
			printf("the month is eror");
			continue;
		}	
		
		if(month == 2 )
		{
			if((year % 4 == 0 && year % 100 != 0) || year % 400 ==0)
				printf("29\n");
			else
				printf("28\n");
		}
		
		else
		{
			printf("%d\n", m[month]);
		}
	}
}
