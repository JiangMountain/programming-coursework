    #include <stdio.h>

    int change(int x);

    int main(void)
    {
        int x;
        do
        {
            printf("own: ");
            scanf("%d", &x);
        }
        while (x<0);
        x=change(x);
        printf("%d",x);
        
    }

    int change(int x)
    {
        int coins=0;
        int coin[]={25, 10, 5, 1};
        for (int i = 0; i < 4; i++)
        {
            while (x>=coin[i])
            {
                x-=coin[i];
                coins++;
            }
        }
        
        return coins;   
        
    }