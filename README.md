# Generate Swaps

Generate all combinations from a line-delimited input file and output them to CSV with per-leg columns plus added/removed changes versus the previous combination.

## Input

- `lines.txt` (default): one element per line
- Blank lines are ignored
- Duplicate lines are de-duplicated, preserving first occurrence order

## Usage

```bash
python generate-swaps.py --size 3
```

Optional arguments:

```bash
python generate-swaps.py \
  --size 3 \
  --input lines.txt \
  --output 5_pick_3.csv
```

## Install

No dependencies beyond Python 3.9+.

```bash
python --version
```

## CLI Flags

- `--size` (required): number of elements per combination
- `--input` (optional): path to input file (default: `lines.txt`)
- `--output` (optional): path to output CSV (default: `[num_elements]_pick_[combo_size].csv`)

## Output

CSV columns:

- `combination_index`
- `leg_1` ... `leg_N`
- `added` (pipe-separated elements added vs previous combination)
- `removed` (pipe-separated elements removed vs previous combination)

Notes:

- The first row uses the marker `--` for `added` and `removed`.
- The default output file name is `[num_elements]_pick_[combo_size].csv`.
- The `added` and `removed` fields use `|` as the separator.

## Example

`lines.txt`:

```
A
B
C
```

Sample `lines.txt` with more elements:

```
Alpha
Beta
Gamma
Delta
```

Command:

```bash
python generate-swaps.py --size 2
```

Output (header + first rows):

```
combination_index,leg_1,leg_2,added,removed
1,A,B,--,--
2,A,C,C,B
3,B,C,B,A
```
