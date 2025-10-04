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


# %%
# fpath = '../data/20250820/2025820_Yb/0820Yb00001.asc'
# fpath = '../data/20250820/20250901_YbCd/0901_YbCd_slot800001.asc'
# fpath = '../data/20250820/20250901YbCd2/0901_YbCd2_slot800001.asc'
# fpath = '../data/20250820/2025824_Yb/0824_Yb_slot800001.asc'
fpath = '../data/20250820/2025822b_Yb/08222b_Yb_slot800001.asc'
# fpath = '../data/20250820/20250901Yb/0901_Yb_slot800001.asc'

df = load_data(fpath)
head = load_header(fpath)
spec = df_to_becquerel_spectrum(df, counts_col='count', chn_col='ch')

cal = bq.Calibration("p[0] + p[1] * x", [0.16048448, 0.50082164])
spec.apply_calibration(cal)

# %%

df_Yb169 = pd.read_csv('../lib/169Yb.csv', sep=',', header=0)
df_Yb175 = pd.read_csv('../lib/175Yb.csv', sep=',', header=0)
df_Yb177 = pd.read_csv('../lib/177Yb.csv', sep=',', header=0)
df_Yb178 = pd.read_csv('../lib/178Yb.csv', sep=',', header=0)
df_Yb179 = pd.read_csv('../lib/179Yb.csv', sep=',', header=0)
df_Yb180 = pd.read_csv('../lib/180Yb.csv', sep=',', header=0)
df_Lu177 = pd.read_csv('../lib/177Lu.csv', sep=',', header=0)


# %%
# df_Ta182.columns

# %%
df_Yb169_sub = df_Yb169[(df_Yb169['energy'] > 50) & (df_Yb169['energy'] < 2000 ) & (df_Yb169['intensity_%'] > 1)]
df_Yb175_sub = df_Yb175[(df_Yb175['energy'] > 50) & (df_Yb175['energy'] < 2000 ) & (df_Yb175['intensity_%'] > 0.1)]
df_Yb177_sub = df_Yb177[(df_Yb177['energy'] > 50) & (df_Yb177['energy'] < 2000 ) & (df_Yb177['intensity_%'] > 0.1)]
df_Yb178_sub = df_Yb178[(df_Yb178['energy'] > 50) & (df_Yb178['energy'] < 2000 ) & (df_Yb178['intensity_%'] > 1)]
df_Yb179_sub = df_Yb179[(df_Yb179['energy'] > 50) & (df_Yb179['energy'] < 2000 ) & (df_Yb179['intensity_%'] > 1)]
df_Yb180_sub = df_Yb180[(df_Yb180['energy'] > 50) & (df_Yb180['energy'] < 2000 ) & (df_Yb180['intensity_%'] > 1)]
df_Lu177_sub = df_Lu177[(df_Lu177['energy'] > 50) & (df_Lu177['energy'] < 2000 ) & (df_Lu177['intensity_%'] > 1) & (df_Lu177[' symbol'] == 'Lu')]


# %%
# df_Lu177_sub

# %%
# df_Yb175

# %%
fig, ax = plt.subplots(1,2, figsize=(10,3.8))

spec.plot(ax=ax[0], xmode="energy", yscale="log", lw=.8)
# ax[0].set_xlim(50, 65)
# ax[0].set_xlim(240, 290):

ax[0].set_xlim(50, 500)
ax[0].set_ylim(10, 1e6)

spec.plot(ax=ax[1], xmode="energy", yscale="log", lw=.8)
ax[1].set_xlim(500, 2000)
ax[1].set_ylim(1e-2,1e3)

# ax[0].set_xlim(90, 160)

# ax[0].set_ylim(1e3, 1e5)
# spec.plot(ax=ax[1], xmode="energy", yscale="log", lw=.8)
# ax[1].set_xlim(500, 2000)
# ax[1].set_xlim(600, 900)

# plt.xlim(50,500)
i = 0
for ei in df_Yb169_sub['energy']:
    # print(f"Energy: {ei} keV")
    if i==0:
        ax[0].axvline(ei, color='red', ls='-', lw=0.5, alpha=0.7, label='$^{169}$Yb')
        ax[1].axvline(ei, color='red', ls='-', lw=0.5, alpha=0.7, label='$^{169}$Yb')
    else:
        ax[0].axvline(ei, color='red', ls='-', lw=0.5, alpha=0.7)
        ax[1].axvline(ei, color='red', ls='-', lw=0.5, alpha=0.7)
    i += 1
