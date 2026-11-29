import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    
    """
    row=len(A)
    col=len(A[0])
    B=[]
    for i in range(col):
        temp=[]
        for j in range(row):
            temp.append(A[j][i])

        B.append(temp)

    return np.array(B)
            
            
    
    # Write code here
    pass
