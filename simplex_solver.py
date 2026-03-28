#!/usr/bin/env python3
"""Simplex method for linear programming."""
import sys
def simplex(c,A,b):
    m,n=len(A),len(c)
    # Add slack variables
    tableau=[]
    for i in range(m):
        row=list(A[i])+[0]*m+[b[i]]
        row[n+i]=1
        tableau.append(row)
    obj=[-x for x in c]+[0]*(m+1)
    tableau.append(obj)
    basis=list(range(n,n+m))
    for _ in range(1000):
        # Find pivot column (most negative in obj row)
        obj_row=tableau[-1]
        pivot_col=min(range(n+m),key=lambda j:obj_row[j])
        if obj_row[pivot_col]>=-1e-10: break
        # Find pivot row (minimum ratio)
        ratios=[]
        for i in range(m):
            if tableau[i][pivot_col]>1e-10:
                ratios.append((tableau[i][-1]/tableau[i][pivot_col],i))
        if not ratios: return None  # unbounded
        _,pivot_row=min(ratios)
        # Pivot
        pivot_val=tableau[pivot_row][pivot_col]
        tableau[pivot_row]=[x/pivot_val for x in tableau[pivot_row]]
        for i in range(m+1):
            if i!=pivot_row:
                factor=tableau[i][pivot_col]
                tableau[i]=[tableau[i][j]-factor*tableau[pivot_row][j] for j in range(n+m+1)]
        basis[pivot_row]=pivot_col
    solution=[0]*n
    for i,b_var in enumerate(basis):
        if b_var<n: solution[b_var]=tableau[i][-1]
    return solution,-tableau[-1][-1]
def main():
    # Maximize 3x + 5y subject to x+y<=4, x+3y<=6, x,y>=0
    c=[3,5]; A=[[1,1],[1,3]]; b=[4,6]
    sol,obj=simplex(c,A,b)
    print(f"Maximize 3x + 5y")
    print(f"Subject to: x+y≤4, x+3y≤6")
    print(f"Solution: x={sol[0]:.2f}, y={sol[1]:.2f}")
    print(f"Optimal value: {obj:.2f}")
if __name__=="__main__": main()
