# Rutgers University, Spring 2026
# CS550, Homework 3 - Question 2
# Written by: Arthur Levitsky

import numpy as np
from scipy import linalg

def create_adj_matrix(n, E):
    adj_matrix = np.zeros((n, n))
    for edge in E:
        u, v = edge
        adj_matrix[u][v] = 1
        adj_matrix[v][u] = 1 
    return adj_matrix

N = 8
E = [(0,1),(0,2),(0,3),(0,6),(1,2),(1,3),(2,3),(4,5),(4,6),(5,6),(6,7)]

# Question 2a, adjacency matrix A, degree matrix D, and Laplacian matrix L.
A = create_adj_matrix(N, E)
print(f"\nQuestion 2a) The adjacency matrix A from original graph is: \n{A}")
k = np.sum(A, axis=1)
D = np.diag(k)
print(f"\nQuestion 2a) The degree matrix D from original graph is: \n{D}")
L = D - A
print(f"\nQuestion 2a) The Laplacian matrix L from original graph is: \n{L}")
e_vals, e_vecs = linalg.eigh(L)
print(f"\nQuestion 2b) The eigenvalues in ascending order of L are: \n{e_vals}")
print(f"\nQuestion 2b) The eigenvectors of L are: \n{e_vecs}")