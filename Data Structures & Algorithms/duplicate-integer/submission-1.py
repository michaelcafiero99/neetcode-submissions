class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sorted_list = sorted(nums)


        slider = 0
        for i in range(1, len(nums)):
            if sorted_list[slider] == sorted_list[i]:
                return True
            
            slider += 1
        return False 

        