import corner
import warnings
import numpy as np
from astropy.table import Table
import matplotlib.pyplot as plt
import scienceplots

warnings.filterwarnings("ignore")

def plot_corner(data, labels:list[str]):

    fig = corner.corner(data, 
        color="tab:blue",
        plot_datapoints=False, 
        fill_contours=True, 
        smooth=1, 
        labels=labels,
        label_kwargs={"fontsize": 15},
        hist_kwargs={
            "histtype": "bar",
            "edgecolor": 'black', 
            "linewidth": .5},
        contour_kwargs={"colors": "none"}, 
    )
    
    return fig

def plot_cmd(tab, blue_band:str, red_band:str):
    name_blue = blue_band.split("_")[1].upper()
    name_red = red_band.split("_")[1].upper()
    
    fig = plt.figure()
    plt.style.use(["science", "nature"])
    
    dat_x = tab[blue_band] - tab[red_band]
    dat_y = tab[red_band]
    fig.gca().scatter(dat_x, dat_y, c="navy", marker="x", alpha=0.5)

    fig.gca().invert_yaxis()
    fig.gca().set_xlabel(rf"${name_blue} - {name_red}$ [mag]")    
    fig.gca().set_ylabel(rf"${name_red}$ [mag]")    
    figsize = fig.get_size_inches()
    fig.set_size_inches(figsize[0]/2, figsize[1])
    
    return fig
    
def main():
    file = "table_cleaned.txt"
    cols = ["phot_g_mean_mag", "teff", "logg", "mh"]
    plot_colnames = [r"$G$ [mag]", r"$T_{\rm eff}$ [K]", r"$\log g $", r"[Fe/H]"]
    
    tab = Table.read(file, format="ascii.fixed_width")
    data = tab[cols].to_pandas()
    fig = plot_corner(data, plot_colnames)
    fig.savefig("corner.pdf", dpi=500)

    fig = plot_cmd(tab, "phot_bp_mean_mag", "phot_rp_mean_mag")
    fig.savefig("cmd.pdf", dpi=500)
    

if __name__ == "__main__":
    main()
