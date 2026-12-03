def is_even(n: int) -> bool:
   return n % 2 == 0 

def greet_formal(name: str, title: str) -> str:
    greetings = f"Good day, {title} {name}."
    return greetings
    
def apply_twice(func, value):
    first_result = func(value)
    second_result = func(first_result)
    return second_result
