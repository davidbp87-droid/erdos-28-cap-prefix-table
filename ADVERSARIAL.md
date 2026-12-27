# Adversarial audit

Objections considered:
1. *Pruning bug*: including x checks sums x+a for a in A and 2x, adding 2
   (ordered pairs (x,a),(a,x)) resp. 1. r[x] itself gets +2 from (0,x),(x,0)
   since 0 in A is checked via a=0 in the loop. Excluding x: r[x] is final
   because any later element y>x needs partner x-y<0. Sound.
2. *Elements >N*: cannot contribute to sums <=N with nonnegative partners,
   so restricting A to [0,N] is without loss.
3. *Exactness*: caps 2-5 impossibility at N=max+1 by exhaustive DFS in C
   (search.c, res=0) and independently in Python (exact_check.py, opposite
   branch order). An earlier draft mistakenly used N=10000 pruning, which
   over-prunes for exactness; this was caught and rerun with N=max+1,
   changing maxima 4,10,45,59 to 5,12,55,69.
4. *Witness validity*: literal convolution in verify.py; histograms printed;
   negative controls (cap-1, truncated witness) fail as required.
5. *Novelty*: dated negative searches only; no priority claim. Prior own
   cap-8 work declared in README.
6. *Solver trust*: none for witnesses/exactness (own DFS, two
   implementations). Heuristic search path for caps 6-7 is not trusted;
   only the verified witnesses are claimed.
