from .gpt_m07 import replay
import json
import sys

if __name__=='__main__':
    print(json.dumps(replay(sys.argv[1],'2026-06-02','2026-07-31',('2026-06','2026-07')),indent=2,allow_nan=False))
