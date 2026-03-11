#!/usr/bin/env python3
"""countby - Group and count by field. Zero deps."""
import sys,collections
def main():
    field=int(sys.argv[1])-1 if len(sys.argv)>1 else 0
    delim=sys.argv[sys.argv.index('-d')+1] if '-d' in sys.argv else None
    counter=collections.Counter()
    for line in sys.stdin:
        parts=line.strip().split(delim)
        if field<len(parts):counter[parts[field]]+=1
    for val,count in counter.most_common():print(f'{count:>6} {val}')
if __name__=='__main__':main()
