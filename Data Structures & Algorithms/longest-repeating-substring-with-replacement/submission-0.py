class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        freq = [0] * 26

        l = 0
        r = 0
        ans = 0

        while r < n:
            freq[ord(s[r]) - ord('A')] += 1
            max_freq = max(freq)
            if r - l + 1 - max_freq <= k:
                ans = max(ans, r - l + 1)
                r += 1
            else:
                while True:
                    freq[ord(s[l]) - ord('A')] -= 1
                    l += 1
                    max_freq = max(freq)
                    if r - l + 1 - max_freq <= k:
                        ans = max(ans, r - l + 1)
                        r += 1
                        break
        
        return ans


        