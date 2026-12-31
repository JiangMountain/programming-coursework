#include<stdio.h>
#include<stdlib.h>
typedef struct node
{
	int number;
	struct node *next;
}
node; 

int main(int argc,char *argv[])
{
	node *list=NULL;
	
	//第一个循环全部指向完后，才会执行第二个循环 
	//for each command line
	for(int i=1;i<argc;i++)
	{
		//conver argument to int
		int number=atoi(argv[i]);
		
		//allocate node for number
		node *n=malloc(sizeof(node));
		if(n==NULL)
		{
			return 1;
		}
		n->number =number;
		n->next=NULL;
		
		//if list is empty
		if(list==NULL)
		{
			//the node is the whole list
			list=n;
		}
		
		// if list has numbers already
		else
		{
			 //iterate over nodes in list
			 for(node *ptr=list;ptr!=NULL;ptr=ptr->next)
			 {
			 	//if at the of list
			 	if(ptr->next==NULL)
			 	{
			 		//append node
					ptr->next=n;
					break;
			 	}

			 }
		}
		           			                 
	}
	// print numbers
	for(node* ptr=list;ptr!=NULL;ptr=ptr->next)
	{
		printf("%i\n",ptr->number);
	}
	
	//free memory
	node *ptr=list;
	while(ptr!=NULL)
	{
		node *next=ptr->next;
		free(ptr);
		ptr=next;
	}	
}
