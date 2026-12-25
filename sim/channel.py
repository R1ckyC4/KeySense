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
seed = 0 #shared across all rngs
n_scat = 100 # number of scatters
alice = np.array([1.0,2.5])
bob = np.array([4.5, 2.0])

def make_room(seed,n_scat):
    """generate the room using a seed."""
    rng = np.random.default_rng(seed)
    scat = rng.uniform([0,0], [room_w, room_h], size = (n_scat,2))
    gamma = rng.uniform(0.1, 0.9, n_scat) * np.exp(1j * rng.uniform(0, 2 * np.pi, n_scat))
    return scat,gamma

scat, gamma = make_room(seed,n_scat)

def channel(tx,rx, scat, gamma):
    '''H(f): the channel response as a function of freq
        tx and rx are x,y locations given as a np.array
    '''
    d = np.linalg.norm(rx-tx) # direct LOS path
    # bounces
    d1 = np.linalg.norm(scat - tx, axis = 1) #tx -> scatters :  30 numbers
    d2 = np.linalg.norm(rx - scat, axis = 1) # scatter bounces off towards rx: also 30 numbers
    # we model the channel as a list of paths as (amplitude, length)
    amps = np.concatenate([[1/d], gamma / (d1 * d2)])
    lengths = np.concatenate([[d], d1+d2])
    taus = lengths / c

    # sum the multipath components up across all 52 sub carriers
    H = np.zeros(len(f), dtype=complex)
    for a, tau in zip(amps, taus): 
        H += a * np.exp(-1j * 2 * np.pi * f * tau)
    return H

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

print("showing1")

#scattering inspection
H = channel(alice,bob)
fig2 , (ax1, ax2) = plt.subplots(2,1,sharex=True)
ax1.plot(idx, 20 * np.log10(np.abs(H)), "o-")
ax1.set_ylabel("|H| (dB)?") #not sure I think I am working in dB, as i shoiuld
ax2.set_ylabel("phase (rad)")
ax2.set_xlabel("subcarrier idx")
ax2.plot(idx, np.unwrap(np.angle(H)), "o-")
fig2.savefig("figures/csi.png", dpi=150, bbox_inches="tight")
print("showing2")


# seeing how Bob's channel changes as his position changes
steps = [0, 0.25, 0.5, 1.0]
direction = np.array([1.0,0.0])
fig3, ax3 = plt.subplots()
for s in steps:
    bob_moved = bob + s * lam * direction #lam is the wavelength of wifi, so about 12.5 centimeters
    
    H_change = channel(alice,bob_moved, scat, gamma) 
ax3.plot(idx, 20* np.log10(np.abs(H_change)), "o-",  label=f"{s} lambda ({s*lam*100:.1f} cm)")
ax3.set_xlabel("subcarrier idx")
ax3.set_ylabel("|H| (dB)")
ax3.set_title("Bob's CSI after small moves")
ax3.legend()
fig3.savefig("figures/bob_moves.png", dpi=150, bbox_inches="tight")
             





plt.show()