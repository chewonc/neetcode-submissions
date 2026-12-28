class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_hash = {}
        for i, num in enumerate(nums):
            nums_hash[num] = nums_hash.get(num, 0) + 1
        sorted_nums_list = sorted(nums_hash.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_nums_list[:k]]
        