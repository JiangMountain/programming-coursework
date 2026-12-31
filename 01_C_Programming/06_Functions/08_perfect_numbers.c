#include <stdio.h>

int isPerfect(int n)
{
    int i, sum = 1;
    if (n <= 1)
        return 0;
    for (i = 2; i * i <= n; i++) {
        if (n % i == 0) {
            sum += i;
            if (i != n / i)
                sum += n / i;
        }
    }
    return sum == n;
}

int main(void)
{
    int i, count = 0;
    printf("1~1000 之间的完数有:\n");
    for (i = 1; i <= 1000; i++) {
        if (isPerfect(i)) {
            printf("%d ", i);
            count++;
        }
    }
    printf("\n完数个数: %d\n", count);
    return 0;
}
