import numpy as np
from astropy.table import Table

tab = Table.read("table_cleaned.txt", format="ascii.fixed_width")
# col = ["phot_bp_mean_mag", "phot_rp_mean_mag"]
# for i in range(len(tab)):
#     for c in col:
#         if np.ma.is_masked(tab[c][i]):
#             print(i, c)
# print(len(tab))
# tab.pprint()
# 
print(np.max(tab["teff"]), np.min(tab["teff"]))
print(np.max(tab["parallax_error"]), np.min(tab["parallax_error"]), np.median(tab["parallax_error"]))