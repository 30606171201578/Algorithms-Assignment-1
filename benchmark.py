"""Run the insertion/merge sort benchmark: python src/benchmark.py"""
from pathlib import Path
import argparse, random, statistics, time, csv, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from insertion_sort import insertion_sort
from merge_sort import merge_sort
SIZES=[100,250,500,750,1000,1500,2000,3000,4000,5000]
def run(repeats=3,seed=42):
    rng=random.Random(seed); rows=[]
    for n in SIZES:
        for kind in ['sorted','reverse','random']:
            a=list(range(n))
            if kind=='reverse': a.reverse()
            elif kind=='random': rng.shuffle(a)
            out,comps,shifts=insertion_sort(a); assert out==sorted(a)
            assert merge_sort(a)==sorted(a)
            it=[]; mt=[]
            for _ in range(repeats):
                t=time.perf_counter(); insertion_sort(a); it.append((time.perf_counter()-t)*1000)
                t=time.perf_counter(); merge_sort(a); mt.append((time.perf_counter()-t)*1000)
            rows.append({'n':n,'input_type':kind,'insertion_sort_ms_median':f'{statistics.median(it):.6f}',
             'insertion_comparisons':comps,'insertion_shifts':shifts,'merge_sort_ms_median':f'{statistics.median(mt):.6f}',
             'repeats':repeats,'seed':seed})
            print(n,kind,'insertion_ms',round(statistics.median(it),4),'merge_ms',round(statistics.median(mt),4))
    with (ROOT/'results/benchmark_results.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--repeats',type=int,default=3); p.add_argument('--seed',type=int,default=42); a=p.parse_args()
    if a.repeats<1: p.error('repeats must be >= 1')
    run(a.repeats,a.seed)
