#include <stdio.h>
int main()
{
	int a[10], i, j, max, min, sum = 0;
	float avg;
	
	for(i = 0; i < 10; i++ )
		scanf("%d", &a[i]);
	
	max = a[0];
	min = a[0];
	
	for(i = 0; i < 10; i++ )
	{
		if(max < a[i] )
		max = a[i];
		sum += a[i];
		
		if(min > a[i] )
		min = a[i];
	}
	avg = sum / 10.0;
	printf("the max is %d ,the min is %d, the sum is %d , the average is %.2f", max, min, sum, avg);
	return 0;
}
