# Bridge and Torch

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **times[]** of positive distinct integers, where times[i] represents the time taken by the i-th person to cross a bridge. There are **n** people standing on one side of the bridge. They have only one torch, and the bridge cannot be crossed without it.

- The bridge can hold at most two people at a time.
- When two people cross together, they must move at the slower person's pace.
- Their crossing time is the maximum of their individual crossing times.
- The torch must be brought back whenever necessary so that the remaining people can cross the bridge.  

Find the minimum total time required for all people to cross the bridge.

 **Note:** A larger crossing time indicates a slower person.

 **Examples:** 

```
Input: times[] = [1, 2, 5, 8]
Output: 15
Explanation:
First, the persons taking 1 and 2 minutes cross the bridge, taking 2 minutes.
Then, the person taking 1 minute returns with the torch, taking 1 minute.
Next, the persons taking 5 and 8 minutes cross the bridge, taking 8 minutes.
Then, the person taking 2 minutes returns with the torch, taking 2 minutes.
Finally, the persons taking 1 and 2 minutes cross again, taking 2 minutes.
Thus, the minimum total time is 2 + 1 + 8 + 2 + 2 = 15 minutes.
``` ```
Input: times[] = [10, 20, 30]
Output: 60
Explanation: The minimum total time is 20 + 10 + 30 = 60 minutes.
```

## Solution

**Language:** C++  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T05:51:21.185Z  

```cpp
class Solution {
  public:
    int minTime(vector<int>& times) {
        // code here
        
        int n = times.size();
        sort(times.begin(), times.end());
        
        if (n == 1) return times[0];
        if (n == 2) return times[1];
        
        long long ans = 0;
        int i = n - 1;
        
        while (i >= 3) {
            long long opt1 = times[i] + times[i - 1] + 2LL * times[0];
            long long opt2 = times[i] + times[0] + 2LL * times[1];
            ans += min(opt1, opt2);
            i -= 2;
        }
        
        if (i == 2) {
            ans += times[0] + times[1] + times[2];
        } else if (i == 1) {
            ans += times[1];
        } else {
            ans += times[0];
        }
        
        return (int)ans;
        
    }
};
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/bridge-and-torch-problem/1)