# h1-reporter

HackerOne-markdown report generator for the [necromancer suite](https://github.com/bugsyhewitt).

A small, dependency-free Python library that defines one canonical `Finding`
shape and renders a list of findings to either HackerOne-flavored markdown
(`render_h1md`) or JSON (`render_json`). It exists so every bug-bounty-output
tool in the suite produces a consistent submission body.

## Install

```bash
pip install "h1-reporter @ git+https://github.com/bugsyhewitt/h1-reporter"
```

## Usage

```python
from h1_reporter import Finding, render_h1md, render_json

findings = [
    Finding(
        title="SQL injection in login form",
        severity="high",
        description="The `username` parameter is concatenated directly into a SQL query.",
        reproduction_steps=[
            "Navigate to /login",
            "Submit username `admin' OR '1'='1` with any password",
            "Observe authentication bypass",
        ],
        business_impact="An unauthenticated attacker can bypass authentication.",
        evidence=["POST /login username=admin' OR '1'='1"],
    )
]

print(render_h1md(findings, title="myscanner findings"))
print(render_json(findings))
```

## The `Finding` model

| Field | Type | Notes |
|---|---|---|
| `title` | `str` | Section heading for the finding. |
| `severity` | `str` | One of `info`, `low`, `medium`, `high`, `critical`. Sorted most-severe first. |
| `description` | `str` | What the issue is and why it matters. |
| `reproduction_steps` | `list[str]` | One step per entry; renderer numbers them. |
| `business_impact` | `str` | The impact framing a program owner cares about. |
| `evidence` | `list[str]` | Each entry renders as a fenced code block. |

## Rendering contract

`render_h1md` and `render_json` are pure functions: the same findings always
produce byte-identical output. That determinism is what lets consuming tools
pin fixtures against the rendered result. Output from `render_h1md` always ends
with a single trailing newline.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT — see [LICENSE](LICENSE).
