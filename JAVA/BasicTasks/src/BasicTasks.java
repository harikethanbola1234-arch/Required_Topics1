import java.util.*;
public class BasicTasks {
	public static void main(String args[]) {
		for(int i=0;i<5;i++) {
			System.out.println("Hari");
		}
		Scanner obj = new Scanner(System.in);
		int sq;
		sq = obj.nextInt();
		int b = (int) Math.pow(sq, 2);
		obj.nextLine();
		System.out.println(b);
		// Scanner obj = new Scanner(System.in);
		System.out.print("Enter your name:");
		String st = obj.nextLine();
		System.out.println("Hello "+st+", welcome to Java!");
		
	}
}
