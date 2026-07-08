from collections import defaultdict
from typing import DefaultDict, Dict, List


def aggregate_sales_by_region(sales: List[Dict[str, float]]) -> DefaultDict[str, float]:
    """
    Aggregate sales amounts by region.

    Parameters
    ----------
    sales : List[Dict[str, float]]
        A list of dictionaries where each dictionary contains ``region``,
        ``product``, and ``amount`` keys.

    Returns
    -------
    DefaultDict[str, float]
        A dictionary mapping each region name to the total sales amount.
    """
    totals: DefaultDict[str, float] = defaultdict(float)

    for sale in sales:
        region = sale["region"]
        amount = sale["amount"]
        totals[region] += amount

    return totals
