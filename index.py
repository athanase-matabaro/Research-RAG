import numpy as np 

u = np.array([2, -1, 3])
v = np.array([4, 2, 1])


somme  = u + v

produit_scalaire = np.dot(u,v)

norme_u = np.linalg.norm(u)

print(f"'somme ': {somme}, 'produit ': {produit_scalaire}, 'norme de u ':{norme_u}")