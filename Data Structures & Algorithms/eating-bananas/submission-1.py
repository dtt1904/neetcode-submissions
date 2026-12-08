class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles);
        check = 0
        while l<=r:
            m = (l+r)//2
            print(m)
            total = 0
            for i in range(len(piles)):
                if piles[i] % m != 0:
                    total = total + piles[i]//m + 1
                elif piles[i] % m == 0:
                    total = total + piles[i]//m
            if total <= h:
                r = m - 1
                result = m
            elif total > h:
                l = m +1
            print(total,l,m,r)
        return result