class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map = {} # val : index

        # iterate thru every val in arr
        for i, n in enumerate(nums):
            diff = target - n
            if diff in prev_map:
                return [prev_map[diff], i]
            # update hashmap if cant find solution
            prev_map[n] = i
        return 
        