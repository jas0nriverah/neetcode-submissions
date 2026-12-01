class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False 
        
        string1, string2 = {},{}

        for char in s1: 
            string1[char] = string1.get(char,0) + 1
        for char in s2[:len(s1)]:
            string2[char] = string2.get(char,0) + 1
        if string1 == string2:
            return True 
        l=0

        for r in range(len(s1),len(s2)):
            string2[s2[l]] -= 1
            string2[s2[r]] = string2.get(s2[r],0) + 1

            if string2[s2[l]] == 0: 
                del string2[s2[l]]
            l += 1
            if string1==string2:
                return True
        return False