'Summarize class frequencies, minority support and imbalance ratios from fictional machine-learning dataset counts.'
import argparse
import json
import math
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def schema(v, keys):
    if not isinstance(v, dict) or set(v) != set(keys):
        raise ValueError('unexpected fields')


def integer(v, low=0, high=10**9):
    if type(v) is not int or not low <= v <= high:
        raise ValueError('integer outside bounds')
    return v


def items(v, limit=10000):
    if not isinstance(v, list) or len(v)>limit:
        raise ValueError('invalid bounded list')
    return v


def label(v):
    if not isinstance(v,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}',v):
        raise ValueError('invalid identifier')
    return v


def day(v):
    if not isinstance(v,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',v):
        raise ValueError('invalid date')
    return date.fromisoformat(v)


def run(p):
    schema(p,['class_counts']); counts={}
    for row in items(p['class_counts']):
        schema(row,['label','count']); k=label(row['label']); n=integer(row['count'])
        if k in counts: raise ValueError('duplicate class')
        counts[k]=n
    total=sum(counts.values()); minimum=min(counts.values(),default=0); maximum=max(counts.values(),default=0)
    return {'total':total,'classes':len(counts),'counts':dict(sorted(counts.items())),'fractions':{k:v/total if total else None for k,v in sorted(counts.items())},'minority_classes':sorted(k for k,v in counts.items() if v==minimum),'imbalance_ratio':maximum/minimum if minimum else None,'zero_support':sorted(k for k,v in counts.items() if not v)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as f:
            data=f.read(2_000_001)
        if len(data)>2_000_000:
            raise ValueError('file too large')
        print(json.dumps(run(json.loads(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')

if __name__=='__main__':
    main()
