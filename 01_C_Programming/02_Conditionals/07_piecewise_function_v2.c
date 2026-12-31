#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main(int argc, char *argv[]) 
{
	float x;
	float y;
	scanf("%f", &x);
	
	if (x < 0)
		y = x * x + 1;
	
	else if (x >= 0 && x < 5)
		y = 2 * x;
	
	else if(x >= 5 && x < 10)
		y = x / 2.00 + 3;
		
	else 
		y = 3 * x - 7;
		
	printf("y = %.2f",y); 

	return 0;
}
