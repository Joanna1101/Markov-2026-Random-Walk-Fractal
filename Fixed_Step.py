## IMPORTS ##################################################################
#############################################################################
import numpy as np
from scipy.special import comb
from scipy.stats import binom
import matplotlib.pyplot as plt

## LIMITING DISTRIBUTION ####################################################
#############################################################################
def limdist():
    ns = np.arange(10, 1000, 20, dtype=int)
    states = np.arange(-200, 200, 1)
    all_probs = []
    
    for N in ns:
        probs = []
        for x in states:
            if abs(x) > N or (N+x)%2 != 0:
                probs.append(0)
            else:
                k = (N+x)//2
                probs.append(binom.pmf(k, N, 0.5))
        all_probs.append(probs)

    fig, ax = plt.subplots()
    cmap = plt.cm.viridis
    colors = cmap(np.linspace(0, 1, len(ns)))
    for i, N in enumerate(ns):
        ax.plot(states, all_probs[i], color=colors[i], linewidth = 0.1, alpha = 0.7)
    
    sm = plt.cm.ScalarMappable(cmap = cmap, norm = plt.Normalize(vmin = min(ns), vmax = max(ns)))
    fig.colorbar(sm, ax = ax, label = "N Steps")
    ax.set_xlabel("States")
    ax.set_ylabel("Probability of Being in State x")
    ax.set_title(r"Distribution of $P(S_N = x)$ for $N\in(10,10000)$")
    plt.savefig(f"Fixed_Dist.png")

## MAIN #####################################################################
#############################################################################
if __name__ == "__main__":
    print("Fixed Step Size Functions")
    limdist()

