# Rutgers University, Spring 2026
# CS550, Homework 3 - Question 1
# Written by: Arthur Levitsky

import numpy as np

def create_adj_matrix(n, E):
    adj_matrix = np.zeros((n, n))
    for edge in E:
        u, v = edge
        adj_matrix[u][v] = 1
        adj_matrix[v][u] = 1 
    return adj_matrix

def calc_modularity(n, m, A, s):
    c = 1 / (4 * m)
    k = np.sum(A, axis=1)
    sum = 0
    for i in range(n):
        for j in range(n):
            sum += (A[i][j] - (k[i] * k[j] / (2 * m))) * s[i] * s[j]
    return c * sum 

# Question 1a, removing edge (A,G)
N = 8
E = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(4,5),(4,6),(5,6),(6,7)]
s = [1, 1, 1, 1, -1, -1, -1, -1]

A = create_adj_matrix(N, E)
Q = calc_modularity(N, len(E), A, s)
print(f"Question 1a) Removing edge (A,G) from original graph, Q is: {Q}")

# Question 1b, including the original (A,G) edge and adding (E,H) 
E = [(0,1),(0,2),(0,3),(0,6),(1,2),(1,3),(2,3),(4,5),(4,6),(4,7),(5,6),(6,7)]
A = create_adj_matrix(N, E)
Q = calc_modularity(N, len(E), A, s)
print(f"Question 1b) Adding edge (E,H) from original graph, Q is: {Q:.4f}")

# Question 1c, including the original (A,G) edge and adding (F,A) 
E = [(0,1),(0,2),(0,3),(0,6),(1,2),(1,3),(2,3),(4,5),(4,6),(5,6),(5,0),(6,7)]
A = create_adj_matrix(N, E)
Q = calc_modularity(N, len(E), A, s)
print(f"Question 1c) Adding edge (E,H) from original graph, Q is: {Q:.4f}")