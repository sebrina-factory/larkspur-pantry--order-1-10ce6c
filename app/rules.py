"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: check_allergen_swap ---
@helper("Return True if swap must be refused due to declared allergens.")
def check_allergen_swap(contains_declared_allergen: bool) -> bool:
    if not isinstance(contains_declared_allergen, bool):
        raise TypeError("contains_declared_allergen must be a boolean")
    return contains_declared_allergen


# --- stage: is_before_cutoff ---
@helper("Return True if change is made before the delivery cutoff time.")
def is_before_cutoff(delivery_day: int, change_day: int, change_hour: int) -> bool:
    cutoff_day = delivery_day - 1
    cutoff_hour = 18
    if change_day < cutoff_day:
        return True
    if change_day == cutoff_day and change_hour < cutoff_hour:
        return True
    return False


# --- stage: requires_office_approval ---
@helper("Return True if the order requires office channel approval.")
def requires_office_approval(order_id: str) -> bool:
    return order_id.startswith("office-")
