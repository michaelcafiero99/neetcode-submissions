class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        # empty array
        if len(nums) == 0:
            return 0 
        
        # only 1 number in the array either val or not 
        if len(nums) == 1:
            if nums[0] == val:
                return 0
            return 1
        
        
        
        index = 0
        count = 0 

        for i in range(0, len(nums)):
            if nums[i] != val:
                nums[index] = nums[i]
                index+=1
                count+=1
        return count 
          
        
            
        