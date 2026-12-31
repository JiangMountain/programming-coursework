#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main(int argc, char *argv[]) {
	
	int a,b,c;
	int max,min;
	
	scanf("%d %d %d",&a, &b, &c);
	
	if(a == b && b == c)
		printf("三个数相等");
	
	else 
	{
		max = a;
		min = a;
		if (a - b < 0)
			max = b;
			
		if (b - c < 0)
			max = c;
			
		if (a - b > 0)
			min = b;
		
		if(b - c > 0)
			min = c;
			
		printf("max: %d, min: %d", max, min);  	
	}
	
	return 0;
}
