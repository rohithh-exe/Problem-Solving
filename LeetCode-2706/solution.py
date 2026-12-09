class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        f = prices[0]
        s = prices[1]
        for i in range(1,len(prices)):
            if prices[i] < f:
                s = f
                f = prices[i]
            elif prices[i] < s:
                s = prices[i]
        if f + s <= money:
            money -= f + s
        return money   