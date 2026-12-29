class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # need sort and range limited => bucket sort
        count = {}  
        freq = [[] for i in range(len(nums) + 1)]

        # hash map
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        # every key-val pair we added to dict (hash map)
        # count = index, val in index = list of numbers that appears count times
        for n, c in count.items():
            # this val n occurs c number of times
            freq[c].append(n)

        res = []
        for i in range(len(freq)-1, -1, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res