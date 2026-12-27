class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_hash = {}
        anagram_list = []
        for str in strs:
            # use sorted string as key of the hash map of strings
            sorted_key = "".join(sorted(str))
            strs_hash.setdefault(sorted_key, []).append(str)

        for value in strs_hash.values():
            anagram_list.append(value)

        return anagram_list