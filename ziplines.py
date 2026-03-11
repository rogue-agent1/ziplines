#!/usr/bin/env python3
"""ziplines - Zip lines from multiple files. Zero deps."""
import sys,itertools
def main():
    files=[open(f) for f in sys.argv[1:]]
    delim=sys.argv[sys.argv.index('-d')+1] if '-d' in sys.argv else '\t'
    for lines in itertools.zip_longest(*files,fillvalue=''):
        print(delim.join(l.rstrip() for l in lines))
    for f in files:f.close()
if __name__=='__main__':main()
