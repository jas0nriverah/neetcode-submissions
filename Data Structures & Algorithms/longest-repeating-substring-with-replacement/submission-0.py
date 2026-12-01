class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0   # highest frequency of a single char in current window
        best = 0

        for right in range(len(s)):
            c = s[right]
            count[c] = count.get(c, 0) + 1
            max_freq = max(max_freq, count[c])

            # window size - most frequent char count = replacements needed
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)

        return best
