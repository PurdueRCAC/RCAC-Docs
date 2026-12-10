# Official RCAC documentation website.

## How to set up a local preview server

The site is built with [Zensical](https://zensical.org), which reads `mkdocs.yml` directly.

1. Clone this repository (the `main` branch).
```bash
git clone git@github.com:PurdueRCAC/RCAC-Docs.git
```

2. Go inside the folder, create a Python 3.11+ virtual environment and install the pinned packages in `requirements.txt`.
```bash
cd RCAC-Docs
uv venv .venv                                              # or: python3 -m venv .venv
uv pip install -r requirements.txt --python .venv/bin/python   # or: .venv/bin/python -m pip install -r requirements.txt
```

3. Start the local preview server.
```bash
# Default URL is http://localhost:8000
.venv/bin/zensical serve [-a localhost:8080]
# Build the static site into ./site
.venv/bin/zensical build
```

4. Open local url and check website.
