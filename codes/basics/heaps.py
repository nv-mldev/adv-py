def greet():
    return "hi" 
class Widget:
    pass 

for thing in (42, "hello",[1,2,4], {"a":1}, greet, Widget):
    print(f"id = {id(thing)} type = {type(thing)} repr = {repr(thing)}")

