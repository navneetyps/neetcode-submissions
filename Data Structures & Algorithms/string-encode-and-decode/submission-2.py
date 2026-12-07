class Solution:

    def encode(self, strs: List[str]) -> str:
        seperator = "~"
        st = ""
        for s in strs:
            st += s
            st += seperator
        return st

    def decode(self, s: str) -> List[str]:
        seperator = "~"
        length = len(s)
        str_arr = []
        l = 0
        for i in range(length):
            if s[i] == seperator:
                str_arr.append(s[l:i])
                l = i+1
        return str_arr
            