#include <stdio.h>
#include <stdlib.h>

/* run this program using the console pauser or add your own getch, system("pause") or input loop */

int main() {
	int a;
	scanf("%c", &a);
	
	if(a >= 'a' && a <= 'z')
		a = a - 32;
	
	printf("%c", a);
	
	return 0;
}
