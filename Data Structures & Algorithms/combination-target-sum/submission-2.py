class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        self.answer = set()

        def backtrack(curr,target,index):
            if target == 0:
                copy = curr.copy()
                copy.sort()
                copy = tuple(copy)
                if copy not in self.answer:
                    self.answer.add(copy)
                return
            elif target < 0:
                return
            for i in  range(index,n):
                if nums[i]<=target:
                    curr.append(nums[i])
                    backtrack(curr,target - nums[i],i)
                    curr.pop()

        curr = list()
        backtrack(curr,target,0)
        return [list(x) for x in self.answer]

        