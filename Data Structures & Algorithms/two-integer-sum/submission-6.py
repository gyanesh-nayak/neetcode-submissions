class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # nums[j] = target - nums[i]

        for i in range(len(nums)): #ex: [0,1,2,3], 4 integers total
            for j in range(i+1, len(nums)): #j in range 1 to 3 <-4th integer

                if nums[i] + nums[j] == target:
                    return [i,j]

                