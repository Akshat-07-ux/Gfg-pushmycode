import math
class Solution:
	def averageOfAllSubsets(self, arr):
		# code here
		n = len(arr)
		weight = 0.0
		
		for k in range(1, n + 1):
		    weight += math.comb(n - 1, k - 1) / k
		   
		return sum(arr) * weight