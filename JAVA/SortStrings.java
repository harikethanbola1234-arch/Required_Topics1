import java.util.Arrays;

public class SortStrings {
    public static void main(String[] args) {
        String[] arr = {"banana", "apple", "orange", "grape"};
        Arrays.sort(arr);
        for (String s : arr) {
            System.out.println(s);
        }
    }    
}
