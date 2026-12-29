#!/usr/bin/env python3
"""Compute both Helstrom blocks directly at separation pi."""
import numpy as np
for n in [1,3,5,7]:
    d=2**n
    X=np.eye(d)[np.arange(d)^1]
    w=np.array([i.bit_count() for i in range(d)])
    H=np.array([[(i^j).bit_count() for i in range(d)] for j in range(d)])
    for eta in [.5,.8,1]:
        total=0
        for sign in [1,-1]:
            M=(np.eye(d)+sign*X)/2
            delta=M.T*eta**H*(1-(-1.)**(w[:,None]+w[None,:]))/d
            total += np.abs(np.linalg.eigvalsh(delta)).sum()
        print(n,eta,.5+total/4)
        assert abs(total/4-eta/2)<1e-10
