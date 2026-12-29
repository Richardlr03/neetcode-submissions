class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        for i in range(2**n):
            cur = []
            b = bin(i)[2:]
            le = len(b)
            b = (n-le)*"0" + b

            for idx, d in enumerate(b):
                if d == "1":
                    cur.append(nums[idx])
        
            ans.append(cur)

        return ans