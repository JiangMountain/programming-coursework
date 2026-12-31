#include <stdio.h>

int main(void)
{
	int cookies=5;
	int cookie_calories=125;
	int total_eaten=0;
	
	int eaten=2;
	cookies=cookies-eaten;
	total_eaten=total_eaten+eaten;
	printf("\ni have eaten %d cookies.ther are %d cookies left",eaten,cookies);
	eaten=3;
	cookies=cookies-eaten;
	total_eaten=total_eaten+eaten;
	printf("\ni have eaten %d more.now there are %d cookies left\n",eaten,cookies);
	printf("\ntotal energy consumed is %d calories.\n",total_eaten*cookie_calories);
	return 0; 
}
