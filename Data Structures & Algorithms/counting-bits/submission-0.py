class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for i in range(0,32):
            if n == 0:
                return count
            count += n & 1
            n = n>>1
        return count

    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(n+1):
            ans.append(self.hammingWeight(i))
        return ans