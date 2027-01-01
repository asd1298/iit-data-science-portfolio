"""Run every published IIT notebook in a fresh kernel without rewriting outputs."""
from __future__ import annotations

import argparse
import ast
import os
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]

# Independent numerical spot checks using the fictional inputs in these examples.
# The other cells are execution/saved-output checks, not all-results equivalence tests.
REFERENCE_TEXT = {
    "IIT_07_Python_Conditionals_Loops.ipynb": (
        "Review: Testing, Readiness",
        "Open slots: 4",
        "Units to order: 28",
    ),
    "IIT_10_NumPy_Arrays.ipynb": (
        f"Overall utilization: {43 / 54:.1%}",
    ),
    "IIT_30_Normal_Poisson_Distributions.ipynb": (
        "Risk of missing deadline: 6.7%",
        "P(inquiries exceed capacity): 37.1%",
    ),
    "IIT_31_Probability_Rules_Bayes_Theorem.ipynb": (
        f"Share requiring review: {(18 + 12 - 5) / 60:.1%}",
        f"Missed | long lead time: {10 / 40:.1%}",
        f"P(exception | alert): {(.05 * .8) / (.05 * .8 + .95 * .1):.1%}",
    ),
}


def code_cells(notebook):
    return [cell for cell in notebook.cells if cell.cell_type == "code" and cell.source.strip()]


def check_saved(notebook, path):
    """Reject missing outputs, notebook errors, or blocking keyboard prompts."""
    nbformat.validate(notebook)
    cells = code_cells(notebook)
    if not cells:
        raise ValueError(f"{path.name}: no code cells")
    for i, cell in enumerate(cells, 1):
        if cell.execution_count is None or not cell.outputs:
            raise ValueError(f"{path.name}: code cell {i} has no saved output")
        if any(output.output_type == "error" for output in cell.outputs):
            raise ValueError(f"{path.name}: code cell {i} has a saved error")
        tree = ast.parse(cell.source)
        if any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "input"
            for node in ast.walk(tree)
        ):
            raise ValueError(
                f"{path.name}: code cell {i} uses input(); provide a fixed demo value"
            )


def verify(path: Path) -> int:
    notebook = nbformat.read(path, as_version=4)
    check_saved(notebook, path)
    with tempfile.TemporaryDirectory(prefix="iit-notebook-") as workdir:
        # Inline plots are rendered headlessly. Temporary working directories also
        # expose accidental reliance on local files and avoid dirtying the checkout.
        executed = NotebookClient(
            notebook,
            timeout=180,
            kernel_name="python3",
            allow_errors=False,
            resources={"metadata": {"path": workdir}},
        ).execute()
    cells = code_cells(executed)
    for i, cell in enumerate(cells, 1):
        if cell.execution_count is None or not cell.outputs:
            raise ValueError(f"{path.name}: code cell {i} produced no fresh output")
        if any(output.output_type == "error" for output in cell.outputs):
            raise ValueError(f"{path.name}: code cell {i} produced an error")
    stdout = "\n".join(
        output.text
        for cell in cells
        for output in cell.outputs
        if output.output_type == "stream" and output.name == "stdout"
    )
    for expected in REFERENCE_TEXT.get(path.name, ()):
        if expected not in stdout:
            raise ValueError(f"{path.name}: expected fresh output not found: {expected!r}")
    print(f"PASS {path.name}: {len(cells)} code cells", flush=True)
    return len(cells)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebooks", nargs="*", type=Path, help="Run selected notebooks instead")
    args = parser.parse_args()
    paths = args.notebooks or sorted(ROOT.glob("IIT_*.ipynb"))
    if not paths:
        raise SystemExit("No notebooks found.")
    # These variables are inherited by the isolated kernels.
    os.environ["MPLBACKEND"] = "module://matplotlib_inline.backend_inline"
    os.environ["PYTHONHASHSEED"] = "0"
    total = 0
    failures = []
    for path in paths:
        try:
            total += verify(path.resolve())
        except Exception as exc:
            failures.append((path.name, str(exc)))
            print(f"FAIL {path.name}: {exc}", flush=True)
    if failures:
        raise SystemExit(f"{len(failures)} of {len(paths)} notebooks failed.")
    print(f"All {len(paths)} notebooks passed ({total} code cells).", flush=True)


if __name__ == "__main__":
    main()
