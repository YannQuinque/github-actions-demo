import os

a = 2
print("coucou", a)

token = os.environ.get("SECRET_API_TOKEN")

if token:
    print("Secret reçu, longueur :", len(token))
    print("Valeur correcte :", token == "42")
else:
    print("Secret absent")