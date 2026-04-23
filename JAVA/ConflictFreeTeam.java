import java.util.*;

public class ConflictFreeTeam {

    static int n, c;
    static ArrayList<Integer>[] graph;
    static int[] expertise;
    static boolean[] visited;

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        n = sc.nextInt();
        c = sc.nextInt();

        graph = new ArrayList[n];
        for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();

        for (int i = 0; i < c; i++) {
            int u = sc.nextInt() - 1;
            int v = sc.nextInt() - 1;
            graph[u].add(v);
            graph[v].add(u);
        }

        expertise = new int[n];
        for (int i = 0; i < n; i++) expertise[i] = sc.nextInt();

        visited = new boolean[n];
        int totalMaxExpertise = 0;

        for (int i = 0; i < n; i++) {
            if (!visited[i]) {
                ArrayList<Integer> component = new ArrayList<>();
                dfs(i, component);

                totalMaxExpertise += maxIndependentSet(component);
            }
        }

        System.out.println(totalMaxExpertise);
        sc.close();
    }

    // DFS to extract connected component
    static void dfs(int u, ArrayList<Integer> component) {
        visited[u] = true;
        component.add(u);
        for (int v : graph[u]) {
            if (!visited[v]) dfs(v, component);
        }
    }

    // Try all subsets in the small connected component
    static int maxIndependentSet(ArrayList<Integer> nodes) {
        int size = nodes.size();

        // Build conflict matrix for the component
        boolean[][] conflict = new boolean[size][size];
        for (int i = 0; i < size; i++) {
            for (int neighbor : graph[nodes.get(i)]) {
                int j = nodes.indexOf(neighbor);
                if (j != -1) {
                    conflict[i][j] = true;
                    conflict[j][i] = true;
                }
            }
        }

        int maxSum = 0;
        int totalSubsets = 1 << size;

        // Try all subsets
        for (int mask = 0; mask < totalSubsets; mask++) {
            boolean valid = true;
            int sum = 0;

            for (int i = 0; i < size; i++) {
                if ((mask & (1 << i)) != 0) {
                    for (int j = 0; j < size; j++) {
                        if (i != j && (mask & (1 << j)) != 0 && conflict[i][j]) {
                            valid = false;
                            break;
                        }
                    }
                    if (!valid) break;
                    sum += expertise[nodes.get(i)];
                }
            }

            if (valid) {
                maxSum = Math.max(maxSum, sum);
            }
        }

        return maxSum;
    }
}
