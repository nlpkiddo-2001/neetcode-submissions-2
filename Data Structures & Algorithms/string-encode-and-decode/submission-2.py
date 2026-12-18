class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += word + "#!@#!@"
        
        return res

    def decode(self, s: str) -> List[str]:
        strs = s.split("#!@#!@")
        strs = strs[:-1]
        return strs
