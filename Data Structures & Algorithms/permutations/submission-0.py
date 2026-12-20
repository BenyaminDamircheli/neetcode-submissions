class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        def dfs(used, curr):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            
            for n in nums:
                if n not in used:
                    curr.append(n)
                    used.add(n)
                    dfs(used, curr)
                    curr.pop()
                    used.discard(n)
        
        dfs(set(), [])
        
        return res