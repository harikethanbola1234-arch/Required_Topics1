#include<stdio.h>
int main()
{
	int n,number,size,i,j,min;
	scanf("%d",&n);
	size=2*n-1;
	for(i=0;i<size;i++)
	{
		for(j=0;j<size;j++)
		{
			if(i<j && i<size-1-i && i<size-1-j) min = i;
			else if(j<size-1-i && j<size-1-j) min = j;
			else if(size-1-i<size-1-j) min = size-1-i;
			else min = size-1-j;
			number = n-min;
			printf("%d ",number);
		}
		printf("\n");
	}
	return 0;
}
