class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        chars = {}

        for right, char in enumerate(s):
            if char in chars:
                left = max(left, chars[char] + 1)

            chars[char] = right
            longest = max(longest, right - left + 1)

        return longest
            
