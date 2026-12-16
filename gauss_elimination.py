def gauss_elimination(matrix,answer):
    rows = len(matrix)
    cols = len(matrix[0])
    for j in range(cols):
        for i in range(j+1,rows):
            if matrix[i][j] == 0:
                continue
            factor = matrix[i][j]/matrix[j][j]
            for k in range(j,cols):
                matrix[i][k] = matrix[i][k] - (factor*matrix[j][k])
            answer[i] = answer[i] - (factor*answer[j])
            
    return (matrix,answer)
    
            
print(gauss_elimination([[1,1,1,1],[2,1,1,1],[1,2,1,1],[1,1,2,1],[1,1,1,2]],[10,12,13,14,15]))        
