class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        result = []
        digitToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        
        def dfs(i, curr_str):
            if len(curr_str) == len(digits):
                result.append(curr_str)
                return
            
            for c in digitToChar[digits[i]]:
                dfs(i + 1, curr_str + c)
        
        dfs(0, "")

        return result
        

            
            
            