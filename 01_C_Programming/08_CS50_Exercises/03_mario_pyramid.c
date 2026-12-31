#include <stdio.h>

int main(void)
{
    int height;

    printf("height: ");   
    scanf("%d",&height);

    while (height<1)
    {
        printf("height: ");   
        scanf("%d",&height);
    }
    
    
       for( int i= 1; i <= height; i++)
        { 
            for (int j=height-i; j>0; j--)
            {
                printf(" ");
            }
            for( int k= 0; k < i; k++)
            {
                printf("#");
            }

            printf("\n");
        }
}