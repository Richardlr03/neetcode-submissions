class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            s = str(n)
            total = 0
            for d in s:
                total += int(d) ** 2
            if total == 1:
                return True
            elif total in seen:
                return False
            else:
                seen.add(total)
                n = total
        