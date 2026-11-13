import joblib, numpy as np, pandas as pd
from sklearn.metrics import confusion_matrix

COUT_FN, COUT_FP = 1000, 50  # fraude manquee / fausse alerte, en MAD

te = pd.read_csv('data/prepare/test.csv')
m = joblib.load('models/model.pkl')
proba = m.predict_proba(te.drop(columns='fraude'))[:, 1]  # probabilite de fraude

def cout(seuil):
    tn, fp, fn, tp = confusion_matrix(te['fraude'], (proba >= seuil).astype(int)).ravel()
    return COUT_FN * fn + COUT_FP * fp, fn, fp

base = cout(0.50)
print('seuil 0.50 :', base)

meilleur_seuil, meilleur = 0.50, base
for s in np.arange(0.05, 0.951, 0.01):
    c = cout(round(float(s), 2))
    if c[0] < meilleur[0]:
        meilleur_seuil, meilleur = round(float(s), 2), c

print(f'meilleur seuil : {meilleur_seuil}')
print(f'cout : {meilleur[0]} MAD | fraudes manquees : {meilleur[1]} | fausses alertes : {meilleur[2]}')
print(f'economie : {base[0] - meilleur[0]} MAD')
