import numpy as np
A = np.array([[200,150],
            [100,250]])

# 200 represents vehicle go from R1 to R1
# 150 represents vehicle go from R1 to R2
# 100 represents vehicle go from R2 to R1
# 250 represents vehicle go from R2 to R2

T = np.array([[0.8,0.2],
              [0.3,0.7]])

#this stimulates new traffic after signal optimization 
A_new = np.dot(A,T)

#print orginal and new traffic data 
print("orginal Traffic Matrix ")
print(A)
print("Transformation Matrix")
print(T)
print("New traffic matrix after signal optimization")
print(A_new)
print("Total traffic before optimization :",np.sum(A))
print("Total traffic after optimization :",np.sum(A_new))