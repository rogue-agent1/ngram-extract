#!/usr/bin/env python3
"""ngram_extract - Extract and count n-grams from text."""
import sys, re, collections

def ngrams(text, n=2, mode='word'):
    if mode == 'char':
        tokens = list(text.lower())
    else:
        tokens = re.findall(r'\b\w+\b', text.lower())
    grams = [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]
    return collections.Counter(grams)

def main():
    args = sys.argv[1:]
    if '-h' in args or '--help' in args:
        print("Usage: ngram_extract.py [FILE] [-n N] [--char] [--top N]"); return
    n = int(args[args.index('-n')+1]) if '-n' in args else 2
    mode = 'char' if '--char' in args else 'word'
    top = int(args[args.index('--top')+1]) if '--top' in args else 20
    files = [a for a in args if not a.startswith('-') and a not in (str(n),str(top))]
    text = open(files[0]).read() if files else sys.stdin.read()
    counts = ngrams(text, n, mode)
    sep = '' if mode == 'char' else ' '
    for gram, count in counts.most_common(top):
        print(f"  {count:>5} {sep.join(gram)}")

if __name__ == '__main__': main()
