# %%
# Convert a pandas DataFrame to a becquerel Spectrum

import numpy as np
import tempfile
import os
import datetime
import scipy
import pandas as pd

# from network import *

# 

# %%
from load_labo import *
# %matplotlib inline
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt

import becquerel as bq
# %matplotlib inline

# %%
# df = load_data('../data/20250820/2025820_Ta/0820Ta_slot800001.asc')
# df = load_data('../data/20250820/2025824_Ta/0824_Ta_slot800001.asc')
# head = load_header('../data/20250820/2025820_Ta/0820Ta_slot800001.asc')
# spec = df_to_becquerel_spectrum(df, counts_col='count', chn_col='ch')
# fptah = '../data/20250820/2025824_Ta/0824_Ta_slot800001.asc'
fpath = '../data/20250820/20250901_Ta/0901_Ta_slot800001.asc'

df = load_data(fpath)
head = load_header(fpath)
spec = df_to_becquerel_spectrum(df, counts_col='count', chn_col='ch')

cal = bq.Calibration("p[0] + p[1] * x", [0.16048448, 0.50082164])
spec.apply_calibration(cal)

# %%
head[0].strftime('%Y/%m/%d %H:%M:%S %Z')

# %%


# %%
recpath = '/home/thiguchi/git/recurlib'

df_Ta182 = pd.read_csv('../lib/182Ta.csv', sep=',', header=0)

# %%
df_Ta182
# df_Ta182.columns

# %%
df_Ta182_sub = df_Ta182[(df_Ta182['energy'] > 50) & (df_Ta182['energy'] < 2000 ) & (df_Ta182['intensity_%'] > 0.5)]

# %%
# df_Ta182_sub['energy']

# %%


fig, ax = plt.subplots(1,2, figsize=(10,4))

spec.plot(ax=ax[0], xmode="energy", yscale="log", lw=.8)
ax[0].set_xlim(50, 500)
ax[0].set_ylim(1000, 1e5)
spec.plot(ax=ax[1], xmode="energy", yscale="log", lw=.8)
ax[1].set_xlim(500, 2000)

# plt.xlim(50,500)
i = 0
for ei in df_Ta182_sub['energy']:
    # print(f"Energy: {ei} keV")
    if i==0:
        ax[0].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7, label='$^{182}$Ta')
        ax[1].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7, label='$^{182}$Ta')
    else:
        ax[0].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7)
        ax[1].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7)
    i += 1
ax[1].axvline(1274.537, c='g', ls='-.', lw=0.5, label='$^{22}$Na')  
ax[1].axvline(1460.820, c='orange', ls='-.', lw=0.5, label='$^{40}$K')  


ax[0].legend()
ax[1].legend()  

plt.suptitle('Ta (irradiated on 2025-08-19 at 19:01:49)\nHPGe measurement start:' + head[0].strftime('%Y/%m/%d %H:%M:%S %Z') + ', end: ' + head[1].strftime('%Y/%m/%d %H:%M:%S %Z'), fontsize=9)
fig.tight_layout()
fig.savefig('Ta' + head[0].strftime('%Y%m%d_%H%M%S') + '.png', dpi=300)
# plt.close()

# %%
# for e in df_Ta182['energy']:
    # print (e)

# %%


# %%



