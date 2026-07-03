import sys 
import inspect

print(f"python recursion limit : {sys.getrecursionlimit()}")

def runaway(n=0):
    return runaway(n+1) 

try:
    runaway()
except RecursionError as e:
    print(f"caught a RecursionError: {e}")
    sys.exit(1)

