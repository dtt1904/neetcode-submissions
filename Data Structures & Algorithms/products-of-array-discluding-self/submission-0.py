class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        result = []
        countz = 0
        for i in range(len(nums)):
            if nums[i]!=0:
                p = p * nums[i]
            else:
                countz = countz+ 1

        if countz > 1:
            for i in range(len(nums)):
                result.append(0)
        elif countz == 1:
            for i in range(len(nums)):
                if nums[i] != 0:
                    result.append(0)
                else:
                    result.append(p)
        elif countz == 0:
            for i in range(len(nums)):
                result.append(int(p/nums[i]))
        return result