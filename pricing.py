def calculate_discount(cart_total: float, membership_tier: str) -> float: 
    """ Calculate the discount amount based on cart total and membership tier.
    Membership tiers and their base discounts:
    - 'standard': 0%
    - 'silver':   10%
    - 'gold':     20%

    If the cart_total exceeds $100.00, an additional 5% discount is applied.
    The total discount is capped at 25%.

    Parameters
    ----------
    cart_total : float
        The total value of the shopping cart. Must not be negative.
    membership_tier : str
        The user's membership tier. Case-insensitive.

    Returns
    -------
    float
        The discount amount in dollars, rounded to two decimal places.

    Raises
    ------
    ValueError
        If cart_total is negative.
    """
    if cart_total < 0:
        raise ValueError("Cart total cannot be negative")

    tier_discounts = {
        'standard': 0.0,
        'silver': 0.10,
        'gold': 0.20
    }

    base_discount = tier_discounts.get(membership_tier.lower(), 0.0)
    if cart_total > 100.0:
        base_discount += 0.05

    final_discount_rate = min(base_discount, 0.25)
    return round(cart_total * final_discount_rate, 2)
