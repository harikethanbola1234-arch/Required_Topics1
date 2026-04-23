class Student{
    String name;
    int age;
    void display(){
        System.out.println("Name : "+name);
        System.out.println("Age : "+age);
        System.out.println("-------------");
    }
}

public class Main{
    public static void main(String args[]){
        Student s1 = new Student();
        s1.name = "Hari";
        s1.age = 21;
        Student s2 = new Student();
        s2.name = "Kethan";
        s2.age = 21;
        s1.display();
        s2.display();
    }
}