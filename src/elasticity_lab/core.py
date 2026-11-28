"""Analytics engine for Elasticity Lab.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    prices = data["prices"]
    quantities = data["quantities"]
    if len(prices) != len(quantities) or len(prices) < 2:
        raise ValueError("prices and quantities need the same length of at least 2")
    lp = [math.log(float(p)) for p in prices]
    lq = [math.log(float(q)) for q in quantities]
    mx, my = statistics.fmean(lp), statistics.fmean(lq)
    den = sum((x - mx) ** 2 for x in lp)
    if den == 0:
        raise ValueError("prices show no variation")
    slope = sum((x - mx) * (y - my) for x, y in zip(lp, lq)) / den
    return {
        "elasticity": round(slope, 4),
        "classification": "elastic" if abs(slope) > 1 else "inelastic",
        "direction": "normal" if slope < 0 else "unusual",
        "suggested_markup": round(-1 / slope, 4) if slope < 0 else None,
        "observations": len(prices),
    }


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    e = result["elasticity"]
    if result["classification"] == "elastic":
        return f"AI analyst: demand is elastic ({e}); a price rise is likely to reduce total revenue."
    return f"AI analyst: demand is inelastic ({e}); volume is relatively insensitive to price."
