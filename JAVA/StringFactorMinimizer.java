import java.util.*;

public class StringFactorMinimizer {
    static final int INF = Integer.MAX_VALUE / 2;

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String X = sc.nextLine();
        String Y = sc.nextLine();
        int S = sc.nextInt();
        int R = sc.nextInt();

        int n = X.length();
        int[] dpCount = new int[n + 1]; // minimum # of substrings
        int[] dpCost = new int[n + 1];  // corresponding String Factor

        Arrays.fill(dpCount, INF);
        Arrays.fill(dpCost, INF);
        dpCount[0] = 0;
        dpCost[0] = 0;

        Set<String> ySubstrs = getAllSubstrings(Y);
        Set<String> rySubstrs = getAllSubstrings(new StringBuilder(Y).reverse().toString());

        for (int i = 1; i <= n; i++) {
            for (int j = i - 1; j >= 0; j--) {
                String part = X.substring(j, i);

                if (ySubstrs.contains(part)) {
                    int newCount = dpCount[j] + 1;
                    int newCost = dpCost[j] + S;

                    if (newCount < dpCount[i] || (newCount == dpCount[i] && newCost < dpCost[i])) {
                        dpCount[i] = newCount;
                        dpCost[i] = newCost;
                    }
                }

                if (rySubstrs.contains(part)) {
                    int newCount = dpCount[j] + 1;
                    int newCost = dpCost[j] + R;

                    if (newCount < dpCount[i] || (newCount == dpCount[i] && newCost < dpCost[i])) {
                        dpCount[i] = newCount;
                        dpCost[i] = newCost;
                    }
                }
            }
        }

        if (dpCount[n] == INF) {
            System.out.println("Impossible");
        } else {
            System.out.println(dpCost[n]);
        }
        sc.close();
    }

    // Generates all substrings of a string and stores in a Set
    private static Set<String> getAllSubstrings(String s) {
        Set<String> substrings = new HashSet<>();
        int len = s.length();
        for (int i = 0; i < len; i++) {
            StringBuilder sb = new StringBuilder();
            for (int j = i; j < len; j++) {
                sb.append(s.charAt(j));
                substrings.add(sb.toString());
            }
        }
        return substrings;
    }
}
