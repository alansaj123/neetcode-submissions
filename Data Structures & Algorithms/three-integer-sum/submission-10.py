class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []

        for a, num in enumerate(nums):
            if a>0 and nums[a] == nums[a-1]:
                continue
            
            left = a+1
            right = len(nums)-1

            while left < right:
                total = nums[a] + nums[left] + nums[right]
                if total > 0:
                    right -=1
                elif total < 0:
                    left +=1
                else:
                    result.append([nums[a], nums[left], nums[right]])
                    left +=1
                    right -=1
                    while left < right and nums[left] == nums[left -1]:
                        left +=1

        return result
                







