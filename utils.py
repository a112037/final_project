import os
import inspect
import numpy as np
import pandas
from astropy.table import Table

def read_dataset(folder:str, dataset_name:str, show:bool=False) -> Table:
    """
        Automatically read dataset, combine the data and column names, return a table or dataframe.
        - parameters: 
            - folder: the folder that contains datasets.
            - dataset_name: file name without suffix (e.g., `.xls` or `.txt`).
    """
    # read excel data
    df = pandas.read_excel(os.path.join(folder, dataset_name+".xls"), header=None)
    df.columns = [f"col{i+1}" for i in range(df.shape[1])]
    tab = Table.from_pandas(df)

    # read column names
    des = [dataset_name.lower()+".des", dataset_name.lower()+".DES", dataset_name.upper()+".des", dataset_name.upper()+".DES"]
    cols = []
    col_des = []
    for d in des:
        try:
            with open(os.path.join(folder, d), 'r') as f:
                lines = f.readlines()
                cols = []
                for l in lines:
                    if ('.' not in l) or (".des" in l.lower()):
                        continue
                    else:
                        col_des.append(l)
                        c = l.rsplit('.')
                        c = c[1].lstrip(" ")
                        c = c.rsplit(" ")[0]
                        cols.append(c)
                break
        except:
            pass
            
    # combine column names to table
    if len(cols) == len(tab.colnames):
        tab.rename_columns(tab.colnames, cols)
    elif len(cols) == 0:
        print("[warning]", "Unable to open the description file.")
    else:
        print("[warning]", f"Read column names do not match the table columns ({len(cols)}).")

    if show:
        if len(cols) == len(tab.colnames):
            des_len = 0
            for l in col_des:
                des_len = max(len(l), des_len)
    
            print("=" * des_len)
            for l in col_des:
                print(l, end="")
            print("=" * des_len)
            
        tab.pprint_all()
    return tab

def print_result(result, name:str=" ") -> None:
    """
        Print out the regression coefficients of the model. \\
        The `name` serves as the title of the table. Use variable name if not given.
    """
    for var_name, value in inspect.currentframe().f_back.f_locals.items():
        if value is result:
            name = var_name
    
    coef = result.params
    coef.name = "Coef."
    se = result.bse
    se.name = "Std. Err."
    df = coef.to_frame().join(se)

    ll = max([len(i) for i in df.index])
    width = round((ll + 20 - len(name))/2)
    print("="*width, name, "="*width)
    print(df)
    print("=" * (width*2 + len(name) + 2), "\n")

def print_test(test, name:str=" ") -> None:
    for var_name, value in inspect.currentframe().f_back.f_locals.items():
        if value is test:
            name = var_name
    
    print(f"{name}:", test, "\n")
    
