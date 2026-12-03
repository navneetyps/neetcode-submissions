class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        answer = list()
        done = set()
        
        def recurse(curr):
            if len(curr) == n:
                answer.append(curr.copy())
                return
            for num in nums:
                if num not in done:
                    curr.append(num)
                    done.add(num)
                    recurse(curr)
                    curr.pop()
                    done.remove(num)
        curr = list()
        recurse(curr)
        return answer