class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []
        n = len(digits)
        dic = {2:"abc", 3:"def", 4:"ghi", 5:"jkl", 6:"mno", 7:"pqrs", 8:"tuv", 9:"wxyz"}

        def backtrack(start, current):
            if len(current) > 0 and len(current) == n:
                result.append("".join(current))

            for i in range(start, n):
                for dig in dic[int(digits[i])]:
                    current.append(dig)
                    backtrack(i+1, current)
                    current.pop()

        backtrack(0, [])
        return result
        