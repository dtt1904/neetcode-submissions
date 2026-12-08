class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        result = 0
        if l == r: return nums[l]
        while l<r:
            m = (l+r)//2
            print(l,m,r)
            if nums[m]>nums[r]:
                l = m + 1
            elif nums[m]<nums[r]:
                r = m
            if l == r: 
                result = nums[l]
        return result