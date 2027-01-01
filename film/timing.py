"""Film seconds -> choreography time. The marks in scene.py and post.py are in choreography time; only this table sets the pace."""
import numpy as np
PACE=[(0,0),(1.0,.95),(4.9,4.4),(5.9,5.7),(9.6,8.7),(15.3,15.2),(17.0,17.6),(18.8,19.4),(20.6,21.6),(22.0,23.4),(26.2,28.5),(27.8,29.95),(28.8,31),(30.8,32.8),(35.8,37.8),(37.8,39.6),(42.8,43.4),(48.8,47.8),(51.9,52.3)]
#     plan, walls, garden, main level furniture, upper frame + furniture + roof, colour, roof deck, night, snow, run to the door, hall, dining and living, kitchen (slow), rise to the plan, black
X,Y=(np.array(v,float) for v in zip(*PACE));H=np.diff(X);D=np.diff(Y)/H
M=np.r_[D[0],[(H[i]+2*H[i+1]+H[i+1]+2*H[i])/((H[i]+2*H[i+1])/D[i]+(H[i+1]+2*H[i])/D[i+1]) for i in range(len(H)-1)],D[-1]]   # monotone cubic: no jump in speed
def T(s):
    i=int(np.clip(np.searchsorted(X,s,'right')-1,0,len(H)-1));u=(s-X[i])/H[i];h=H[i]
    return float(Y[i]*(2*u**3-3*u*u+1)+M[i]*h*(u**3-2*u*u+u)+Y[i+1]*(3*u*u-2*u**3)+M[i+1]*h*(u**3-u*u))
FPS=24;LAST=1236;FIRST_MOVE=24;END_MOVE=1172      # frames: last of the film, first after the opening hold, last before the closing hold
