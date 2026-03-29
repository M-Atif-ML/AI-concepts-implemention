from collections import defaultdict
import heapq
A = [
 ([0,1],7), ([0,2],11),([0,3],14),([1,4],25),([2,5],15),([3,5],8),([3,4],10),([4,6],20),([5,6],10)
]
n = 9
D = defaultdict(list)
W = {}
for e,w in A:
	D[e[0]].append(e[1])
	D[e[1]].append(e[0])

for e,w in A:
	W[tuple(e)] = w;
	
print(W)
print(D)

def uniform_cost_seatch(current,dest):
	best_cost = {}
	q=[]
	heapq.heappush(q,(0,current))
	path = ""
	parent = {}


	while q:
		cost_node = heapq.heappop(q)
		cost_so_far = cost_node[0]
		current = cost_node[1]
		if (current==dest): break
		if current in best_cost and best_cost[current] < cost_so_far:
			continue
		
		best_cost[cost_node[1]]=cost_so_far
		print(best_cost)
		print(current,cost_so_far)
		#print(visited)
		for nei in D[current]:
			w = W.get((current,nei),W.get((nei,current)))
			if nei in best_cost and w+cost_so_far > best_cost[nei]: continue
			heapq.heappush(q,(w+cost_so_far,nei))
			parent[nei] = current
			
	path = []
	node = dest
	
	while node is not None:
		path.append(node)
		node = parent.get(node)
	path.reverse()
	print(f"Path: {path}")




uniform_cost_seatch(0,6)
