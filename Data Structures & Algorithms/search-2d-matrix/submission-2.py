"""
Given an 2d integer array where each row its sorted non decreasing order and the first integer of the row is greater than the last integer of the previous row, return true if the target integer exist else false

Brute force: Iterate through the array until finding the target however this is O(m * n) run time

How can we improve the run time?
Lets use binary search: left boundary on first integer of the matrix
and right boundary on the last integer of the matrix
and we use the first intger of the middle row calculated with the left and boundary. check if integer is >= grid[middle][0] and <= grid[middle][-1] 
after we find the row that the target could exist in we can binary search in there normally
"""

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        l, r = 0, len(matrix) - 1

        while(l <= r):
            middle = (l+r) // 2
            if target >= matrix[middle][0] and target <= matrix[middle][-1]:
                l, r = 0, len(matrix[0])
                while(l <= r):
                    m = (l+r) // 2
                    if matrix[middle][m] == target:
                        return True
                    elif matrix[middle][m] > target:
                        r = m - 1
                    else:
                        l = m + 1
                break
            elif target < matrix[middle][0]:
                r = middle - 1
            else:
                l = middle + 1
        
        return False

