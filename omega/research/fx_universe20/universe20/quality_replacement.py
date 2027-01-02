# Source-quality replacement only: the October 2025 candidate FX files show
# source order regressions before scoring; no economic selection or retuning.
# Evaluate the intervening unseen August 2025 month using the identical suite.
import suite,sys
suite.PERIODS['202508']=('202507','202508','2025-08-01','2025-09-01')
sys.argv=['suite.py','202508']
suite.main()
