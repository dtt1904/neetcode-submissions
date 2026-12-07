class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        m = (l+r)//2
        result = -1
        check = 0
        while l<=r:
            if nums[m]<target:
                l = m + 1
                m = (l+r)//2
            elif nums[m]>target:
                r = m-1
                m = (l+r)//2
            elif nums[m] == target:
                result = m
                break
        return result
