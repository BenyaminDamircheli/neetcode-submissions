class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bot = 0, len(matrix) - 1
        target_row = None
        while top <= bot:
            mid = (top + bot) // 2
            if target < matrix[mid][0]:
                bot = mid - 1
            elif target > matrix[mid][-1]:
                top = mid + 1
            else:
                target_row = mid
                break
        
        if target_row == None:
            return False

        l, r = 0, len(matrix[0]) - 1
        while l <= r:
            mid = (l + r) // 2
            
            if matrix[target_row][mid] == target:
                return True
            elif target > matrix[target_row][mid]:
                l = mid + 1
            else:
                r = mid - 1
        
        return False