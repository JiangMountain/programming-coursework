#include <stdio.h>
#include <math.h>

int main()
{
    double d = 300000;
    double p = 6000;
    double r = 0.01;
    double m;

    m = log(p / (p - d * r)) / log(1 + r);

    printf("还清贷款需要：%.1f个月\n", m);

    return 0;
}
