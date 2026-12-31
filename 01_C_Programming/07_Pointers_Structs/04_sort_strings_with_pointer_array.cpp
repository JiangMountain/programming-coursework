#include <stdio.h>
#include <string.h>
int main(void)
{
	char buf1[100], buf2[100], buf3[100];
	char *p[3] = {buf1, buf2, buf3};
	char *temp;
	int i, j;
	printf("输入3个字符串：\n");
    scanf("%s %s %s", p[0], p[1], p[2]);
    for (i = 0; i < 2; i++)
    {
    	for (j = 0; j < 2 - i; j++)
    	{
    		if (strcmp(p[j], p[j + 1]) > 0)
            {
                temp = p[j];
                p[j] = p[j + 1];
                p[j + 1] = temp;
            }
		}
	}
	printf("从小到大：%s %s %s\n", p[0], p[1], p[2]);
    return 0;
}
