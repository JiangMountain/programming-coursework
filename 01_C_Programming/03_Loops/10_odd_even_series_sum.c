
#include <stdlib.h>
#include <stdio.h>
#include<string.h>
void main()
{
  int asum,bsum,a,i;
  
  asum=bsum=0;
  
  for(i=1; i<=100 ; i+=2)
  { 
    asum+=i;
    a= i+1;
    bsum+=a;
  }
  
  printf("asum=%d\n",asum);
  printf("bsum=%d\n",bsum);
	system("pause");
}

