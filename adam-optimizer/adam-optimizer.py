import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    
    """
    m=np.array(m,dtype=float)
    v=np.array(v,dtype=float)
    param=np.array(param,dtype=float)
    grad = np.array(grad, dtype=float)
    m2=beta1*m+(1-beta1)*grad
    v2=beta2*v+(1-beta2)*(grad**2)
    m_=m2/(1-beta1**t)
    v_=v2/(1-beta2**t)
    param2=param-lr*(m_/(v_**0.5+eps))
    return param2,m2,v2
    # Write code here
    pass