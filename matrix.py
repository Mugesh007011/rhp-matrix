import java.util.*;

public class Main {

    public static void main(String[] args) {

        int[][] matrix = {
            {100, 50, 200, 300, 1000},
            {400, 100, 600, 700, 2000},
            {900, 50, 2, 1, 500}
        };

        int n = matrix.length;
        int m = matrix[0].length;

        int[][] dp = new int[n][m];

        
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {

                if (i == 0 && j == 0) {
                    dp[i][j] = matrix[i][j];
                } 
                else if (i == 0) {
                    dp[i][j] = dp[i][j - 1] + matrix[i][j];
                } 
                else if (j == 0) {
                    dp[i][j] = dp[i - 1][j] + matrix[i][j];
                } 
                else {
                    dp[i][j] = matrix[i][j] + Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        System.out.println("DP Matrix:");
        Arrays.stream(dp).forEach(row -> System.out.println(Arrays.toString(row)));

     
        System.out.println("Maximum Path Sum = " + dp[n - 1][m - 1]);
    }
}