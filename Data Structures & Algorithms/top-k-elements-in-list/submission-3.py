class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_hash = {}
        for i, num in enumerate(nums):
            nums_hash[num] = nums_hash.get(num, 0) + 1
        sorted_nums_list = sorted(nums_hash, key=nums_hash.get, reverse=True)
        return sorted_nums_list[:k]
        