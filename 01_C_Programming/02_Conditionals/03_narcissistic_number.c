#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	int num, sum;
	int a, b, c ;
	
	printf("input a three num: ");
	scanf("%d", &num);
	
	a = num / 100;
	b = num / 10 % 10;
	c = num % 10;
		
	sum = a * a * a + b * b * b + c * c * c;
		
	if(num == sum)
		printf("%d 是水仙数", num);
	else
		printf("%d 不是水仙数", num);
				
	return 0;
}
