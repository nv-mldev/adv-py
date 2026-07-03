import inspect 

def depth():

    return len(inspect.stack())
def inner():
    print(f"Stack Depth of inner is {depth()}")

def outer():
    print(f"Depth of outer is {depth()}")
    inner()
    print(f"Depth of the outer after inner call is {depth()}")


print(f"depth of the module is {depth()}")
inner()
