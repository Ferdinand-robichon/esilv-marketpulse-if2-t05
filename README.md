# MarketPulse : Visa et Mastercard face au S&P 500

Projet final du cours Python, Git, Linux (ESILV A4, IF2, groupe 5).

L'application compare Visa et Mastercard au S&P 500 sur un an, dans un dashboard Dash. On peut choisir la période : 1 mois, 3 mois, 6 mois ou 1 an.

Équipe : Youssef Amor, Wiliams Lopes, Ferdinand Robichon.

![Dashboard sur un an, au 29/12/2026](docs/dashboard.png)

## Réponse à la question financière

Sur un an, qui de Visa ou de Mastercard a eu la meilleure performance, et ces deux actions ont-elles battu le marché américain ?

Clôtures du 30/12/2025 au 29/12/2026, source Yahoo Finance :

| Série | Rendement | Écart avec le S&P 500 |
|---|---|---|
| Visa | +26,38 % | +19,17 points |
| Mastercard | +18,32 % | +11,11 points |
| S&P 500 | +7,21 % | |

Visa a eu la meilleure performance, et les deux actions ont battu le S&P 500. Le résultat dépend de la période : sur 6 mois, au 29/12/2026, Mastercard (+34,05 %) passe devant Visa (+30,80 %).

Les chiffres du dashboard changent chaque jour, car les données sont rechargées à l'ouverture de la page.

## Installation

Python 3.12 et un terminal Linux (WSL ou Codespaces).

```bash
git clone https://github.com/Ferdinand-robichon/esilv-marketpulse-if2-t05.git
cd esilv-marketpulse-if2-t05
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancement

```bash
python -m scripts.check_data   # vérifie que Yahoo Finance répond
./scripts/run.sh               # dashboard sur http://127.0.0.1:8050
```

## Vérifications

```bash
ruff check .
ruff format --check .
pytest -q
```

Les tests n'utilisent pas internet.

## Limites connues

- Les rendements ne comptent pas les dividendes, ni pour les actions ni pour l'indice.
- Le dernier point est provisoire si la bourse américaine est encore ouverte.
- Yahoo Finance peut être indisponible. Le dashboard affiche alors un message d'erreur.
- On garde seulement les dates présentes dans les trois séries.
- Les performances passées ne permettent pas de prévoir la suite. Ce n'est pas un conseil en investissement.

Les choix du projet sont expliqués dans le [cahier des charges](docs/PROJECT_SCOPE.md).
