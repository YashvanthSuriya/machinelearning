import numpy as np
import pandas as pd
import copy

# Load dataset
data = pd.read_csv("candidate_numpy.csv")

concepts = np.array(data.iloc[:, :-1])
target = np.array(data.iloc[:, -1])

num_attr = concepts.shape[1]

# Initialize S and G
S = np.array(['0'] * num_attr)
G = [['?' for _ in range(num_attr)]]

print("Initial Specific Hypothesis (S):", S)
print("Initial General Hypotheses (G):", G)

def is_consistent(h, x):
    for i in range(len(h)):
        if h[i] != '?' and h[i] != x[i]:
            return False
    return True

for i, x in enumerate(concepts):
    print(f"\nTraining Example {i+1}: {x} -> {target[i]}")

    if target[i] == 'Yes':
        # Remove inconsistent hypotheses from G
        G = [g for g in G if is_consistent(g, x)]

        # Generalize S
        for j in range(num_attr):
            if S[j] == '0':
                S[j] = x[j]
            elif S[j] != x[j]:
                S[j] = '?'

    else:  # Negative example
        new_G = []
        for g in G:
            if is_consistent(g, x):
                for j in range(num_attr):
                    if g[j] == '?' and S[j] != '?' and S[j] != '0':
                        h = copy.deepcopy(g)
                        h[j] = S[j]
                        new_G.append(h)
            else:
                new_G.append(g)
        G = new_G

    print("S:", S)
    print("G:", G)

print("\nFinal Specific Hypothesis (S):", S)
print("Final General Hypotheses (G):")
for g in G:
    print(g)