i = 0
for ei in df_Yb175_sub['energy']:
    # print(f"Energy: {ei} keV")
    if i==0:
        ax[0].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7, label='$^{175}$Yb')
        ax[1].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7, label='$^{175}$Yb')
    else:
        ax[0].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7)
        ax[1].axvline(ei, color='red', ls='-.', lw=0.5, alpha=0.7)
    i += 1

i = 0
for ei in df_Yb177_sub['energy']:
    # print(f"Energy: {ei} keV")
    if i==0:
        ax[0].axvline(ei, color='red', ls='--', lw=0.5, alpha=0.7, label='$^{177}$Yb')
        ax[1].axvline(ei, color='red', ls='--', lw=0.5, alpha=0.7, label='$^{177}$Yb')
    else:
        ax[0].axvline(ei, color='red', ls='--', lw=0.5, alpha=0.7)
        ax[1].axvline(ei, color='red', ls='--', lw=0.5, alpha=0.7)
    i += 1

# i = 0
# for ei in df_Yb178_sub['energy']:
#     # print(f"Energy: {ei} keV")
#     if i==0:
#         ax[0].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7, label='$^{178}$Yb')
#         ax[1].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7, label='$^{178}$Yb')
#     else:
#         ax[0].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7)
#         ax[1].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7)
#     i += 1

# i = 0
# for ei in df_Yb180_sub['energy']:
#     # print(f"Energy: {ei} keV")
#     if i==0:
#         ax[0].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7, label='$^{180}$Yb')
#         ax[1].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7, label='$^{180}$Yb')
#     else:
#         ax[0].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7)
#         ax[1].axvline(ei, color='orange', ls='--', lw=0.5, alpha=0.7)
#     i += 1

# i = 0
# for ei in df_Yb179_sub['energy']:
#     # print(f"Energy: {ei} keV")
#     if i==0:
#         ax[0].axvline(ei, color='pink', ls='-.', lw=0.5, alpha=0.7, label='$^{179}$Yb')
#         ax[1].axvline(ei, color='pink', ls='-.', lw=0.5, alpha=0.7, label='$^{179}$Yb')
#     else:
#         ax[0].axvline(ei, color='pink', ls='-.', lw=0.8, alpha=1.0)
#         ax[1].axvline(ei, color='pink', ls='-.', lw=0.8, alpha=1.0)
#     i += 1

# i = 0
# for ei in df_Lu177_sub[df_Lu177_sub[' symbol']=='Lu']['energy']:
#     if i == 0:
#         ax[0].axvline(ei, color='green', ls='-', lw=0.5, alpha=0.7, label='$^{177}$Lu')
#         ax[1].axvline(ei, color='green', ls='-', lw=0.5, alpha=0.7, label='$^{177}$Lu')
#     else:
#         ax[0].axvline(ei, color='green', ls='-', lw=0.5, alpha=0.7)
#         ax[1].axvline(ei, color='green', ls='-', lw=0.5, alpha=0.7)
#     i += 1


ax[1].axvline(1274.537, c='blue', ls='-.', lw=0.5, label='$^{22}$Na')  
ax[1].axvline(1460.820, c='orange', ls='-.', lw=0.5, label='$^{40}$K')  


ax[0].legend(loc='upper right', fontsize=9)
ax[1].legend(fontsize=9)  
ax[0].set_xlabel('Energy (keV)')
ax[1].set_xlabel('Energy (keV)')


plt.suptitle('Yb (irradiated on 2025-08-19 at 19:05:08)\nHPGe measurement start:' + head[0].strftime('%Y/%m/%d %H:%M:%S %Z') + ', end: ' + head[1].strftime('%Y/%m/%d %H:%M:%S %Z'), fontsize=9)
fig.tight_layout()
# fig.savefig('YbCd' + head[0].strftime('%Y%m%d_%H%M%S') + '.png', dpi=300)
fig.savefig('Yb' + head[0].strftime('%Y%m%d_%H%M%S') + '.png', dpi=300)



