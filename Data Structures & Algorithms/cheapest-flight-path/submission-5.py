class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        prices = [float("inf")]*n
        prices[src] = 0
        count = 0
        while(count < k+1):
            tmp = prices.copy()
            for s, d, p in flights: 
                if prices[s] == float("inf"):
                    continue
                tmp[d] = min(tmp[d], prices[s]+p)
            prices = tmp
            count +=1
        
        return prices[dst] if prices[dst] != float("inf") else -1


            
            
        
        

        