# Leetcode 1572 : Matrix Diagonal Sum
# Difficulty : Easy

class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        total = 0
        n = len(mat)
        for i in range(n):
            total += mat[i][i]
            if i != n - 1 - i:
                total += mat[i][n - 1 - i]
        return total