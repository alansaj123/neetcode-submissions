class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        longest = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left +=1
            else:
                seen.add(s[right])
                current = right - left +1
                longest = max(longest, current)

        return longest
            