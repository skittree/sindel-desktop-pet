# Sindel desktop pet

![banner](img/banner.png)

## About

Sindel spawns at the center of the screen. She duplicates herself when she stands still after running around. You can kill her by clicking on her. Click on all Sindels to exit the app.

## Configuration

You can configure the scale or how many Sindels can spawn at a time in `src/sindel/config.py`.

## How to launch this abomination

![she is coming](src/sindel/assets/animations/running-r.gif)

### uv (recommended)

```sh
uv sync
uv run -m sindel
```

### pip

```sh
python -m venv .venv
source .venv/bin/activate
pip install .
python -m sindel
```
