class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l = len(nums)
        arr = [0] * (2*l)

        for i in range(len(nums)):
            arr[i] = nums[i]
            arr[i+l] = nums[i]        
        return arr