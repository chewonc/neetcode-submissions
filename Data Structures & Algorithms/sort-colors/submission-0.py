class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # range of num vals limited => bucket sort
        counts = [0] * (2+1)
        for num in nums:
            counts[num] += 1

        nums_pointer = 0
        for i, count in enumerate(counts):
            for j in range(count):
                nums[nums_pointer] = i
                nums_pointer += 1        