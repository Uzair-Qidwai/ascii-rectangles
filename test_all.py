"""
test_all.py — Pytest suite for all 5 ASCII rectangle variants
=============================================================
Imports implementations from rush_all.py and cross-checks each
standalone module (rush-1-N/rush.py) for output parity.

Run:
    pytest test_all.py -v
    pytest test_all.py -v -k "Variant1"
    pytest test_all.py -v --tb=short
"""

import sys
import io
import importlib.util
import pathlib
import pytest

from rush_all import rush_1, rush_2, rush_3, rush_4, rush_5, rush


# ── helpers ───────────────────────────────────────────────────────────────────

def stdout_of(fn, *args) -> str:
    buf = io.StringIO()
    sys.stdout, old = buf, sys.stdout
    try:
        fn(*args)
    finally:
        sys.stdout = old
    return buf.getvalue()


def stderr_of(fn, *args) -> str:
    buf = io.StringIO()
    sys.stderr, old = buf, sys.stderr
    try:
        fn(*args)
    finally:
        sys.stderr = old
    return buf.getvalue()


def lines(text: str) -> list[str]:
    return text.rstrip("\n").split("\n")


def load_module(variant: int):
    """Load rush() from rush-1-N/rush.py."""
    path = pathlib.Path(f"rush-1-{variant}/rush.py")
    spec = importlib.util.spec_from_file_location(f"rush1{variant}", path)
    mod  = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.rush


# ── standard examples (parametrized) ─────────────────────────────────────────

EXAMPLES = [
    (rush_1, 5, 3, ["o---o", "|   |", "o---o"]),
    (rush_1, 5, 1, ["o---o"]),
    (rush_1, 1, 1, ["o"]),
    (rush_1, 1, 5, ["o", "|", "|", "|", "o"]),
    (rush_1, 4, 4, ["o--o", "|  |", "|  |", "o--o"]),
    (rush_2, 5, 3, ["/***\\", "*   *", "\\***/"]),
    (rush_2, 5, 1, ["*****"]),
    (rush_2, 1, 1, ["*"]),
    (rush_2, 1, 5, ["*", "*", "*", "*", "*"]),
    (rush_2, 4, 4, ["/**\\", "*  *", "*  *", "\\**/"]),
    (rush_3, 5, 3, ["ABBBA", "B   B", "CBBBC"]),
    (rush_3, 5, 1, ["BBBBB"]),
    (rush_3, 1, 1, ["B"]),
    (rush_3, 1, 5, ["B", "B", "B", "B", "B"]),
    (rush_3, 4, 4, ["ABBA", "B  B", "B  B", "CBBC"]),
    (rush_4, 5, 3, ["ABBBC", "B   B", "ABBBC"]),
    (rush_4, 5, 1, ["BBBBB"]),
    (rush_4, 1, 1, ["B"]),
    (rush_4, 1, 5, ["B", "B", "B", "B", "B"]),
    (rush_4, 4, 4, ["ABBC", "B  B", "B  B", "ABBC"]),
    (rush_5, 5, 3, ["ABBBC", "B   B", "CBBBA"]),
    (rush_5, 5, 1, ["BBBBB"]),
    (rush_5, 1, 1, ["B"]),
    (rush_5, 1, 5, ["B", "B", "B", "B", "B"]),
    (rush_5, 4, 4, ["ABBC", "B  B", "B  B", "CBBA"]),
]


@pytest.mark.parametrize("fn,x,y,expected", EXAMPLES,
    ids=[f"{fn.__name__}({x},{y})" for fn, x, y, _ in EXAMPLES])
def test_examples(fn, x, y, expected):
    assert lines(stdout_of(fn, x, y)) == expected


# ── Variant 1 ─────────────────────────────────────────────────────────────────

class TestVariant1:
    fn = staticmethod(rush_1)

    def test_2x2(self):
        assert lines(stdout_of(self.fn, 2, 2)) == ["oo", "oo"]

    def test_row_count(self):
        assert len(lines(stdout_of(self.fn, 6, 9))) == 9

    def test_col_width(self):
        assert all(len(r) == 7 for r in lines(stdout_of(self.fn, 7, 4)))

    def test_corners_and_edges(self):
        out = lines(stdout_of(self.fn, 6, 5))
        assert out[0][0] == "o" and out[0][-1] == "o"
        assert out[-1][0] == "o" and out[-1][-1] == "o"
        for row in out[1:-1]:
            assert row[0] == "|" and row[-1] == "|"

    def test_invalid_zero_x(self):
        assert "Invalid size" in stderr_of(self.fn, 0, 5)
        assert stdout_of(self.fn, 0, 5).strip() == ""

    def test_invalid_negative_y(self):
        assert "Invalid size" in stderr_of(self.fn, 5, -3)

    def test_invalid_both_zero(self):
        assert "Invalid size" in stderr_of(self.fn, 0, 0)


