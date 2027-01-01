"""Film seconds -> choreography time. The marks in scene.py and post.py are in choreography time; only this table sets the pace."""
import numpy as np
PACE=[(0,0),(1.0,.95),(4.9,4.4),(5.9,5.7),(8.3,8.7),(13.6,15.2),(15.3,17.6),(17.1,19.4),(18.9,21.6),(20.3,23.4),(24.5,28.5),(26.1,29.95),(27.1,31),(29.1,32.8),(34.1,37.8),(36.1,39.6),(41.1,43.4),(47.1,47.8),(51.6,52.3)]
#     plan, walls, garden, main level furniture, upper frame + furniture + roof, colour, roof deck, night, snow, run to the door, hall, dining and living, kitchen (slow), rise to the plan, black
X,Y=(np.array(v,float) for v in zip(*PACE));H=np.diff(X);D=np.diff(Y)/H
M=np.r_[D[0],[(H[i]+2*H[i+1]+H[i+1]+2*H[i])/((H[i]+2*H[i+1])/D[i]+(H[i+1]+2*H[i])/D[i+1]) for i in range(len(H)-1)],D[-1]]   # monotone cubic: no jump in speed
def T(s):
    i=int(np.clip(np.searchsorted(X,s,'right')-1,0,len(H)-1));u=(s-X[i])/H[i];h=H[i]
    return float(Y[i]*(2*u**3-3*u*u+1)+M[i]*h*(u**3-2*u*u+u)+Y[i+1]*(3*u*u-2*u**3)+M[i+1]*h*(u**3-u*u))
FPS=24;LAST=1228;FIRST_MOVE=24;END_MOVE=1132      # frames: last of the film, first after the opening hold, last before the closing hold
