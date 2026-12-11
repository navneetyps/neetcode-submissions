class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n%groupSize !=0:
            return False
        if groupSize == 1:
            return True
        unique = defaultdict(int)
        hand.sort()
        for card in hand:
            unique[card]+=1
        while unique:
            curr  = next(iter(unique), None)
            for _ in range(groupSize):
                if curr not in unique:
                    return False
                unique[curr] -=1
                if unique[curr] == 0:
                    del unique[curr]
                curr = curr + 1            
        return True

