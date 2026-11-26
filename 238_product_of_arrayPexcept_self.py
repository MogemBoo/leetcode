class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [0] * len(nums)
        left_count = 1;
        for i in range(len(nums)):
            if i == 0:
                left[i] = 1
                left_count = nums[i]
                continue
            left[i] = left_count
            left_count = (left_count * nums[i])
        right = [0] * len(nums)
        right_count = 1
        for i in range(len(nums)):
            j = len(nums) - i - 1
            if j == (len(nums) - 1):
                right[j] = 1
                right_count = nums[j]
                continue
            right[j] = right_count
            right_count = (right_count * nums[j])
        result = [0] * len(nums)
        for i in range(len(nums)):
            result[i] = left[i] * right[i]
        return result

if __name__ == "__main__":

    solution = Solution()
    

    test_strs = [2,1,3,4]
    

    result = solution.productExceptSelf(test_strs)
    

    print("Test Input:", test_strs)
    print("Your Output:", result)