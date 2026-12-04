class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set()
        max = 0
        for i in range(len(nums)):
            hashset.add(nums[i])
        for x in hashset:
            if x-1 not in hashset:
                count = 1
                while x+1 in hashset:
                    count = count + 1
                    x = x + 1
                if count > max: max = count
            count = 1
        return max