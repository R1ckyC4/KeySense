import numpy as np #dont we love this
import matplotlib.pyplot as plt

#Physical Constants
c = 3e8
fc = 2.437e9 # wifi carrier frequency, Hz
df = 312.5e3 # subcarrier spacing, Hz

lam = c /fc 
# 802.11n 20 mhz with 52 subcarriers, I numbered them -26 - -1 and 1 - 26, skipping O
idx = np.concatenate([np.arange(-26,0) , np.arange(1,27)])
f = fc + idx * df
print(f"wavelength: {lam*100:.1f} cm")
#Simulation Constants
room_w, room_h = 6.0, 5.0 # in meters
alice = np.array([1.0,2.5])
bob = np.array([4.5, 2.0])

#scattering stuff
rng = np.random.default_rng(0) # im using a seed to make results reproducable 
n_scat = 30
scat = rng.uniform([0,0], [room_w, room_h], size = (n_scat,2)) # 30 x,y points in the room
gamma = rng.uniform(0.1,0.9, n_scat) * np.exp(1j * rng.uniform(0,2*np.pi,n_scat)) # e^jtheta (theta random from 0 to 2pi)

# inspection time
print("running")
fig,ax = plt.subplots()
ax.scatter(scat[:,0], scat[:,1], c="gray",s=15, label ="scatters")
ax.plot(*alice, "bo", ms=10, label="Alice")
ax.plot(*bob, "rs", ms=10, label="Bob")
ax.plot([alice[0], bob[0]], [alice[1], bob[1]], "k--", lw=1, label="direct path")
ax.set_xlim(0, room_w); ax.set_ylim(0, room_h)
ax.set_aspect("equal")
ax.legend(); ax.set_title("KeySense room")
#fig.savefig("figures/room.png", dpi=150, bbox_inches="tight")
plt.show()
print("showing")