class Solution:
    def reverse(self, x: int) -> int:
        MIN = -2**31
        MAX = 2**31-1
        ans = 0
        flag = False
        if x < 0:
            flag = True
            x *= -1

        while x:
            last = x%10
            x //= 10
            if not flag:
                ans = ans * 10 + last
            else:
                ans = ans * 10 - last
            if ans < MIN or ans > MAX:
                return 0

        return ans
        