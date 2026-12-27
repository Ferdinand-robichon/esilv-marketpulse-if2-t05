# MarketPulse : Visa et Mastercard face au S&P 500

Projet final du cours Python, Git, Linux (ESILV A4, IF2, groupe 5).

L'application compare Visa et Mastercard au S&P 500 sur un an, dans un dashboard Dash.

Équipe : Youssef Amor, Wiliams Lopes, Ferdinand Robichon.

## Installation

Python 3.12 et un terminal Linux (WSL ou Codespaces).

```bash
git clone https://github.com/Ferdinand-robichon/esilv-marketpulse-if2-t05.git
cd esilv-marketpulse-if2-t05
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Vérifications

```bash
ruff check .
ruff format --check .
pytest -q
```
