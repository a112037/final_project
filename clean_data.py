import numpy as np
import astropy.units as u
from astropy.table import Table
from astropy.coordinates import SkyCoord

def filter_table(tab:Table, col:list[str]) -> Table:
    center = SkyCoord("03:46:24.2", "+24:06:50", unit=(u.hourangle, u.deg))
    radius = 1 << u.deg
    dist = [120*u.pc, 145*u.pc]
    ruwe = 1.4
    
    stars = SkyCoord(tab["ra"], tab["dec"], unit=(u.deg, u.deg))
    idx = stars.separation(center) <= radius
    tab = tab[idx]
    star_dist = 1 / tab["parallax"] * u.kpc

    idx = np.where((star_dist >= dist[0]) & (star_dist <= dist[1]))
    tab = tab[idx]

    idx = np.where(tab["ruwe"] <= ruwe)
    tab = tab[idx]
    
    for i in range(len(tab)-1, -1, -1):
        for c in col:
            if np.ma.is_masked(tab[c][i]):
                tab.remove_row(i)
                break

    print(f"{len(tab)} stars left.")
    return tab
    
def main():
    file = "pleiades.csv"
    tab = Table.read(file, format="csv")
    fltr = ["teff", "logg", "mh", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag"]
    tab = filter_table(tab, fltr)
    
    tab.write("table_cleaned.txt", format="ascii.fixed_width", overwrite=True)

if __name__ == "__main__":
    main()
