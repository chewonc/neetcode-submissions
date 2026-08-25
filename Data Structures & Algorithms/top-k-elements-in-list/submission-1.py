
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        results = defaultdict(int) # elem : frequency
        for elem in nums:
            results[elem] += 1
        
        ordered_results = sorted(results.keys(), key=lambda x: results[x], reverse=True)
        return ordered_results[:k]
            