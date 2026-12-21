# TP 11 - Bilan
Parcours mobile : Flutter    Appareil : navigateur Edge

## Contrat
Envoi : montant (float, >0 a 1000000), anciennete (int, 0-600),
        freq_24h (int, 0-500), nuit (int, 0 ou 1)
Reponse : fraude (bool), probabilite (float), version_modele (str), id_requete (str)
Codes : 200, 401, 422, 429

## Flask et Django
| Test          | Flask v1 | Flask v2 | Django |
|---------------|----------|----------|--------|
| Mme Benali    | ?        | 0.8899   | 0.8899 |
| montant = -5  | ?        | ?        | ?      |
| API arretee   | sans objet | sans objet | ?  |

## Plan de tests
| # | Test              | Obtenu |
|---|-------------------|--------|
| 1 | Mme Benali        | 0.8899 |
| 2 | montant = -5      | ?      |
| 3 | mauvaise cle      | ?      |
| 4 | conteneur arrete  | ?      |
| 5 | API muette        | ?      |
| 6 | sans CORS         | ?      |
| 7 | Django, -5        | ?      |
| 8 | mode avion        | non applicable (pas de telephone) |

## Trace
Reference application : ca6fd095
Reference Django : ?
