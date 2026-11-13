| Critere              | Manuel (TP 3) | H2O AutoML       | FLAML         |
|----------------------|---------------|------------------|---------------|
| F1 sur le jeu test   | 0.8669        | 0.8623           | 0.8359        |
| Modele retenu        | foret 300     | Stacked Ensemble | LightGBM      |
| Latence mediane      | non mesuree   | 542.9 ms         | 18.4 ms       |
| Latence p95          | non mesuree   | 622.4 ms         | 29.7 ms       |
| Taille du modele     | 7.8 Mo        | 5.1 Mo        | 43 Ko     |
| Dependances en prod  | Python        | Python + Java    | Python        |
|                      |               | + serveur H2O    |               |
| Explicabilite        | Moyenne       | Faible           | Moyenne       |
