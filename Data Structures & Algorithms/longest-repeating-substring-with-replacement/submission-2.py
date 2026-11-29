class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        longest = 0

        for right in range(len(s)):
            if s[right] in counts:
                counts[s[right]] +=1
            else:
                counts[s[right]] = 1

            while (right - left +1) - max(counts.values()) > k:
                counts[s[left]] -=1
                left +=1
            
            longest = max(longest, right-left+1)
        
        return longest
