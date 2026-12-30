class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        cache = [0] * n
        cache[0] = nums[0]
        cache[1] = max(nums[0], nums[1])
        for i in range(2, n):
            cache[i] = max(cache[i - 1], cache[i - 2] + nums[i])
        
        return cache[n-1]

