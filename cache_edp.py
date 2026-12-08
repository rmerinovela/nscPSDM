"""Cache the NSC EDP of every NLTHA: peak absolute displacement of the equivalent SDOF (mm), as EDPnse in
Functions.ipynb. One file per archetype-direction: EDP_cache/EDPa_<arch>.npz with arrays s2, s4, s6, s8 of
shape (150 records, n floors). Run from this folder:  python cache_edp.py  (existing files are skipped).
"""
import os
import glob
import numpy as np
import pandas as pd
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'EDP_cache')
NT = (2, 4, 6, 8)


def peak(path):
    return pd.read_csv(path, sep=r'\s+', header=None, usecols=[1], engine='c')[1].abs().max()


def files(arch):
    return [os.path.join(HERE, f'Results{arch}', f's1BS{nt}storey', f'Disp_GM{i+1}_Floor{j+1}.txt')
            for nt in NT for i in range(150) for j in range(nt)]


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    archs = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, 'M[0-9][0-9][xy].py')))
    with Pool(16) as pool:
        for arch in archs:
            out = os.path.join(OUT, f'EDPa_{arch}.npz')
            if os.path.exists(out):
                print(arch, 'cached', flush=True)
                continue
            v = np.array(pool.map(peak, files(arch), chunksize=50))
            res, k = {}, 0
            for nt in NT:
                res[f's{nt}'] = v[k:k + 150*nt].reshape(150, nt)
                k += 150*nt
            np.savez(out, **res)
            print(arch, 'done', flush=True)
