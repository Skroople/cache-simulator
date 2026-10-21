# cache-simulator

A **set-associative cache simulator** in Python with LRU replacement, plus a design exploration: picking a block size and associativity for a fixed 4096-byte cache to minimize average memory access time (AMAT) on a benchmark trace.

Built for a Computer Organization course. The handout is in [ASSIGNMENT.md](ASSIGNMENT.md).

## How it works

Each 32-bit address is split into three fields:

```
| tag | set index | block offset |
        log2(sets)  log2(block_size)
```

`sets = capacity / (block_size × associativity)`. On every access the simulator:

1. Uses the **index** to pick a set.
2. Compares the **tag** with every valid line in that set. A match is a **hit**.
3. On a **miss**, fills an empty line or evicts the **least recently used** one. Each line keeps an age counter that resets on use and grows on every access to its set.

## Design choice

The submitted design is a **4096-byte cache with 1024-byte blocks, 2-way set associative (2 sets)**. Large blocks exploit the strong spatial locality of the benchmark's sequential and row-wise accesses, and 2 ways absorb the conflicts between the array, heap and matrix regions. On the benchmark trace it reaches an AMAT of about **30.3 cycles**, the top scoring tier.

## Run

```bash
python autograder.py                         # validates the design, prints hit rate, AMAT and score
python -m unittest test_cache.py -v          # unit tests
python trace_reader.py traces/benchmark.txt  # quick stats
```
