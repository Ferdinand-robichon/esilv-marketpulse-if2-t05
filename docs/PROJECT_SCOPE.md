# Cahier des charges

## Équipe

| Membre | GitHub | Rôle |
|---|---|---|
| Ferdinand Robichon (référent) | @Ferdinand-robichon | cahier des charges, données, base 100, dashboard, CI |
| Youssef Amor | @34m0r | performance relative, version de rendu |
| Wiliams Lopes | @Wilivms | choix de la période dans le dashboard, documentation |

Groupe : IF2, équipe 05. Dépôt : https://github.com/Ferdinand-robichon/esilv-marketpulse-if2-t05

Statut : choix des instruments à valider par l'intervenant.

## Question financière

Sur un an, qui de Visa ou de Mastercard a eu la meilleure performance, et ces deux actions ont-elles battu le marché américain ?

Le dashboard s'adresse à un lecteur qui connaît les bases de la bourse et qui veut comparer deux concurrents en un coup d'œil.

## Instruments

| Rôle | Nom | Ticker Yahoo | Cotation |
|---|---|---|---|
| Indice | S&P 500 | `^GSPC` | États-Unis |
| Instrument A | Visa | `V` | NYSE |
| Instrument B | Mastercard | `MA` | NYSE |

Visa et Mastercard font le même métier : elles gèrent des réseaux de paiement par carte et touchent des frais sur les transactions. Les deux font partie du S&P 500. Les trois séries sont en dollars et suivent le même calendrier de bourse.

## Données

- Source : Yahoo Finance, avec la bibliothèque `yfinance`.
- Période : un an. Fréquence : une valeur par jour de bourse.
- Prix retenu : cours de clôture `Close` avec `auto_adjust=False`. Il est corrigé des divisions d'actions (splits) mais pas des dividendes.
- Pourquoi : `^GSPC` ne compte pas les dividendes. Prendre des prix avec dividendes pour les deux actions les avantagerait.
- Jours non cotés et dates manquantes : on garde seulement les dates présentes dans les trois séries. On n'invente aucune valeur.
- Données indisponibles : le dashboard affiche un message d'erreur.

## Calculs

- Rendement sur la période : dernier prix / premier prix - 1, en %.
- Base 100 : prix du jour / premier prix x 100.
- Performance relative : rendement de l'action - rendement de l'indice, en points.

## Dashboard

- Un graphique avec les trois courbes en base 100.
- Une carte par série avec son rendement.
- Une carte par action avec son écart à l'indice.
- La période, la fréquence, la source et l'unité.
- Une interaction : le choix de la période (1 mois, 3 mois, 6 mois, 1 an).

## Tâches

| Issue | Développeur | Relecteur |
|---|---|---|
| #1 Cahier des charges | Ferdinand | Youssef |
| #2 Récupérer et aligner les données | Ferdinand | Youssef |
| #3 Rendements et base 100 | Ferdinand | Wiliams |
| #4 Dashboard | Ferdinand | Wiliams |
| #5 Performance relative à l'indice | Youssef | Ferdinand |
| #6 Choix de la période | Wiliams | Ferdinand |
| #7 Version de rendu (tag) | Youssef | Wiliams |
| #8 Documentation finale | Wiliams | Youssef |

Les critères d'acceptation sont dans chaque Issue.

## Lancement et tests

Les commandes sont dans le README. Les tests n'utilisent pas internet : ils se servent de petites séries fictives.

## Risques et limites

- Yahoo Finance peut être indisponible ou changer de format.
- Le dernier point peut être provisoire si la bourse est encore ouverte.
- Un an de données ne permet pas de prévoir la suite.

## Hors périmètre

Bloomberg, déploiement sur un serveur, Docker, conseil en investissement.
