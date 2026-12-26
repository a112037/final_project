import numpy as np
from astropy.table import Table
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib.pyplot as plt
import scienceplots
import utils

def main():
    tab = Table.read("table_cleaned.txt", 
                    format="ascii.fixed_width")
    tab["log_teff"] = np.log10(tab["teff"])
    tab["mu"] = 5 * np.log10( 1 / tab["parallax"] * 100)
    tab["phot_g_mean_mag"] -= tab["mu"]

    fit2 = smf.ols(
        formula="phot_g_mean_mag ~ log_teff + logg + mh",
        data=tab).fit()
    print(fit2.summary())

    
    print("\n\n\n" + "="*20 + "VIF" + "="*20)
    X = sm.add_constant(tab["log_teff", "logg", "mh"].to_pandas())   # include the constant
    for i, name in enumerate(X.columns):
        if name != "const":
            print(name, variance_inflation_factor(X.values, i))


if __name__ == "__main__":
    main()