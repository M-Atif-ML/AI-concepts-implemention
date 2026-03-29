Location_A,Location_B= "Dirty","Dirty"
names= ["A","B"]
original_pos = "A"
agent_post = original_pos # starting point
def action(location):
    if location=="Dirty":
        return "Suck"
    elif location=="clean":
        return "Move"
    return None

def move_to_actual_pos():
	agent_post = "A"

for step in range(10):
    print(f"Step : {step+1}")
    if Location_A == "clean" and Location_B=="clean":
    	print("Both are cleaned")
    	break
    print(f"agent postion: {agent_post}")
    print(f"location Status: A:{Location_A},B:{Location_B}")

    if Location_A == "clean" and Location_B=="clean":
    	move_to_actual_pos();
    	break
    if agent_post == "A":
    	if(action(Location_A)=="Suck"):
    		Location_A = "clean"
    	else:
    		agent_post = "B"
    else:
    	if(action(Location_B) =="Suck"):
    		Location_B= "clean"
    	else:
    		agent_post = "A"
    print("----------------------------")
	
        
print("Agent starting and ending point is",original_pos)