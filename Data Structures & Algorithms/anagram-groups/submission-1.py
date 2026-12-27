class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_hash = {}
        anagram_list = []
        for i, str in enumerate(strs):
            # use sorted string as key of the hash map of strings
            sorted_key = "".join(sorted(str))
            strs_hash.setdefault(sorted_key, []).append(i)

        for key in strs_hash:
            val_str_list = []
            for val_str_idx in strs_hash[key]:
                val_str_list.append(strs[val_str_idx])
                
            anagram_list.append(val_str_list)


        return anagram_list