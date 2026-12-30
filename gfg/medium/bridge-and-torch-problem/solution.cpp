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