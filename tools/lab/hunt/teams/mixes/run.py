import sys,h,sig
h.score(*{'vote':lambda:("Equal vote of every non-running per-coin idea, original signs",sig.vote()),'learned':lambda:("Slowly learned votes: every idea starts equal, past losers fade out, signs never flip",sig.learned()),'agree':lambda:("Bet only where several independent idea families agree",sig.agree())}[sys.argv[1]](),'mixes')
