from collections import deque
class Solution:
    def rotation(self, n: int) -> list[int]:
        # code here
        deck = deque()
        
        for k in range(n, 0, -1):
            deck.appendleft(k)
            deck.rotate(k)
            
        return list(deck)
        