import java.util.*;

public class BoardGame {

    // Simple class to represent a cell in the grid along with how many moves it took to reach it
    static class Cell {
        int row;
        int col;
        int moves;

        Cell(int row, int col, int moves) {
            this.row = row;
            this.col = col;
            this.moves = moves;
        }
    }

    public static int findMinimumMoves(
        int[][] grid, int[] source, int[] destination, int[] moveRule) {

        int rows = grid.length;
        int cols = grid[0].length;

        // 4 possible directions with transformation based on the move rule
        int[][] directions = {
            { moveRule[0], moveRule[1] },             // forward
            { moveRule[1], -moveRule[0] },            // right (90° clockwise)
            { -moveRule[1], moveRule[0] },            // left (90° anti-clockwise)
            { -moveRule[0], -moveRule[1] }            // back (180° rotation)
        };

        // Track visited cells to avoid infinite loops
        boolean[][] visited = new boolean[rows][cols];

        // BFS queue to explore all possible paths layer by layer
        Queue<Cell> queue = new LinkedList<>();

        int startX = source[0], startY = source[1];
        int destX = destination[0], destY = destination[1];

        // Start BFS from the source cell
        queue.offer(new Cell(startX, startY, 0));
        visited[startX][startY] = true;

        while (!queue.isEmpty()) {
            Cell current = queue.poll();

            // If we reached the destination, return the number of moves
            if (current.row == destX && current.col == destY) {
                return current.moves;
            }

            // Try moving in all four directions
            for (int[] dir : directions) {
                int nextRow = current.row + dir[0];
                int nextCol = current.col + dir[1];

                // Check bounds and whether the cell is unvisited and open (0)
                if (nextRow >= 0 && nextRow < rows &&
                    nextCol >= 0 && nextCol < cols &&
                    !visited[nextRow][nextCol] &&
                    grid[nextRow][nextCol] == 0) {

                    visited[nextRow][nextCol] = true;
                    queue.offer(new Cell(nextRow, nextCol, current.moves + 1));
                }
            }
        }

        // If we exhaust all options and can't reach the destination
        return -1;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        // Reading grid dimensions
        int M = sc.nextInt();
        int N = sc.nextInt();

        // Reading the grid
        int[][] grid = new int[M][N];
        for (int i = 0; i < M; i++) {
            for (int j = 0; j < N; j++) {
                grid[i][j] = sc.nextInt();
            }
        }

        // Reading source, destination, and move rule
        int[] source = { sc.nextInt(), sc.nextInt() };
        int[] destination = { sc.nextInt(), sc.nextInt() };
        int[] moveRule = { sc.nextInt(), sc.nextInt() };

        // Finding and printing the minimum number of moves
        int result = findMinimumMoves(grid, source, destination, moveRule);
        System.out.println(result);
        sc.close();
    }
}
