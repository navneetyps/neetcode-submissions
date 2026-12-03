class Solution:
    def recurse(self,nums,curr,index):
        if index >= len(nums):
            self.answer.append(curr.copy())
            return
        self.recurse(nums,curr,index+1)
        curr.append(nums[index])
        self.recurse(nums,curr,index+1)
        curr.pop()
        

    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.answer = []
        curr = list()
        self.recurse(nums,curr,0)
        return self.answer
