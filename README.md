# Six Degrees of Kevin Bacon

Find the shortest connection between two actors (the "Bacon number"), and compare plain
BFS against bidirectional BFS on a large actor and movie graph.

## How to Run

Requirements: Python 3. The program uses only the Python standard library, so there is
nothing to install to run it.

From the repository root, run:

```
python3 src/main.py
```

Then choose a menu option:

- `[1]` Find the connection between two actors. Enter two actor names when prompted (for
  example `Kevin Bacon` and `Tom Hanks`). It prints the chain of movies that connects
  them, their Bacon number, the algorithm used, the number of nodes explored, and the
  search time.
- `[2]` Run the benchmark that compares BFS and bidirectional BFS over random actor pairs.
  It prints the average nodes explored and the average time for each algorithm.
- `[3]` Exit.

## Running the Tests

```
python3 tests/test_bfs.py
python3 tests/test_bidirectional_bfs.py
```

## Regenerating the Benchmark Charts

The charts in the report can be regenerated (this step needs matplotlib, which is used
only for the charts, not for the program itself):

```
python3 make_chart.py
```

## Team

Six Degrees (Group 8): Brandon Alvarez (@Brandon-Alvarez-03), Jessalyn Escobar
(@jessalynescob), Patrick Lowry (@pattyolowry).

---

## Changelog

### 2026-07-07

- Brandon
  - Added bidirectional BFS to find the shortest connection between two actors (src/bidirectional_bfs.py)
  - Added a benchmark that compares search algorithms by average nodes explored and runtime (src/benchmark.py)
  - Wired both into the CLI menu, and fixed a lookup bug that rejected the actor stored at index 0
  - Added tests for bidirectional BFS and a script to chart the benchmark results
  - Ran the head to head now that plain BFS is in and saved the comparison charts (resources/images/benchmark_nodes.png and benchmark_time.png). Over 1000 random pairs, BFS explored about 36,330 nodes at 167 ms while bidirectional BFS explored about 226 nodes at 2.3 ms.

### 2026-07-06

- Patrick
  - Added the CLI menu to allow a user to select a menu option and input two actors
  - <img width="539" height="229" alt="image" src="https://github.com/user-attachments/assets/af00b2b6-9ef4-431a-b6b3-9232cebe33bf" />


### 2026-06-27

- Patrick
  - Added script to backfill data from BRIDGES API
  - Fetched data for years 1950-2026 and saved in movie_data.csv
    - Note: data is saved to csv because BRIDGES API allows very limited API requests and takes 1 min to fetch each year of data
  - Started a main.py to populate the graph with the csv data

### 2026-06-26

- Patrick
  - Added /src folder for source files
  - Implemented a first draft of the Graph class with basic functions like adding new edges, finding edges, and getting neighbors of a node (needed for traversal)
  - Have not done any thorough testing yet, so there are likely some bugs
