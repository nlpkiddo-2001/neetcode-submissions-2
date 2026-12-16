class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap1 = {}
        hashMap2 = {}
        for ch in s:
            hashMap1[ch] = hashMap1.get(ch, 0) + 1
        
        for ch in t:
            hashMap2[ch] = hashMap2.get(ch, 0) + 1
        
        if hashMap1 == hashMap2:
            return True
        
        return False
