class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            sorted_letters = "".join(sorted(word))

            if sorted_letters in groups:
                groups[sorted_letters].append(word)

            else:
                groups[sorted_letters] = [word]
            
        return list(groups.values())
