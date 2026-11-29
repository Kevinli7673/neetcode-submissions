"""
Given an array nums, return all the sublist containting 3 number each
that add up to zero, where all the combination of indice are distinct

first idea:
we sort the array, so that its non descending order. We can have three
pointers, i, l, and r, where we have a normal for loop where for each
iteration we'll move l and r left and right to find the zeros
example: 
nums = [-1,0,1,2,-1,-4]
sortednums = [-4, -1, -1, 0, 1, 2]
we also have to keep a set for the triplet combination so that we don't
accidently return the a duplicate
"""
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        seen = set()

        nums.sort()

        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
        
            while l < r:
                if nums[i] + nums[l] + nums[r] < 0:
                    l += 1
                elif nums[i] + nums[l] + nums[r] > 0:
                    r -= 1
                else:
                    if (nums[i], nums[l] , nums[r]) not in seen:
                        seen.add((nums[i], nums[l] , nums[r]))
                        res.append([nums[i], nums[l] , nums[r]])
                    l += 1
                    r -= 1
        return res


