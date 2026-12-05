## IMPORTS ##################################################################
#############################################################################
import numpy as np
from tqdm import tqdm
from collections import Counter
import matplotlib.pyplot as plt

## WALK ENUMERATION #########################################################
#############################################################################
def enum_fib_walk():
    N = 10
    counts = Counter()
        
    for k in tqdm(range(2**N), desc = "Enumeratin"):
        bits = format(k, f"0{N}b")
        A = 0
        B = 0
        Fprev = 0
        Fcur = 1
                
        for n, bit in enumerate(bits):
            if bit == "1": 
                eps = 1
            else: 
                eps = -1
            A += eps*(-1)**n*Fprev
            B += eps*(-1)**n*Fcur

            # Fibonacci update
            Fnew = Fprev + Fcur
            Fprev = Fcur
            Fcur = Fnew
            
        counts[(A, B)] += 1
    return counts

## WALK SIMULATION ##########################################################
#############################################################################
def sim_walk():
    g = (np.sqrt(5)-1)/2
    N = 1
    end = 0
    while N <= 29: 
        eps = np.random.choice([-1,1])
        step = eps*g**N
        end = end + step
        N = N+1
    return end
    
## REALIZATIONS AND PLOT ####################################################
#############################################################################
def realize():
    enum_counts = enum_fib_walk()
    
    
    sim_ends = []
    for i in tqdm(range(100000), desc = "Simulatin"):
        sim_ends.append(sim_walk())
            
    x2s = np.linspace(-3,3,41)
    x3s = np.linspace(-3,3,401)
    x4s = np.linspace(-3,3,4001)
    
    # Enumerated endpoints
    g = (np.sqrt(5)-1)/2
    xs = []
    counts = []
    
    for (A,B), count in enum_counts.items():
        xs.append(A-g*B)
        counts.append(count)
    np.savez("walk_results.npz", xs=xs, counts=counts)
    hist1, edges1 = np.histogram(xs, bins = x2s, weights = counts, density = True)
    hist1 = hist1 / hist1.sum()
    centers1 = 0.5*(edges1[:-1] + edges1[1:])
    hist2, edges2 = np.histogram(xs, bins = x3s, weights = counts, density = True)
    hist2 = hist2 / hist2.sum()
    centers2 = 0.5*(edges2[:-1] + edges2[1:])
    hist3, edges3 = np.histogram(xs, bins = x4s, weights = counts, density = True)
    hist3 = hist3 / hist3.sum()
    centers3 = 0.5*(edges3[:-1] + edges3[1:])
    

    fig, ax = plt.subplots(1, 3, figsize = (18,4))
    for a in ax:
        a.set_xlim(-3, 3)
    ax[0].plot(centers1, hist1, color="black", linewidth = 0.5)
    ax[0].set_xlabel(r"x")
    ax[0].set_ylabel(r"P_g(x)")
    ax[0].set_title("(a)")
    ax[1].plot(centers2, hist2, color="black", linewidth = 0.5)
    ax[1].set_xlabel(r"x")
    ax[1].set_ylabel(r"P_g(x)")
    ax[1].set_title("(b)")
    ax[2].plot(centers3, hist3, '.', markersize = 0.3, color="black")
    ax[2].set_xlabel(r"x")
    ax[2].set_ylabel(r"P_g(x)")
    ax[2].set_title("(c)")
    plt.tight_layout()
    plt.savefig("Enumerated Walk Pg(x).png")
    plt.close() 
    
    # Lol this is terrible
    counts1, edges1 = np.histogram(sim_ends, bins = x2s, density = True)
    centers1 = 0.5*(edges1[:-1] + edges1[1:])
    counts2, edges2 = np.histogram(sim_ends, bins = x3s, density = True)
    centers2 = 0.5*(edges2[:-1] + edges2[1:])
    counts3, edges3 = np.histogram(sim_ends, bins = x4s, density = True)
    centers3 = 0.5*(edges3[:-1] + edges3[1:])

    fig, ax = plt.subplots(1, 3, figsize = (18,4))
    for a in ax:
        a.set_xlim(-3, 3)
    ax[0].plot(centers1, counts1, color="black", linewidth = 0.5)
    ax[0].set_xlabel(r"x")
    ax[0].set_ylabel(r"P_g(x)")
    ax[0].set_title("(a)")
    ax[1].plot(centers2, counts2, color="black", linewidth = 0.5)
    ax[1].set_xlabel(r"x")
    ax[1].set_ylabel(r"P_g(x)")
    ax[1].set_title("(b)")
    ax[2].plot(centers3, counts3, '.', markersize = 0.3, color="black")
    ax[2].set_xlabel(r"x")
    ax[2].set_ylabel(r"P_g(x)")
    ax[2].set_title("(c)")
    plt.tight_layout()
    plt.savefig("Simulated Walk Pg(x).png")
    plt.close()     
    

## MAIN #####################################################################
#############################################################################
if __name__ == "__main__":
    realize()

