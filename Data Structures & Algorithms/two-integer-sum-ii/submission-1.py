class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers)-1
        check = 1
        result = []
        while check!=0 :
            if numbers[i]+numbers[j] > target:
                j = j - 1
            elif numbers[i]+numbers[j] < target:
                i = i + 1
            else: check = 0
        result.append(i+1)
        result.append(j+1)
        return result