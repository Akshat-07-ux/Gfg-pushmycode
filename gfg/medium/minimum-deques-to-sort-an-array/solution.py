class Solution:
    def minDeques(self, arr: list[int]) -> int:
        # code here
        order = {val: i for i, val in enumerate(sorted(arr))}
        
        headto = {}
        tailto = {}
        
        for val in arr:
            r = order[val]
            
            if r - 1 in tailto:
                head = tailto.pop(r - 1)
                tailto[r] = head
                headto[head] = r
                
            elif r + 1 in headto:
                tail = headto.pop(r + 1)
                headto[r] = tail
                tailto[tail] = r
                
            else:
                headto[r] = r
                tailto[r] = r
                
        return len(headto)
                