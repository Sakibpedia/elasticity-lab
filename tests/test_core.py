"""Tests for Elasticity Lab.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from elasticity_lab.core import ai_insight, analyze

SAMPLE = {'prices': [10, 12, 14, 16, 18], 'quantities': [100, 88, 75, 62, 50]}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
