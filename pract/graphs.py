from collections import defaultdict

n = 9
A = [
 [0,1],[0,2],[0,3],[1,4],[2,5],[3,4],[5,6],
]
M = []

for i in range(n):
	M.append([0]*n)
	
for u,v in A:
	M[u][v] = 1
	M[v][u] = 1
for i in M:
	print(i)


# graph taken from gregg hogg video

D = defaultdict(list)
for u,v in A:
	D[u].append(v)
	D[v].append(u)

print(D )


def dfs_recursive(node):
	print(node)
	for nei_node in D[node]:
		if nei_node not in seen:
			seen.add(nei_node)
			dfs_recursive(nei_node)

def dfs_iterative(node):
	stack = [node]
	
	while stack:
		node= stack.pop()
		print(node)
		
		for nei_node in D[node]:
			if nei_node not in seen:
				seen.add(nei_node) 
				stack.append(nei_node)
				
def dfs_goal(current,goal,path):
	
	if current == goal:
		print(path+str(goal))
		return None
	path += str(current)

	for nei_node in D[current]:
		if nei_node not in seen:
			seen.add(nei_node)
			dfs_goal(nei_node,goal,path)
	
	
source  = 0
seen = set()
path = ""

seen.add(source)
# dfs_iterative(source)
# dfs_recursive(source)
dfs_goal(source,6,path)
string = "abc"




