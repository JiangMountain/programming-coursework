#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	int num;
	
	printf("input a three num: ");
	scanf("%d", &num);	
	
	if(num % 3 ==0 && num % 5 == 0 && num % 7 == 0)
		printf("yes");
	else
		printf("no");
		
	return 0;
}
