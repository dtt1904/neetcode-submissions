class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = 1
        result = 0
        if len(height) <= 1: return 0
        area = 0
        while j<len(height):
            if height[i]<=height[j]:
                i = j
                j = i + 1
                result = result + area
                area = 0
            else:
                area = area + height[i]-height[j]
                j += 1
        reverse = i
        i = len(height)-1
        j = i - 1
        while j>reverse:
            if height[i]<=height[j]:
                i = j
                j = i-1
            else:
                result = result + height[i] - height[j]
                j -= 1
        return result