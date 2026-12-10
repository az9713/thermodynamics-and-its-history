"""Self-check of ch17/ep173.md (frame, Part 3.3); uses check_episode of ep172_check.py.
Run: python code/ch17/ep173_check.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ep172_check import check_episode

assert check_episode(173, 40, 59, [40, 41, 42, 43, 45, 46])
print('PASS')
