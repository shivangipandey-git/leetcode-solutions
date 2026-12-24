class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        check = {}
        best = 0
        left = 0
        for right in range (len(s)):
            if s[right] in check:
                check[s[right]] += 1
            else:
                check[s[right]] = 1
            value = max(check.values())
            while ((right-left+1)-value) > k:
                check[s[left]] -= 1
                left += 1
            best = max(best, (right-left+1))
        return best