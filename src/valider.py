import sys, pandas as pd

fichier = sys.argv[1] if len(sys.argv) > 1 else 'data/transactions.csv'
df = pd.read_csv(fichier)
erreurs = []

colonnes = ['montant', 'anciennete', 'freq_24h', 'nuit', 'fraude']
absentes = [c for c in colonnes if c not in df.columns]
if absentes:
    print('VALIDATION ECHOUEE')
    print(' - colonnes absentes :', absentes)
    sys.exit(1)

if df.isna().any().any():
    erreurs.append(f"valeurs manquantes : {int(df.isna().sum().sum())}")
if (df['montant'] <= 0).any():
    erreurs.append(f"montants <= 0 : {int((df['montant'] <= 0).sum())} lignes")
if not df['nuit'].dropna().isin([0, 1]).all():
    erreurs.append('nuit doit valoir 0 ou 1')
if (df['freq_24h'] < 1).any():
    erreurs.append(f"freq_24h < 1 : {int((df['freq_24h'] < 1).sum())} lignes")
taux = df['fraude'].mean()
if not (0.01 <= taux <= 0.50):
    erreurs.append(f"taux de fraude hors de 1 % - 50 % : {taux:.1%}")

if erreurs:
    print('VALIDATION ECHOUEE')
    for e in erreurs:
        print(' -', e)
    sys.exit(1)
print(f'validation OK : {len(df)} lignes, taux de fraude {taux:.1%}')
