# TP 10 - Bilan

## Mesures (etapes 6 et 7)
| Mesure | req/s | mediane | p95 |
|---------------------------------|-------|---------|-----|
| Modele charge une seule fois | A COMPLETER | A COMPLETER | A COMPLETER |
| Modele recharge a chaque appel | A COMPLETER | A COMPLETER | A COMPLETER |
| 1 processus, 20 clients | 30 | 655.6 ms | 880.1 ms |
| 2 processus, 20 clients | 49 | 398.8 ms | 581.1 ms |

Le passage a 2 processus donne un gain d'environ 1,6 fois (30 a 49 req/s), moins que les 3 fois du sujet : la machine a peu de coeurs, et le generateur de charge tourne sur la meme machine que le serveur.

## Securite (etapes 9 a 16)
| Pratique | Attaque | Brouillon | Version securisee |
|----------------------|--------------------|-----------|-------------------|
| 1 HTTPS | espion | cle X-API-Key et dossier du client lus en clair | octets chiffres, rien de lisible |
| 2 Cle d'API | dictionnaire | cle trouvee en 11 essais ('admin') | 14 essais refuses (401), echec |
| 3 Secrets | docker history | ENV API_KEY visible (history et printenv) | aucune cle dans l'image |
| 4 Validation | entrees piegees | 3 acceptees (200) dont montant negatif et nuit = 7, 3 en erreur 500 | 6 refus (422) |
| 5 Limite de debit | 100 requetes | 100 reponses 200 | 60 reponses 200 puis 40 reponses 429 |
| 6 Erreurs discretes | montant = abc | 500 avec 5112 caracteres (chemin, code, bibliotheques) ; apres correction : 21 caracteres | 422 de 151 caracteres |
| 7 Sans privileges | touch dans models/ | root, faux modele cree | utilisateur app, Permission denied |
| 8 Journal | lecture des logs | cle et donnees du client ecrites | id, version, probabilite, duree seulement |
