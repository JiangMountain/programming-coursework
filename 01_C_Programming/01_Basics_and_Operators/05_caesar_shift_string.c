#include <stdio.h>

int main()
{
    char a[6];

    scanf("%s", a);

    for (int i = 0; i < 5; i++)
    {
        a[i] = a[i] + 4;
    }

    printf("%s", a);

    return 0;
}
