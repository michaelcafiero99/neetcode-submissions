# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:

        # iterate through the array starting at index 1
        ret = []

        for i in range(len(pairs)):
            # perform the swapping
            # while j is in bounds, pairs[j] greater pairs[i]
            j = i -1 
            while(j>=0 and (pairs[j+1].key < pairs[j].key)):
                # swap the values 
                temp = pairs[j]
                pairs[j] = pairs[j+1]
                pairs[j+1] = temp 
                j = j-1
            
            # copy 
            ret.append(pairs[:])

            
        return ret

