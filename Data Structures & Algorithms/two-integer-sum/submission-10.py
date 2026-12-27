class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {}
        for index in range(len(nums)):

            leftover = target - nums[index]
            if leftover in nums_hash:
                j = index
                i = nums_hash[leftover]
            
            nums_hash[nums[index]] = index

        return [i, j]
