class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        res = hi

        while lo < hi:
            k = (lo + hi) // 2
            total_time = 0

            for p in piles:
                total_time += math.ceil(float(p) / k)
            
            if total_time <= h:
                res = k
                hi = k 
            else:
                lo = k + 1
        
        return res
