/*#include<iostream>
// To avoid to write std all time
using namespace std; 
int main()
{
	int file_size = 100;
	double sales = 9.99;
	std::cout << file_size ;
	
	int a = 1;
	int b = 2;
	int temp = a;
	a = b;
	b = temp;
	
	cout << a;
	cout << b;
	
	return 0;
}*/

#include<iostream>
using namespace std;
int main()
{
	//const double pi = 3.14;
	/*double x = 10;
	int y = 5;
	double z;
	z = (x+10)/(3*y);
	std :: cout << "z = " << z <<" Hari";
	return 0;*/
	int sales = 95000;
	double stateTax = sales * .04 , CountryTax = sales * .02;
	cout << "Total Taxes are : " << stateTax+CountryTax << endl;
	cout << "Total Sales are : " << sales-(stateTax+CountryTax)    << endl;
	
}
