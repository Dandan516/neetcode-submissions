from collections import Counter

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        freq = Counter(nums)
        print(freq)
        product = dict.fromkeys([i for i in range(-30, 31)], 0)
        for i in range(-30, 31) :
            answer = 1
            for key in freq:
                if key == i:
                    answer *= key**(freq[key]-1)
                else:
                    answer *= key**freq[key]
            product[i] = answer
            
        return [product[num] for num in nums]
            