class Solution:
    def recordFreqHashTable(self, user_str: str) -> dict:
        freq_str = {}
        for letter in user_str:
            if letter in freq_str:
                freq_str[letter] += 1
            else:
                freq_str[letter] = 1
        return freq_str

    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = self.recordFreqHashTable(s)
        freq_t = self.recordFreqHashTable(t)
        return (freq_s == freq_t)
