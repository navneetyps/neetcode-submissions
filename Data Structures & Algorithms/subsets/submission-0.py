class Solution:
    def recurse(self,nums,curr,index):
        if index >= len(nums):
            self.answer.append(curr)
            return
        self.recurse(nums,curr,index+1)
        new_curr = curr + [nums[index]]
        self.recurse(nums,new_curr,index+1)
        

    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.answer = []
        curr = list()
        self.recurse(nums,curr,0)
        return self.answer
