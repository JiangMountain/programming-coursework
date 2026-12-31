#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	int i ,arr[10],temp[10], x, count = 0;
	
	printf("ten interger: ");
	
	for(i = 0; i < 10; i++)
	{
		scanf("%d",&arr[i]);
	}
	
	printf("number to find : ");
	scanf("%d", &x);
	
	for(i = 1; i < 11; i++)
	{
		if(x == arr[i-1]) 
		{
			count++;
			temp[i-1] = i;
		}
	}
	
	if(count != 0)
	{
		printf("number is in ");
		
		for(i = 0; i < count; i++)
			printf("%d ", temp[i]);
			
		printf(",%d times in total" , count);
	}
	else
		printf("did't find");
	return 0;
}
