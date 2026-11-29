class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for row in matrix:
            left = 0
            right = len(row) -1

            if row[left] <= target <= row[right]: 
                while left <= right:
                    mid = (right + left) //2
                    if row[mid] > target:
                        right = mid -1
                    elif row[mid] < target:
                        left = mid +1
                    else:
                        return True
                
        return False