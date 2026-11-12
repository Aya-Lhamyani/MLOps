# TP 7 - Synthese comparative

| Critere | Prefect | Node-RED | CI (GitHub Actions / GitLab CI) |
|---|---|---|---|
| Ce qui declenche l'execution | Planification (cron), bouton Run, API | Evenement : clic, minuterie, erreur, requete HTTP | Evenement Git : push, pull request |
| Qui peut la modifier | Developpeur Python (code) | Profil metier ou technique, a la souris | Developpeur (fichier YAML dans le depot) |
| Cas d'echec | Etat Failed, reessais, journaux par tache, interface rouge | A construire soi-meme (noeud catch, journal, alerte) | Pipeline rouge, blocage de la fusion, notification |
| Versionnement | Fichier .py commite dans Git | Export JSON (flows.json) a commiter manuellement | Fichier YAML versionne avec le code |
| Type de tache adapte | Traitements recurrents ecrits en Python (reentrainement) | Brancher des traitements sur des evenements, surveillance, alertes | Valider le CODE (tests, lint, build) a chaque modification |

Conclusion : Prefect execute et surveille des traitements recurrents ecrits en Python ; Node-RED branche ces traitements sur des evenements (un bouton, une minuterie, une erreur) sans code ; une chaine CI valide le code a chaque modification. Les trois sont complementaires.
