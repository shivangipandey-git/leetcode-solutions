from typing import List
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        triplet = []
        if len(nums)<3:
            return []
        for i in range (len(nums)-2):
            left = i+1
            right = len(nums)-1
            if nums[i] == nums[i-1] and i>0:
                continue
            while left < right:
                check = nums[left] + nums[right]
                if check == -nums[i]:
                    add = [nums[i], nums[left], nums[right]]
                    triplet.append(add)
                if check > -nums[i]:
                    right -= 1
                elif check < -nums[i]:
                    left += 1
                else:
                    left += 1
                    right -= 1
                    while left < right and nums[left-1] == nums[left]:
                        left += 1
        return triplet
                
                
