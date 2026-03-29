
import heapq
class Node:
	def __init__(self,name,hValue):
		self.name = name
		self.hValue = hValue
	def __repr__(self):
		return self.name


A = Node("A",40)
B = Node("B",32)
C = Node("C",25)
D = Node("D",35)
E = Node("E",19)
F = Node("F",17)
H = Node("H",10)
G = Node("G",0)

graph = {A:[D,C,B],B:[A,E],C:[A,E,F],D:[A,F],E:[B,C,H],F:[C,D,G],G:[F,H],H:[E,G]}



def BestFirstSearch(source,dest,graph,neigbours,visited,path):
	if (source==dest):
		return path

	for i in graph[source]:
		heapq.heappush(neigbours,(i.hValue,i))

	for i in neigbours:
		path += i[1].name
	pop

	


print(BestFirstSearch(A,G,graph,list(),list(),str()))

