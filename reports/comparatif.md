| Approche                | F1 cl. 1 | Temps humain | Temps machine | Cout  | Explicabilite | Export         |
|-------------------------|----------|--------------|---------------|-------|---------------|----------------|
| Manuel (TP 3)           | 0.8669   | ~2 h         | 5 min         | 0 MAD | totale        | MLflow         |
| FLAML 60 s              | 0.8550   | ~5 min       | 1 min         | 0 MAD | bonne         | MLflow         |
| Orange, Grad. Boosting  | 0.837    | ~1 h         | quelques s    | 0 MAD | moyenne       | .pkcls         |
| KNIME, meilleur modele  | 0.762    | ~1 h 30      | quelques s    | 0 MAD | totale        | .knwf          |
| KNIME, composant AutoML | 0.8426   | ~30 min      | plusieurs min | 0 MAD | moyenne       | workflow KNIME |

Notes :
- Les protocoles different : partage non stratifie pour FLAML, stratifie dans Orange et KNIME ; le score AutoML KNIME vient d'une validation croisee (4 plis) sur 80 % des donnees.
- KNIME, meilleur modele = Logistic Regression ; Random Forest (~0.08) et Gradient Boosted Trees (0.512) etaient tres inferieurs avec leurs reglages par defaut.
- Un ecart de un ou deux centiemes de F1 n'est pas significatif.
