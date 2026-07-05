class Solution:
    def countAlphabets(self, user_str: str) -> dict:
        str_alpha_dict = {}
        for letter in user_str:
            if letter not in str_alpha_dict:
                str_alpha_dict[letter] = 1
            else:
                str_alpha_dict[letter] += 1
        return str_alpha_dict

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_dict_ana_list = []
        group_str_ana_list = []
        for str in strs:
            str_alpha_dict = self.countAlphabets(str)
            if str_alpha_dict in group_dict_ana_list:
                group_str_ana_list[group_dict_ana_list.index(str_alpha_dict)] += [str]
            else:
                group_dict_ana_list += [str_alpha_dict]
                group_str_ana_list += [[str]]

        return group_str_ana_list