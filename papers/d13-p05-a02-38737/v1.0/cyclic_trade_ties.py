w = (64,328,115,139,247,41,506,154,43,469,223)
L = [0]
for a in w:
    L = L + [s + a for s in L]
ties = [m for m in range(2048) if L[m] == 1090]
