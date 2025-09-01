import random

def obj_func(x):
    return -x**2 + 5

def hill_climb(start_x, step_size, max_iteration):
    cur_x = start_x
    cur_score = obj_func(start_x)
    
    for i in range(max_iteration):
        new_x = cur_x + random.uniform(-step_size, step_size)
        new_score = obj_func(new_x)
        
        print(f"iteration {i+1}: x= {cur_x:.4f} f(x)= {cur_score:.4f}")
        if new_score > cur_score:
            cur_x = new_x
            cur_score = new_score
        else:
            pass
    print("\nFinal Solution:")    
    print(f"x={cur_x:.4f} f(x)={cur_score:.4f}")
    return cur_x,cur_score

bestx, bestscore = hill_climb(start_x=0.1,step_size=0.05,max_iteration=5)