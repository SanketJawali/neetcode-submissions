class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        sig1 = [0] * 26
        for c in s1:
            sig1[ord(c) - ord('a')] += 1
        
        l, r = 0, 0
        sig = [0] * 26
        for r in range(0, len(s2)):
            sig[ord(s2[r]) - ord('a')] += 1
            if (r - l + 1) == len(s1):
                if sig == sig1:
                    return True
                sig[ord(s2[l]) - ord('a')] -= 1
                l += 1
        
        return False
