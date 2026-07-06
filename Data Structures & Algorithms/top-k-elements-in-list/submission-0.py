class Solution:
    def countElemsDict(self, nums: List[int]) -> dict:
        count_elems_dict = {}
        for num in nums:
            if num in count_elems_dict: 
                count_elems_dict[num] += 1
            else:
                count_elems_dict[num] = 1

        return count_elems_dict

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_elems_dict = self.countElemsDict(nums)
        sorted_count_tuple_list = sorted(count_elems_dict.items(), key = lambda x: x[1], reverse = True)
        return [key for key, value in sorted_count_tuple_list[0 : k]]
