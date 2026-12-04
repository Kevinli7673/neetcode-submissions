"""
Given a array of integers where all integers inside are unique and sorted in ascending order, find the target integer. run in O(logn)

Brute force: we iterate through the array once and compare each integer to the target. However, this method has a run time of O(n)

Idea: We use binary search, find the middle of the array, check if that number is either smaller, larger or equal to the target. Then we can make the middle number eith the left or right boundary of our next search. This is O(logn) since we're cutting half the array each iteartion
"""
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums) - 1

        while(l <= r):

            middle = (l + r) // 2
            if nums[middle] == target:
                return middle
            elif nums[middle] < target:
                l = middle + 1
            else:
                r = middle - 1
        
        return -1