class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        s1_count = {}
        for ch in s1:
            if ch not in s1_count:
                s1_count[ch] = 1
            else:
                s1_count[ch] += 1
        s2_count = {}
        for right in range (0, len(s2)):
            if s2[right] not in s2_count:
                s2_count[s2[right]] = 1
            else:
                s2_count[s2[right]] += 1
            if (right > (len(s1)-1)):
                leaving = right - len(s1)
                s2_count[leaving] -= 1
                if s2_count[leaving] == 0:
                    s2_count.pop(leaving)
            if s1_count == s2_count:
                return True
        return False
