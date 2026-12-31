class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        pre = [0]
        for num in arr:
            pre.append(pre[-1] + num)

        odd = 0
        even = 0
        ans = 0
        MOD = 10**9 + 7

        for num in pre:
            if num % 2 == 0:
                ans = (ans + odd) % MOD
                even += 1
            else:
                ans = (ans + even) % MOD
                odd += 1

        return ans
        