from typing import List

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        check = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in check:
                check[key] = []
            check[key].append(word)
        return List(check.values())