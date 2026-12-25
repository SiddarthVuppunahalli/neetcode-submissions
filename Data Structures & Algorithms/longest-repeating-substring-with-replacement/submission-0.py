class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == k or len(s) == 1:
            return len(s)
            
        chars = defaultdict(int)
        res = 0
        left = 0

        for right, char in enumerate(s):
            chars[char] += 1
            maxFreq = max(chars.values())
            curLen = right - left + 1
            if curLen - maxFreq > k:
                chars[s[left]] -= 1
                left += 1
            res = max(res, right - left + 1)

        return res