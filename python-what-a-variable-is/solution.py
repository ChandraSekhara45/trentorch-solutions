def compute_total(price: float, quantity: int) -> float:
    """
    Using variables (not a single combined expression), do the
    following:
      1. `price` and `quantity` are already given as parameters.
      2. Create a variable `subtotal` equal to price * quantity.
      3. Create a variable `tax` equal to 8% of subtotal (0.08).
      4. Reassign `subtotal` by adding `tax` to it, using the
         += shorthand.
    Return the final value of `subtotal`.
    """
    subtotal = price * quantity 
    tax = subtotal * 0.08 
    subtotal += tax 
    return subtotal


def swap_two_variables(a, b):
    a , b = b , a 
    return a , b
