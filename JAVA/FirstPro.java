import java.util.Scanner;
public class FirstPro {
    public static void main(String[] args) {
        int n,e,result=1;
        Scanner obj = new Scanner(System.in);
        n=obj.nextInt();
        e=obj.nextInt();
        for(int i=1;i<=e;i++){
            result=result*n;
        }
        System.out.println(result);
        obj.close();
    }
}
