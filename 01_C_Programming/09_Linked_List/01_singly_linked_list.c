
/* run this program using the console pauser or add your own getch, system("pause") or input loop */
#include<stdio.h>               
#include<stdlib.h>
typedef struct node
{
	int number;
	struct node *next;
}node;

int main(int argc,char* argv[])
{
	//memory for numbers
	node *list =NULL;
	int i=1;
	//FOR each command line
	for(i=1;i<argc;i++)
	{
		int number=atoi(argv[i]);
		node *n=malloc(sizeof(node));
		if(n==NULL)
		{
			return 1;
		}
		n->number=number;
		n->next=NULL;
		
		//prepend node to list
		n->next=list;// because list=null in the first loop,so would't point to itself
		list=n;
	}
	
	//print numbers
	node *ptr=list;
	while(ptr!=NULL)
	{
		printf("%i\n",ptr->number);
		ptr=ptr->next;
	}
	
	// free memory
	ptr=list;
	while(ptr!=NULL)
	{
		node* next=ptr->next;
		free(ptr);
		ptr=next;
	}
	
			
}

