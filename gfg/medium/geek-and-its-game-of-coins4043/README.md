# Geek and Game of Coins

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given three numbers **n**, **x**, and **y**, Geek and his friend are playing a coin game.

- In the beginning, there are **n** coins. In each move, a player can pick **x**, **y**, or **1** coin.
- Geek always starts the game.
- The player who picks the last coin wins the game.

The task is to find whether Geek will win the game or not if both players play optimally. Returns true if Geek can win; otherwise false.

 **Examples:** 

```
Input: n = 5, x = 3, y = 4
Output: true
Explanation: There are 5 coins, every player can pick 1 or 3 or 4 coins on his/her turn. Geek can win by picking 3 coins in first chance. Now 2 coins will be left so his friend will pick one coin and now Geek can win by picking the last coin.
``` ```
Input: n = 2, x = 3, y = 4
Output: false
Explanation: Geek picks 1 coin and then his friend picks 1 coin.
```

## Solution

**Language:** Python  
**Runtime:** 0.08 s  
**Memory:** N/A  
**Submitted:** 2026-12-16T06:02:55.488Z  

```py
class Solution:
    def findWinner(self, n: int, x: int, y: int) -> bool:
        # code here
        
        dp = [False] * (n + 1)
        
        for i in range(1, n + 1):
            if not dp[i - 1]:
                dp[i] = True
            elif i >= x and not dp[i - x]:
                dp[i] = True
            elif i >= y and not dp[i - y]:
                dp[i] = True
                
        return dp[n]
        

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/geek-and-its-game-of-coins4043/1)