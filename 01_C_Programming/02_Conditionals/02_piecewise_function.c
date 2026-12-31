#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	float x, y = 0;
	
	printf("input a num ");
	scanf("%f", &x);
	
	if(x < 1)
		y = x;
	else if(x >= 1 && x < 10)
		y = 2 * x - 1;
	else
		y = 3 * x - 11;
	
	printf("%.2f", y);
	
	return 0;
}
