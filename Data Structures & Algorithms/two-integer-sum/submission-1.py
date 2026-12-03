class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # head 
        # tail
        i = 0 
        j = len(nums) - 1 
        while i < j:

            if (nums[i] + nums[j]) == target:
                return list([i,j])

            j -= 1

            if i == j:
                i += 1
                j = len(nums) - 1
        return list()