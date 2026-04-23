// Prime
/*#include<stdio.h>
void main()
{
	int n,flag=0,i;
	scanf("%d",&n);
	for(i=2;i<=n/2;i++)
	{
		if(n%i==0)
		{
			flag=1;
			break;
		}
	}
	if(flag==1) printf("NOT PRIME");
	else printf("PRIME");
}

// Prime Series
#include<stdio.h>
void main()
{
	int n,i,j,sam=0;
	int st,en;
	scanf("%d%d",&st,&en);
	for(i=st;i<=en;i++)
	{
		sam=0;
		for(j=2;j<=i/2;j++)
		{
			if(i%j==0)
			{
				sam=1;
				break;
			}
		}
		if(sam==0) printf("%d ",i);
		else continue;
	}
}

// Prime using pointers
#include<stdio.h>
void main()
{
	int n,flag=0,i;
	int *p=&n;
	scanf("%d",p);
	for(i=2;i<=*p/2;i++)
	{
		if(*p%i==0)
		{
			flag=1;
			break;
		}
	}
	if(flag==1) printf("NOT PRIME");
	else printf("PRIME");
}

// Factorial using Function
#include<stdio.h>
int fact(int n)
{
	if(n==1) return 1;
	else return n*fact(n-1);
}
void main()
{
	int n;
	scanf("%d",&n);
	printf("%d",fact(n));
}
// Factorial
#include<stdio.h>
void main()
{
	int n,prod=1,i;
	scanf("%d",&n);
	for(i=n;i>0;i--)
	{
		prod*=i;
	}
	printf("%d",prod);
}
// Factorial using Pointer
#include<stdio.h>
void main()
{
	int n,prod=1,i;
	int *p=&n;
	scanf("%d",p);
	for(i=*p;i>0;i--)
	{
		prod*=i;
	}
	printf("%d",prod);
}
// Fibonacci
#include<stdio.h>
void main()
{
	int n1=0,n2=1,i,n3,n;
	scanf("%d",&n);
	printf("%d %d",n1,n2);
	for(i=2;i<n;i++)
	{
		n3=n1+n2;
		printf(" %d",n3);
		n1=n2;
		n2=n3;
	}
}
// Fibonacci using pointers
#include<stdio.h>
void main()
{
	int n1=0,n2=1,i,n3,n;
	int *p=&n;
	scanf("%d",p);
	printf("%d %d",n1,n2);
	for(i=2;i<*p;i++)
	{
		n3=n1+n2;
		printf(" %d",n3);
		n1=n2;
		n2=n3;
	}
}
// Array Reverse
#include<stdio.h>
void main()
{
	int size,i;
	scanf("%d",&size);
	int arr[size];
	for(i=0;i<size;i++) scanf("%d",&arr[i]);
	for(i=size-1;i>=0;i--) printf("%d ",arr[i]);
}
// String Length
#include<stdio.h>
void main()
{
	int len=0,i;
	char ch[100];
	scanf("%[^\n]",ch);
	for(i=0;ch[i]!='\0';i++)
	{
		len++;
	}
	printf("%d",len);
}
// String Reverse
#include<stdio.h>
void main()
{
	int len=0,i,j;
	char ch[100];
	char *p=ch;
	scanf("%[^\n]",p);
	for(i=0;p[i]!='\0';i++);
	for(j=i;j>=0;j--) printf("%c",p[j]);
}

#include<stdio.h>
void main()
{
	int a,b;
	int *p=&a,*p1=&b;
	scanf("%d%d",p,p1);
	*p=*p+*p1;
	*p1=*p-*p1;
	*p=*p-*p1;
	printf("%d %d",*p,*p1);
}

#include<stdio.h>
#include<string.h>
void main()
{
	char s[100];
	int i,j,k=0;
	scanf("%[^\n]",s);
	for(i=0;s[i]!='\0';i++);
	char temp[100];
	for(j=i-1;j>=0;j--) {
		temp[k]=s[j];
		k++;	
	}
	temp[k]='\0';
	printf("%s",temp);
	if(strcmp(s,temp)==0) printf("PALINDROME");
	else printf("NOT PALINDROME");
}*/

#include<stdio.h>
#include<math.h>
int main()
{
	int n,rem,count=0,sum=0;
	scanf("%d",&n);
	int m=n,temp=n;
	while(n>0)
	{
		count++;
		n=n/10;
	}
	while(m>0)
	{
		rem=m%10;
		sum+=pow(rem,count);
		m=m/10;
	}
	if(sum==temp) printf("ARMSTRONG");
	else printf("NOT ARMSTRONG");
	printf("%d",count);
}
