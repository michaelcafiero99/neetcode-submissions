class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_chars = {}
        for char in s:
            if char not in s_chars:
                s_chars[char] = 1
            else:
                s_chars[char] += 1
        
        print(s_chars)

        for char in t: 
            if char in s_chars:
                if s_chars[char] == 1:
                    del s_chars[char]
                else:
                    s_chars[char] -= 1
            else:
                return False
        print(s_chars)
        return len(s_chars.keys()) == 0