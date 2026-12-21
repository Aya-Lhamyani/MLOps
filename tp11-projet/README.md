# TP 11 - Projet fraude : modele + API REST + applications web et mobile
Commandes depuis tp11-projet, environnement Python active.

## API (port 8000)
    cd api
    uvicorn api.main:app --host 0.0.0.0 --port 8000 --env-file .env
ou dans un conteneur, depuis tp11-projet :
    docker build -t fraude-api:tp11 api
    docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env fraude-api:tp11
Creer api/.env (non commite) :
    API_KEY=cle-app-mobile-tp11
    ORIGINES_WEB=http://localhost:8081,http://localhost:8095
Verification CORS (dans api/) : python verifier_cors.py

## Applications web
    Flask  : python -m flask --app web_flask/app run --port 5000
    Django : cd web_django
             python manage.py migrate
             python manage.py runserver 8090
    Historique : http://localhost:8090/admin/ (python manage.py createsuperuser)

## Application mobile (Flutter)
    cd app_fraude
    flutter run -d edge --web-port 8095
Adresse et cle de l'API : lib/config.dart

## Contrat
POST /v1/predict, en-tete X-API-Key
envoi : {montant, anciennete, freq_24h, nuit}
reponse : {fraude, probabilite, version_modele, id_requete}
Test : Mme Benali (1800, 30, 4, 1) -> 0.8899

## Ports
8000 API, 5000 Flask, 8090 Django, 8095 Flutter web, 8998 serveur muet
(8090 et 8095 remplacent 8080 et 8082, deja occupes sur ce poste)
