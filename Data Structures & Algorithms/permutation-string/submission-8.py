class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
            
        string1,string2 = {},{}

        for c in s1: 
            string1[c] = string1.get(c,0) + 1

        for c in s2[:len(s1)]:
            string2[c] = string2.get(c,0) + 1
        
        if string1 == string2:
            return True

        l=0        
        for right in range(len(s1),len(s2)):
            string2[s2[right]] = string2.get(s2[right], 0) + 1
            string2[s2[l]] -= 1
            if string2[s2[l]] == 0:
                del string2[s2[l]]
            l+=1
            if string1 == string2:
                return True
        return False
