/*
// Fibonacci Series
#include<stdio.h>
void main()
{
	int i,n,a=0,b=1,temp;
	scanf("%d",&n);
	for(i = 0;i<n;i++)
	{
		printf("%d ",a);
		temp = a+b;
		a = b;
		b = temp;
	}
}

// Palindrome
#include<stdio.h>
#include<string.h>
void main()
{
	int temp=0,i,count=0;
	char ch[20];
	scanf("%s",ch);
	char arr[20];
	for(i = 0;ch[i]!='\0';i++)
	{
		count+=1;
	}
	for(i=count-1;i>=0;i--)
	{
		arr[temp]=ch[i];
		temp++;
	}
	arr[temp]='\0';
	if(strcmp(ch,arr)==0)
	{
		printf("Palindrome");	
	}
	else
	{
		printf("Not Palindrome");
	}
}

// Leap Year
#include<stdio.h>
void main()
{
	int year;
	scanf("%d",&year);
	if((year%4==0 && year%100 !=0)|| (year%400 ==0 && year%100==0))
	{
		printf("Leap Year");
	}
	else
	{
		printf("Not Leap Year");
	}
}

// Factorial
#include<stdio.h>
int fact(int n)
{
	if(n==0 || n==1)
	{
		return 1;
	}
	else
	{
		return n*fact(n-1);
	}
}
void main()
{
	int n;
	scanf("%d",&n);
	printf("%d",fact(n));
}

// GCD
#include<stdio.h>
int gcd(a,b)
{
	if(b==0)
	{
		return a;
	}
	else
	{
		return gcd(b,a%b);
	}
}
void main()
{
	int a,b;
	scanf("%d%d",&a,&b);
	printf("%d",gcd(a,b));
}

// Armstrong
#include<stdio.h>
#include<math.h>
void main()
{
	int count = 0,rem,sum = 0,temp,num;
	scanf("%d",&num);
	temp = num;
	while(temp>0)
	{
		count++;
		temp = temp/10;
	}
	temp = num;
	while(temp>0)
	{
		rem = temp%10;
		sum = sum + pow(rem,count);
		temp=temp/10;
	}
	if(sum == num)
	{
		printf("Armstrong");
	}
	else
	{
		printf("Not an Armstrong");
	}
}*/

#include <stdio.h>
#include <math.h>

// function to check Armstrong number
int arm(int num) {
    int count = 0, rem, sum = 0, temp;
    temp = num;

    // count digits
    while (temp > 0) {
        count++;
        temp /= 10;
    }

    temp = num;
    while (temp > 0) {
        rem = temp % 10;
        sum += pow(rem, count);
        temp /= 10;
    }

    if (sum == num)
        return 1;
    else
        return 0;
}

int main() {
    int num, i;
    scanf("%d", &num);

    for (i = 1; i <= num; i++) {
        if (arm(i) == 1) {
            printf("%d ", i);
        }
    }
    return 0;
}

