class Solution:
    def isValid(self, s: str) -> bool:
    
    # need to ensure every open bracket has a close bracket
    # need to ensure that the close 
    # bracket doesn't come before the open
    # need to ensure brackets are closed in the "correct" order
    
    # loop through, add the values to a stack
    # the brackets need to be the same order reversed

        stack = []
        mapping = {")": "(", "}": "{", "]": "["}

        # string is a odd number of characters
        if len(s)%2 != 0:
            return False

        for char in s:
            
            # closing bracket
            if char in mapping:
                if stack and stack[-1] == mapping[char]:
                    stack.pop()

                else:
                    return False

            else:
                stack.append(char)

        return len(stack) == 0

                




           

       

        

        