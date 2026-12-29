class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        dp = {}
        for i in hand:
            dp[i] = 1 + dp.get(i, 0)
        
        hand.sort()
        
        for n in hand:
            if dp[n] == 0:
                continue
            for i in range(n, n + groupSize):
                if i not in dp or dp[i] == 0:
                    return False
                dp[i] -=1
        return True
