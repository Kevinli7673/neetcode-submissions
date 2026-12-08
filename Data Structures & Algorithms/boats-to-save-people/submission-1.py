"""
Given a array of people where each indice holds the weight of the 
that individual. Return the amt of boats that is required to hold all people with a given limit that each boat can hold

How do we know math wise how much a boat can hold after a person is put into it? limit - people[i] = amt of weight we can put afterward

Brute force: we create list length of limit
where each list stores the weight
we we reach a new weight we itearte through the arrays checking for the
first number that is <= limit - current weight then we add to it
whenever we add to a new array we add one to res or we can use a set to check how much indice we used and return the length of that
Also the boat can carry at most two people, so we can create each indice as a tuple (amt of people, weight)

Is there a better way:
We can sort it so that its smallest to biggest, and use two pointers
this works we because each boat can only store two people
we do l + r and check it to the limit if its smaller or equal we add to res and continue both l and r
if its bigger we move r only
"""
class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        
        res = 0
        l, r = 0, len(people) -1

        people.sort()

        while l <= r:
            print(l, r)
            if people[l] + people[r] <= limit:
                res += 1
                l += 1
                r-= 1
            else:
                res += 1
                r -= 1

        return res




