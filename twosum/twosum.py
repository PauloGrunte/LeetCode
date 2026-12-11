class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for initial in range(0,len(nums)):
            for final in range(1,len(nums)):
                if final+1 > len(nums):
                    raise(ValueError("Valor não encontrado"))
                elif nums[initial] + nums[final] == target:
                    return [initial,final]
                else: 
                    continue 
solution = Solution()
print(solution.twoSum([0,1,2,3,4,5,6,7],8))
