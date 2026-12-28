# Reproduce the study

Use a normal, full clone of the public repository, including the E01–E06 remote branches. A ZIP archive lacks the necessary Git objects. On main run the following from the root with uv and Python 3.13.

```sh
uv sync --locked
uv run --locked ruff check
uv run --locked ruff format --check
uv run --locked pytest -q
uv run --locked python -m analysis.replay
uv run --locked python -m analysis.summary
git diff --exit-code -- 'results/*.csv' results/trials.json
```

The replay loads only the seven pinned Git revisions in [analysis/replay.py](../analysis/replay.py). Each change must have the baseline as its sole starting point. The program reads package sources via git archive into temporary directories and imports them as Python. Run it on trusted code. Your checkout stays on main. The summary rebuilds CSV totals and the chart. Font rendering can vary.

Each complete design receives nine subtotals × two channels × three delivery methods (four in E04). This gives 1,188 complete examples across baseline and the six requests. [The independent oracle](../tests/oracle.py) supplies expected fee vectors and label lists. The replay then runs each one-file omission. Per-case failed input/output pairs are in [trials.json](../results/trials.json). To see the €55 example run:

```sh
uv run python -c "import json; d=json.load(open('results/trials.json',encoding='utf-8')); print(d['E01/a/counter.py']['split_prices'])"
```

To inspect a branch directly, use a clean checkout. Only main includes the replay tools.

```sh
git diff baseline-v1 origin/E01 -- shipping
git switch --detach origin/E01
uv run python -m shipping a shop standard 5500
uv run python -m shipping a counter standard 5500
uv run pytest -q
git switch main
```

Both complete E01 queries charge 490 cents. Baseline quotes both charge zero. Labels differ by channel. The mixed result exists only in the omission trial.

CSV fields: added and removed are Git numstat line counts, including layout changes. Imports include entry-point dispatch and exclude the shared CLI. The pairs table includes only positive joint counts. Each request contributes at most one observation to a pair. Dispatch in the chart is the package's `__init__.py`.
