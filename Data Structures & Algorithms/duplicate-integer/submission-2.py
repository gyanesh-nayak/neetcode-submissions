class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() #set stores numbers we've already encountered 
        
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False