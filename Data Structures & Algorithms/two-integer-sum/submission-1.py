class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        possible_leftovers = {}
        list_nums = []

        for i in range(0, len(nums)):
            if nums[i] in possible_leftovers:
                list_nums += [i, possible_leftovers[nums[i]]]
                list_nums.sort()
                return list_nums

            possible_leftovers[target - nums[i]] = i


        