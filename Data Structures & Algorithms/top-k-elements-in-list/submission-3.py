"""
Given a interger array nums and another integer k we want to return k most frequent elements within the array
So we can store teh count of each value in a hashmap but the question is
how can find the top k highest value in the hashmap without iterating through
it or sort?
what if we create a hashmap with key 1 - len(nums) - 1
because when we iterate through the array we can check how much time the 
element has been seen by checking the hashmap value
but how can we check how much times the element have been seen yet without
having to iterate through the array?
what if we also use a set containing tuples(value, count), we check if 
"""
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        mp = defaultdict(int)
        kfrequent = k
        res = []

        for n in nums:
            mp[n] += 1
        
        frequencylist = [[] for i in range(len(nums) + 1)]

        for key in mp:
            frequencylist[mp[key]].append(key)
        
        for i in range(len(frequencylist)-1, 0, -1):
            if kfrequent <= 0:
                break
            for element in frequencylist[i]:
                if kfrequent <= 0:
                    break
                res.append(element)
                kfrequent -= 1

        return res
        
