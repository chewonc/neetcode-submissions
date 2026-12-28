class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # need sort and range limited => bucket sort
        counts = [0] * 2001
        for num in nums:
            counts[num+1000] += 1
        
        buckets = [[] for _ in range(max(counts) + 1)]
        for i, count in enumerate(counts):
            if count > 0:
                buckets[count].append(i-1000)

        nums_index = 0
        for bucket in reversed(buckets):
            for num in bucket:
                nums[nums_index] = num
                nums_index += 1
        return nums[:k]