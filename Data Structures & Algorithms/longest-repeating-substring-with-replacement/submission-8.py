class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        if n in [0,1]:
            return n
        longest = 1
        l,r = 0,0
        freq = [0] * 27
        #freq[ord(s[l])-ord('A')]+=1
        while l <= r and r<n:
            freq[ord(s[r])-ord('A')]+=1
            #print(s[l:r+1],r-l+1,max(freq),r-l+1-max(freq))
            if r - l + 1 - max(freq) <= k:
                longest = max(longest,r-l+1)
            else:
                freq[ord(s[l])-ord('A')]-=1
                l+=1
            r+=1
        return longest