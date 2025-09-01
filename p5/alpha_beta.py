def alpha_beta(d,idx,ismax,v,alpha,beta):
    if d==3:
        return v[idx]
    
    if ismax:
        best = float('-inf')
        for i in range(2):
            val = alpha_beta(d+1,idx*2+i,False,v,alpha,beta)
            best = max(best,val)
            alpha = max(alpha,best)
            if alpha >= beta:
                break
        return best
    
    else:
        best = float('inf')
        for i in range(2):
            val = alpha_beta(d+1,idx*2+i,True,v,alpha,beta)
            best = min(best,val)
            beta = min(beta,best)
            if alpha >= beta:
                break
        return best
    
values = [3, 5, 2, 9, 12, 5, 23, 23]
# Start the Min-Max algorithm
result = alpha_beta(0, 0, True, values, float('-inf'), float('inf'))
print("The optimal value is:", result)