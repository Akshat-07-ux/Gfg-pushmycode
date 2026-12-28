class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        # code here
        def total(is_max):
            st, res = [], 0
            
            for i, x in enumerate(arr + [float('inf') if is_max else float('-inf')]):
                while st and (arr[st[-1]] < x if is_max else arr[st[-1]] > x):
                    m, r = st.pop(), i
                    l = st[-1] if st else -1
                    
                    res += arr[m] * (m - l) * (r - m) * (1 if is_max else -1)
                st.append(i)
                
            return res
        return total(True) + total(False)