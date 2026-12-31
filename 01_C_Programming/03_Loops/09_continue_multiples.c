#include <stdlib.h>
#include <stdio.h>
int main()
{
   int i,k;
  for(i=0;i<=10; i++)
  { 
	  k=10*i+6;
	  if(k % 3 != 0 )
            continue;
      printf("%-5d",k);
  }
  printf("\n");
	system("pause");
}

