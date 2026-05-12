# ascii-rectangles

A Python library for drawing hollow ASCII rectangles in five visual styles, each via a `rush(x, y)` function that renders directly to the terminal.

---

## Project structure

```
.
├── rush_all.py        ← all 5 variants in one file + dispatcher
├── test_all.py        ← full pytest suite (60 tests)
├── demo.py            ← interactive CLI preview tool
├── main.py            ← entry-point template
│
├── rush-1-1/rush.py   ← Variant 1: o / - / |
├── rush-1-2/rush.py   ← Variant 2: / \ *
├── rush-1-3/rush.py   ← Variant 3: A B C  (top=A, bottom=C)
├── rush-1-4/rush.py   ← Variant 4: A B C  (left=A, right=C, top==bottom)
└── rush-1-5/rush.py   ← Variant 5: A B C  (diagonal corners)
```

Each `rush-1-N/rush.py` is a standalone module.  
`rush_all.py` contains all five variants plus a dispatcher for convenience.

---

## Quick start

```bash
pip install pytest          # for the test suite only

# Run all tests
pytest test_all.py -v

# Preview all 5 variants with standard examples
python demo.py

# Preview one variant
python demo.py 3

# Run a specific call on one variant
python demo.py 1 5 3        # variant 1, rush(5, 3)

# Side-by-side comparison of all 5 variants
python demo.py compare 5 3

# All 5 variants on a custom size
python demo.py all 8 6

# Use the dispatcher directly
python -c "from rush_all import rush; rush(5, 3, variant=2)"
```

---

## Character reference

```
         top-left  top-right  h-edge  v-edge  bot-left  bot-right
────────────────────────────────────────────────────────────────────
V1  :       o         o         -       |        o         o
V2  :       /         \         *       *        \         /
V3  :       A         A         B       B        C         C
V4  :       A         C         B       B        A         C      ← top == bottom
V5  :       A         C         B       B        C         A      ← diagonal pair
────────────────────────────────────────────────────────────────────
```

The key distinction between variants 3–5:

| Variant | top-left | top-right | bot-left | bot-right | top == bottom? |
|:-------:|:--------:|:---------:|:--------:|:---------:|:--------------:|
| 3       | A        | A         | C        | C         | No             |
| 4       | A        | C         | A        | C         | **Yes**        |
| 5       | A        | C         | C        | A         | No             |

---

## Output examples

### Variant 1 — `rush(5, 3)`
```
o---o
|   |
o---o
```

### Variant 2 — `rush(5, 3)`
```
/***\
*   *
\***/
```

### Variant 3 — `rush(5, 3)`
```
ABBBA
B   B
CBBBC
```

### Variant 4 — `rush(5, 3)`
```
ABBBC
B   B
ABBBC
```

### Variant 5 — `rush(5, 3)`
```
ABBBC
B   B
CBBBA
```

---

## Edge case rules (all variants)

| Condition          | Behaviour                                      |
|:-------------------|:-----------------------------------------------|
| `x <= 0 or y <= 0` | Print `Invalid size` to **stderr** and return  |
| `y == 1`           | Single horizontal row of `x` characters        |
| `x == 1`           | Single vertical column of `y` characters       |
| `x >= 2, y >= 2`   | Full hollow rectangle                          |

```python
rush(0, 5)   # → "Invalid size" on stderr, nothing on stdout
rush(5, 1)   # → o---o   (V1)   *****  (V2)   BBBBB  (V3–V5)
rush(1, 5)   # → vertical column of 5 characters
```

---

## Running a standalone variant

```bash
cd rush-1-1 && python -c "from rush import rush; rush(5, 3)"
```

Or copy `main.py` into the variant directory:

```bash
cp main.py rush-1-1/
cd rush-1-1 && python main.py 5 3
```

---

## Test suite

```bash
pytest test_all.py -v
```

| Group                    | Tests | What it checks                                  |
|:-------------------------|:-----:|:------------------------------------------------|
| `test_examples`          | 25    | Standard examples, parametrized across variants |
| `TestVariant1`           | 7     | Corners, dimensions, invalid inputs             |
| `TestVariant2`           | 6     | Corner chars `/\`, dimensions, invalid          |
| `TestVariant3`           | 5     | A/C corner placement, top ≠ bottom              |
| `TestVariant4`           | 4     | top == bottom, A left / C right                 |
| `TestVariant5`           | 6     | Diagonal corners, V4 vs V5 comparison           |
| `TestDispatcher`         | 3     | `rush(x, y, variant=N)` dispatcher              |
| `test_module_parity`     | 5     | Each `rush-1-N/rush.py` matches `rush_all.py`   |
| **Total**                | **61**|                                                 |

---

## Implementation notes

- Output uses only `print()` — no `sys.stdout.write`, no return values.
- Invalid dimensions write exclusively to `sys.stderr`; stdout remains empty.
- No third-party dependencies — stdlib only (`sys`, `io`).
