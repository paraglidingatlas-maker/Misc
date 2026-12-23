"""Layout of a Paragliding Atlas Riverside edit from the host's red turban (23 Dec 2026). Feed a 64x36 RGB frame.
No red mass = full-screen guest (G); red centred (x > 21 of 64) = full-screen host (H); red in the left quarter = split (S).
More reliable than nearest-reference matching, which read some split shots as full host. Check the guest's room has
no large red object first (a red bag gave ~40 px; the threshold is 100)."""
import numpy as np
def redcls(f):
    f=f.astype(np.float32); r,g,b=f[...,0],f[...,1],f[...,2]
    m=(r>110)&(r>1.8*g)&(r>1.8*b)
    if m.sum()<100: return 'G'
    return 'H' if np.nonzero(m)[1].mean()>21 else 'S'
