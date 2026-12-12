from typing import List

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        check_nums = {}
        for num in nums:
            check_nums[num] = check_nums.get(num, 0) + 1
        bucket = [[] for _ in range (len(nums)+1)]

        for num, count in check_nums.items():
            bucket[count].append(num)

        result = []
        for i in range (len(bucket)-1, 0, -1):
            for num in bucket[i]:
                result.append(num)
                if k == len(result):
                    return result