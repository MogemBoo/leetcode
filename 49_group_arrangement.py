from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1;
            anagram_map[tuple(count)].append(s)
        return list(anagram_map.values())

if __name__ == "__main__":

    solution = Solution()
    

    test_strs = [""]
    

    result = solution.groupAnagrams(test_strs)
    

    print("Test Input:", test_strs)
    print("Your Output:", result)