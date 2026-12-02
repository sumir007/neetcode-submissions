class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)
        for i in range(r):
            if target <= matrix[i][-1]:
                e = len(matrix[i]) - 1
                while(l<=e):
                    mid = (l + e) // 2
                    if target > matrix[i][mid]:
                        l = mid + 1
                    elif target < matrix[i][mid]:
                        e = mid - 1
                    else:
                        return True
                return False
        return False


        