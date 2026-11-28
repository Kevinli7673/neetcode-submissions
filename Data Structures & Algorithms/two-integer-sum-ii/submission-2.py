"""
Given a array that is noncreasing order - essentially increasing but there can be same numbers return the two indice which their value
adds up to the target number (index is one base)

We have two pointers, left and right
if that combo is too small, we increase left and elsewhise we decrease right, this is because we know that the array is in non-decreasing order so going right is always gonna increase value while goes left
is gonna decrease the value
"""
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l, r = 0, len(numbers) - 1

        while l < r:
            if numbers[l] + numbers[r] < target:
                l += 1
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                return [l+1, r+1]