# ── Variant 2 ─────────────────────────────────────────────────────────────────

class TestVariant2:
    fn = staticmethod(rush_2)

    def test_2x2(self):
        assert lines(stdout_of(self.fn, 2, 2)) == ["/\\", "\\/"]

    def test_row_count(self):
        assert len(lines(stdout_of(self.fn, 5, 8))) == 8

    def test_col_width(self):
        assert all(len(r) == 7 for r in lines(stdout_of(self.fn, 7, 4)))

    def test_corners(self):
        out = lines(stdout_of(self.fn, 5, 3))
        assert out[0][0] == "/" and out[0][-1] == "\\"
        assert out[-1][0] == "\\" and out[-1][-1] == "/"

    def test_invalid(self):
        assert "Invalid size" in stderr_of(self.fn, -1, 3)

    def test_degenerate_y1_all_stars(self):
        assert stdout_of(self.fn, 4, 1).strip() == "****"


# ── Variant 3 ─────────────────────────────────────────────────────────────────

class TestVariant3:
    fn = staticmethod(rush_3)

    def test_top_corners_A(self):
        out = lines(stdout_of(self.fn, 6, 4))
        assert out[0][0] == "A" and out[0][-1] == "A"

    def test_bottom_corners_C(self):
        out = lines(stdout_of(self.fn, 6, 4))
        assert out[-1][0] == "C" and out[-1][-1] == "C"

    def test_top_differs_from_bottom(self):
        out = lines(stdout_of(self.fn, 6, 4))
        assert out[0] != out[-1]

    def test_2x2(self):
        assert lines(stdout_of(self.fn, 2, 2)) == ["AA", "CC"]

    def test_invalid(self):
        assert "Invalid size" in stderr_of(self.fn, 5, 0)


# ── Variant 4 ─────────────────────────────────────────────────────────────────

class TestVariant4:
    fn = staticmethod(rush_4)

    def test_top_equals_bottom(self):
        out = lines(stdout_of(self.fn, 6, 5))
        assert out[0] == out[-1]

    def test_left_A_right_C(self):
        out = lines(stdout_of(self.fn, 5, 4))
        assert out[0][0] == "A" and out[0][-1] == "C"
        assert out[-1][0] == "A" and out[-1][-1] == "C"

    def test_2x2(self):
        assert lines(stdout_of(self.fn, 2, 2)) == ["AC", "AC"]

    def test_invalid(self):
        assert "Invalid size" in stderr_of(self.fn, 0, 0)


# ── Variant 5 ─────────────────────────────────────────────────────────────────

class TestVariant5:
    fn = staticmethod(rush_5)

    def test_diagonal_A(self):
        out = lines(stdout_of(self.fn, 6, 5))
        assert out[0][0] == "A" and out[-1][-1] == "A"

    def test_diagonal_C(self):
        out = lines(stdout_of(self.fn, 6, 5))
        assert out[0][-1] == "C" and out[-1][0] == "C"

    def test_top_differs_from_bottom(self):
        out = lines(stdout_of(self.fn, 6, 5))
        assert out[0] != out[-1]

    def test_v4_vs_v5_same_top_different_bottom(self):
        assert lines(stdout_of(rush_4, 6, 5))[0] == lines(stdout_of(rush_5, 6, 5))[0]
        assert lines(stdout_of(rush_4, 6, 5))[-1] != lines(stdout_of(rush_5, 6, 5))[-1]

    def test_2x2(self):
        assert lines(stdout_of(self.fn, 2, 2)) == ["AC", "CA"]

    def test_invalid(self):
        assert "Invalid size" in stderr_of(self.fn, 3, -5)


# ── dispatcher ────────────────────────────────────────────────────────────────

class TestDispatcher:
    def test_variant_1(self):
        assert lines(stdout_of(rush, 5, 3, 1)) == ["o---o", "|   |", "o---o"]

    def test_variant_5(self):
        assert lines(stdout_of(rush, 5, 3, 5)) == ["ABBBC", "B   B", "CBBBA"]

    def test_invalid_variant_raises(self):
        with pytest.raises(ValueError):
            rush(5, 3, variant=6)


# ── module parity: rush-1-N/rush.py must match rush_all ──────────────────────

@pytest.mark.parametrize("variant,fn", [
    (1, rush_1), (2, rush_2), (3, rush_3), (4, rush_4), (5, rush_5)
])
def test_module_parity(variant, fn):
    """Each standalone module must produce identical output to rush_all."""
    mod_rush = load_module(variant)
    for x, y in [(5, 3), (5, 1), (1, 5), (4, 4), (1, 1)]:
        assert stdout_of(mod_rush, x, y) == stdout_of(fn, x, y), \
            f"rush-1-{variant}/rush.py diverges at rush({x},{y})"
