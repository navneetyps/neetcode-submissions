class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        totalgas,totalcost=sum(gas),sum(cost)
        if totalcost > totalgas:
            return -1
        diff,index = 0,0
        for i in range(n):
            diff = diff +  (gas[i]- cost[i])
            if diff <0:
                index = i + 1
                diff = 0
        return index
            