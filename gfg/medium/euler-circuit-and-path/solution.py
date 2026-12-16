from collections import deque
class Solution:
	def isEulerCircuit(self, adj):
		# code here
		
		n = len(adj)
		odd_count = 0
		start_node = -1
		
		for i in range(n):
		    deg = len(adj[i])
		    if deg > 0 and start_node == -1:
		        start_node = i
		    if deg % 2 == 1:
		        odd_count += 1
		        
		if start_node == -1:
		    return 2
		    
		    
		visited = [False] * n
		visited[start_node] = True
		q = deque([start_node])
		
		while q:
		    u = q.popleft()
		    for v in adj[u]:
		        if not visited[v]:
		            visited[v] = True
		            q.append(v)
		            
		for i in range(n):
		    if len(adj[i]) > 0 and not visited[i]:
		        return 0
		        
		if odd_count == 0:
		    return 2
		if odd_count == 2:
		    return 1
		return 0