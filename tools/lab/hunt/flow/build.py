import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
from dl import K
S=[str(s) for s in np.load('/home/user/hunt/data/perp.npz')['syms']]
P={s:np.load(f'part/{s}.npz') for s in S}; X=[P[s]['A'] for s in S]; T=max(map(len,X)); k=len(K)
O=np.full((T,len(S),k+3),np.nan,np.float32)
for j,a in enumerate(X): O[:len(a),j]=a
h.save_extra('flow_perp',S,18262,O[:,:,:4])      # dollar volume, trades, taker-buy dollars, hours seen
h.save_extra('flow_shape',S,18262,O[:,:,4:k])    # K[4:]
h.save_extra('flow_spot',S,18262,O[:,:,k:])      # spot dollar volume, trades, taker-buy dollars
