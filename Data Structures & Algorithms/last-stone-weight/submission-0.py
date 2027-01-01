class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while stones:
            if len(stones) == 1:
                break
            y, x = heapq.heappop(stones), heapq.heappop(stones)
            if x > y:
                new_weight = y - x
                heapq.heappush(stones, new_weight)

        return abs(stones[0]) if stones else 0