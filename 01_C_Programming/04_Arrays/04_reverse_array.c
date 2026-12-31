#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	int arr[10], i, temp;
	
	printf("ten interger: ");
	
	for(i = 0; i < 10; i++)
	{
		scanf("%d",&arr[i]);
	}
	
	for(i = 0; i < 5; i++)
	{
		temp = arr[10-1-i];
		arr[10-1-i] = arr[i];
		arr[i] = temp;
	}
	
	for(i = 0; i < 10; i++)
	{
		printf("%d ", arr[i]);
	}	
	return 0;	
}
