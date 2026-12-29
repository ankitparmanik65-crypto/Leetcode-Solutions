class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle = []

        for row_num in range(numRows):
            # Initialize the current row with 1s
            row = [1] * (row_num + 1)
            
            # Fill interior elements using the sum of two elements above
            for j in range(1, row_num):
                row[j] = triangle[row_num - 1][j - 1] + triangle[row_num - 1][j]
                
            triangle.append(row)

        return triangle