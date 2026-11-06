class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for str in strs:
            encoded_string += f"{len(str)}"
            encoded_string += "#"
            encoded_string += str
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        index_1 = 0
        index_2 = 0
        while index_1 != len(s):
            if s[index_2] != "#":
                index_2 += 1
            else:
                len_str = int(s[index_1: index_2])
                index_2 += 1
                index_1 = index_2
                index_2 += len_str
                decoded_strs.append(s[index_1: index_2])
                index_1 = index_2
        return decoded_strs 

        
