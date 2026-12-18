class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        
        for x in range(len(nums)):
            complement = target - nums[x]
            if complement in seen:
                return [x,seen[complement]]
            else:
                seen[nums[x]] = x


            

    