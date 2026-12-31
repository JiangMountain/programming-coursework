#include <stdio.h>
struct Candidate {
    char code;
    int cnt;
};
int main(void)
{
    struct Candidate c[3] = {{'A', 0}, {'B', 0}, {'C', 0}};
    char vote;
    int i;
    printf("输入10张选票：\n");
    for (i = 0; i < 10; i++)
    {
        scanf(" %c", &vote);
        if (vote == 'A') c[0].cnt++;
        else if (vote == 'B') c[1].cnt++;
        else if (vote == 'C') c[2].cnt++;
    }
    printf("A：%d票\nB：%d票\nC：%d票\n", c[0].cnt, c[1].cnt, c[2].cnt);
    return 0;
}

