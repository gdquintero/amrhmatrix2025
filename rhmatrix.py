import numpy as np

# This function return 1 if k divides n and 0 otherwise
def floor_hk(a,b):
    return int(a % b == 0)
 
def c(k,n):
    s = 0

    for j in range(1,n+1):
        s += (1. / j) * (1. - k * floor_hk(j,k))

    return s

N = 1000
A = np.zeros((N,N))

for k in range(2,N+2):
    for n in range(N):
        A[k-2,n] = c(k,n)

for k in range(2,N+2):
    A[k-2,:] -= np.log(k)

print(np.linalg.solve(A,np.zeros(N)))


