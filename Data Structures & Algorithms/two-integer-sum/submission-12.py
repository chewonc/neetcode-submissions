class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {}
        for index, num in enumerate(nums):

            leftover = target - num
            if leftover in nums_hash:
                i = nums_hash[leftover]
                j = index
                return [i, j]
            
            nums_hash[num] = index

        return None