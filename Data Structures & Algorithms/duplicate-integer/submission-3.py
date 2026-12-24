class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_hash = {}
        for num in nums:
            if nums_hash.get(num) is not None:
                nums_hash[num] += 1
                return True
            else:
                nums_hash[num] = 1
        return False