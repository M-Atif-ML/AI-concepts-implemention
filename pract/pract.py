

l = [[1,2],
	 [0,3]]

g = [[0,1],
	 [2,3]]

for i in l:
	for j in i:
		print(j,end=" ")
	print()
def movment_allowed(l,row,col):
	movements = []

	if row+1 < len(l):
		movements.append("down")
	if row-1 > -1:
		movements.append("up")
	if col+1 < len(l[0]):
		movements.append("right")
	if col-1 > -1:
		movements.append("left")
	return movements

def find_zero(l):
	for a,i in enumerate(l):
		for b,j in enumerate(i):
			if j == 0:
				return a,b

def move(l,row, col,mov):
	if mov == "right":
		l[row][col], l[row][col+1] = l[row][col+1], l[row][col]
	if mov == "left":
		l[row][col-1],l[row][col] = l[row][col],l[row][col-1]
	if mov == "down":
		l[row][col],l[row+1][col] = l[row+1][col],l[row][col]
	if mov == "up":
		
		l[row][col],l[row-1][col] = l[row-1][col],l[row][col]



def solution(l, g, visited):
    if l == g:
        print("FOUND SOLUTION")
        for r in l:
            print(r)
        return True

    state = tuple(tuple(row) for row in l)
    if state in visited:
        return False
    visited.add(state)

    row, col = find_zero(l)
    movs = movment_allowed(l, row, col)

    for mov in movs:
        new_board = [r[:] for r in l]   # deep copy
        move(new_board, row, col, mov)

        if solution(new_board, g, visited):
            return True

    return False


solution(l,g,set())



