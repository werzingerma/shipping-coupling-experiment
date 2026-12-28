"""Read the pinned Git trees without switching branches. Run each trial in a fresh package."""

import ast
import csv
import io
import itertools
import json
import subprocess
import sys
import tempfile
from collections import Counter
from importlib import import_module
from pathlib import Path
from zipfile import ZipFile

from tests.oracle import samples

REVISIONS = {
    "base": "5426de4c9826836311ced804210bcd9796615b1e",
    "E01": "cbd4917980c1f41c6a754843d115d0650525c404",
    "E02": "3b46b9f37acee89cd51e1b7ea0ca23e36c31949d",
    "E03": "e322a9eed3679fddda9bfbee4202fe8100c0cc59",
    "E04": "768b7695625ea2bc4223c07d7fbb2f63d8a1cfdd",
    "E05": "68baec7831cbf127fff74d9179504b4b6e14d2d1",
    "E06": "18c609976468a99acaa152bd70dbcd26ec242a89",
}
OUT = Path("results")


def git(*args):
    return subprocess.check_output(["git", *args])


def read_tree(rev):
    with ZipFile(io.BytesIO(git("archive", "--format=zip", rev, "shipping"))) as z:
        return {name: z.read(name) for name in z.namelist() if name.endswith(".py")}


def edges(files):
    # These packages only use explicit, level-one relative imports.
    result = set()
    for path, source in files.items():
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.ImportFrom):
                assert node.level == 1
                names = [node.module] if node.module else [item.name for item in node.names]
                for name in names:
                    target = Path(path).with_name(name + ".py").as_posix()
                    assert target in files
                    result.add((path, target))
            assert not isinstance(node, ast.Import)
    return sorted(result)


def trial(files, case):
    examples = list(samples(case))
    failures = []
    prices = {}
    with tempfile.TemporaryDirectory() as tmp:
        package = Path(tmp) / "trial_shipping"
        package.mkdir()
        for path, content in files.items():
            (package / Path(path).name).write_bytes(content)
        sys.path.insert(0, tmp)
        try:
            try:
                quote = import_module(package.name).quote
            except ImportError:
                return {"import_error": True, "checked": 0, "errors": [], "split_prices": []}
            for args, expected in examples:
                channel, method, total = args
                try:
                    got = quote(*args)
                    prices.setdefault((method, total), {})[channel] = got[0]
                except KeyError:
                    got = "KeyError"
                if got != expected:
                    failures.append(dict(args=args, expected=expected, observed=got))
        finally:
            sys.path.pop(0)
            for mod in list(sys.modules):
                if mod == package.name or mod.startswith(package.name + "."):
                    del sys.modules[mod]
    split = [
        dict(method=m, total=n, **fees)
        for (m, n), fees in prices.items()
        if len(set(fees.values())) > 1
    ]
    return dict(import_error=False, checked=len(examples), errors=failures, split_prices=split)


def write_table(name, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run():
    OUT.mkdir(exist_ok=True)
    changes, imports, omissions, pairs = [], [], [], Counter()
    evidence = {}
    base = read_tree(REVISIONS["base"])
    for case, rev in REVISIONS.items():
        tree = read_tree(rev)
        if case != "base":
            assert git("rev-parse", rev + "^").decode().strip() == REVISIONS["base"]
        for design in "abc":
            prefix = f"shipping/{design}/"
            files = {p: v for p, v in tree.items() if p.startswith(prefix)}
            key = f"{case}/{design}"
            complete = trial(files, case)
            assert (
                not complete["errors"]
                and not complete["import_error"]
                and not complete["split_prices"]
            )
            evidence[key] = complete
            for src, dst in edges(files):
                imports.append(dict(case=case, design=design, source=src, target=dst))
            if case == "base":
                continue
            stats = (
                git("diff", "--no-renames", "--numstat", REVISIONS["base"], rev, "--", prefix)
                .decode()
                .splitlines()
            )
            paths = []
            for line in stats:
                plus, minus, path = line.split("\t")
                paths.append(path)
                changes.append(
                    dict(
                        case=case, design=design, path=path, added=int(plus), removed=int(minus)
                    )
                )
                partial = files.copy()
                if path in base:
                    partial[path] = base[path]
                else:
                    del partial[path]
                result = trial(partial, case)
                evidence[key + "/" + Path(path).name] = result
                omissions.append(
                    dict(
                        case=case,
                        design=design,
                        omitted=path,
                        import_error=result["import_error"],
                        wrong_outputs=len(result["errors"]),
                        split_prices=len(result["split_prices"]),
                    )
                )
            pairs.update(itertools.combinations(sorted(paths), 2))
    write_table("changes.csv", changes)
    write_table("imports.csv", imports)
    write_table("omissions.csv", omissions)
    counts = Counter(r["path"] for r in changes)
    write_table(
        "pairs.csv",
        [
            dict(left=a, right=b, together=n, left_changes=counts[a], right_changes=counts[b])
            for (a, b), n in sorted(pairs.items())
        ],
    )
    (OUT / "trials.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(len(changes), "changed-file instances,", len(omissions), "omission probes")
    print(
        sum(x["checked"] for k, x in evidence.items() if k.count("/") == 1), "complete checks"
    )


if __name__ == "__main__":
    run()
