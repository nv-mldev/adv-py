import sys 

obj = [1,2,3]

print(f"ref count = {sys.getrefcount(obj)}")

b = obj 
print(f"ref count = {sys.getrefcount(obj)}")

