class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Your implementation
        counts = {}

        for i in s:
            if i in counts:
                counts[i] += 1
            else:
                counts[i] = 1
        
        for j in t:
            if j in counts:
                counts[j] -= 1
            else:
                return False
        
        for count in counts.values():
            if count != 0:
                return False
        
        return True