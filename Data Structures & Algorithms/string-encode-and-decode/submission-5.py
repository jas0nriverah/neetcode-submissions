from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + '#' + s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':      # find the delimiter
                j += 1
            length = int(s[i:j])    # length is from i to j
            word = s[j+1 : j+1+length]  # extract the word
            res.append(word)
            i = j + 1 + length      # move i to the start of the next block
        return res