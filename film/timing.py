"""Film seconds -> choreography time. The marks in scene.py and post.py are in choreography time; only this table sets the pace."""
import numpy as np
PACE=[(0,0),(1.0,.95),(4.9,4.4),(7,9.3),(11.5,15.2),(13.7,18.4),(15.9,21.4),(17.5,23.4),(21.7,28.5),(23.3,29.95),(24.3,31),(26.3,32.8),(31.3,37.8),(33.3,39.6),(38.3,43.4),(44.3,47.8),(51.3,54.8)]
#     plan     walls    garden, framing, colour, night, snow, run to the door, hall, dining and living, kitchen (slow), rise to the plan, black
X,Y=(np.array(v,float) for v in zip(*PACE));H=np.diff(X);D=np.diff(Y)/H
M=np.r_[D[0],[(H[i]+2*H[i+1]+H[i+1]+2*H[i])/((H[i]+2*H[i+1])/D[i]+(H[i+1]+2*H[i])/D[i+1]) for i in range(len(H)-1)],D[-1]]   # monotone cubic: no jump in speed
def T(s):
    i=int(np.clip(np.searchsorted(X,s,'right')-1,0,len(H)-1));u=(s-X[i])/H[i];h=H[i]
    return float(Y[i]*(2*u**3-3*u*u+1)+M[i]*h*(u**3-2*u*u+u)+Y[i+1]*(3*u*u-2*u**3)+M[i+1]*h*(u**3-u*u))
FPS=24;LAST=1227;FIRST_MOVE=24;END_MOVE=1065      # frames: last of the film, first after the opening hold, last before the closing hold
