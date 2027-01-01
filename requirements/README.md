# Python environment

The main `requirements.txt` and its Python 3.12 constraints are the reproducible core. The optional report engines demonstrated in Lessons 15 and 16B are deliberately excluded from automated checks because they are heavier, may require a browser, and can have incompatible dependency constraints.

To explore the actual optional report engines, use a separate environment:

```bash
python3.12 -m venv .venv-eda
source .venv-eda/bin/activate
python -m pip install -r requirements/optional-eda.txt
python -m pip check
```

The optional package versions are available releases, not part of the verified core environment. The notebooks have executable Pandas alternatives; the optional interactive D-Tale server is not started during verification.
