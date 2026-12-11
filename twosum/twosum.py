class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        print(len(nums))
        for initial in range(0,len(nums)):
            for final in range(initial+1,len(nums)):
                if nums[initial] + nums[final] == target:
                    return [initial,final]
                else: 
                    continue 
solution = Solution()
print(solution.twoSum([3,2,4],6))
