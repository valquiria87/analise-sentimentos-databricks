"""Static validation for the Databricks notebook export.

This check validates notebook structure and Python syntax only. It does not
execute Spark code or the Databricks AI function.
"""
import ast
import json
from pathlib import Path

NOTEBOOK = Path("analise_sentencas_ia.ipynb")


def main() -> None:
    if not NOTEBOOK.is_file():
        raise SystemExit(f"Notebook not found: {NOTEBOOK}")

    try:
        notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Notebook is not valid UTF-8 JSON: {exc}") from exc

    if notebook.get("nbformat") != 4:
        raise SystemExit("Expected Jupyter notebook format version 4.")

    cells = notebook.get("cells")
    if not isinstance(cells, list) or not cells:
        raise SystemExit("Notebook must contain a non-empty cells list.")

    code_cells = 0
    for index, cell in enumerate(cells, start=1):
        if not isinstance(cell, dict):
            raise SystemExit(f"Cell {index} must be a JSON object.")

        cell_type = cell.get("cell_type")
        if cell_type not in {"code", "markdown", "raw"}:
            raise SystemExit(f"Cell {index} has unsupported type: {cell_type!r}")

        source = cell.get("source", [])
        if isinstance(source, list):
            source = "".join(source)
        if not isinstance(source, str):
            raise SystemExit(f"Cell {index} source must be text or a list of text.")

        if cell_type == "code":
            code_cells += 1
            try:
                ast.parse(source, filename=f"<notebook-cell-{index}>")
            except SyntaxError as exc:
                raise SystemExit(
                    f"Python syntax error in code cell {index}: {exc}"
                ) from exc

    if code_cells == 0:
        raise SystemExit("Notebook must contain at least one Python code cell.")

    print(
        f"Notebook validation passed: valid JSON, nbformat 4, "
        f"{len(cells)} cells, {code_cells} Python code cells."
    )
    print(
        "Scope: structure and syntax only; Spark execution and "
        "ai_analyze_sentiment() require a compatible Databricks workspace."
    )


if __name__ == "__main__":
    main()
