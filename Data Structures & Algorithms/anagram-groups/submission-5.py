class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_hash = {}
        anagram_list = []
        for string in strs:
            # use sorted string as key of the hash map of strings
            sorted_key = "".join(sorted(string))
            strs_hash.setdefault(sorted_key, []).append(string)

        return list(strs_hash.values())