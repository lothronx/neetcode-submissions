class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        length_row, length_col = len(matrix[0]), len(matrix)
        
        if not (length_row or length_col):
            return False
        
        length = length_row * length_col
        
        l = 0
        r = length - 1
        while l <= r:
            mid = (l + r) // 2
            i, j = divmod(mid, length_row)
            if matrix[i][j] == target:
                return True
            if matrix[i][j] > target:
                r = mid - 1
            else:
                l = mid + 1
        
        return False