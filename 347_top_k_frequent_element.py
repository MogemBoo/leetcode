from typing import List
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        result = []
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        for i in range(k):
            temp = max(hashmap, key=hashmap.get)
            result.append(temp)
            del hashmap[temp]
        return result

if __name__ == "__main__":

    solution = Solution()
    

    test_strs = [1,2,1,2,1,2,3,1,3,2]
    

    result = solution.topKFrequent(test_strs, 2)
    

    print("Test Input:", test_strs)
    print("Your Output:", result)