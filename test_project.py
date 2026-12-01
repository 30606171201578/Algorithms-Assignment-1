from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src'))
from insertion_sort import insertion_sort
from merge_sort import merge_sort
cases=[([],[]),([1],[1]),([4,3,2,1],[1,2,3,4]),([1,2,3,4],[1,2,3,4]),([3,1,2,1],[1,1,2,3])]
for a,expected in cases:
    out,_,_=insertion_sort(a); assert out==expected; assert merge_sort(a)==expected
w=insertion_sort([4,3,2,1]); b=insertion_sort([1,2,3,4])
assert w[1:]==(6,6); assert b[1:]==(3,0)
print('PASS: all sorting tests; worst case = 6 comparisons/6 shifts; best case = 3 comparisons/0 shifts')
