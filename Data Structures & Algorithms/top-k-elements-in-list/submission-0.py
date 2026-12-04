class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups = {}
        for i in nums:
            if i not in groups:
                groups[i] = 0
            groups[i] = groups[i]+1
        result = sorted(groups, key=groups.get, reverse = True)
        answer=[]
        for i in range(k):
            answer.append(result[i])
        return answer