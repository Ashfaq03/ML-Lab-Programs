def min_max(depth,idx,maximizing,values,alpha,beta):
    if depth==3:
        return values[idx]
    
    if maximizing:
        best = float('-inf')
        for i in range(2):
            val = min_max(depth+1, idx*2+i, False, values, alpha, beta)
            best = max(best,val)
        return best
    else:
        best = float('inf')
        for i in range(2):
            val = min_max(depth+1, idx*2+i, True, values, alpha, beta)
            best = min(best,val)
        return best
    
    
    
    
values = [3, 5, 2, 9, 12, 5, 23, 23]
# Start the Min-Max algorithm
result = min_max(0, 0, True, values, float('-inf'), float('inf'))
print("The optimal value is:", result)