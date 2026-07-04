class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        array_vals = set()
        for i in range(0, len(nums)):
            if nums[i] in array_vals:
                return True
            array_vals.add(nums[i])
        return False
