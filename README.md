# PharmApp

Application web de gestion de pharmacie : stock, clients et ventes. Projet étudiant réalisé en 2025 avec Django et PostgreSQL.

![Espace de travail : nombre de produits, produits valides, produits expirés et liste du stock](docs/tableau-de-bord.jpg)

## Fonctionnalités

- **Stock :** ajout, consultation et suppression de produits, classés par catégorie.
- **Alertes :** listes des produits périmés et des produits en stock faible.
- **Ventes :** création d'une commande, facture, et mise à jour automatique du stock.
- **Clients :** fiches clients, avec leur assurance.
- **Suivi :** historique des ventes, nombre de ventes et chiffre d'affaires du jour et du mois.

## Installation

Il faut Python 3.10 à 3.13 et PostgreSQL.

```bash
git clone https://github.com/JDD3021/pharmapp.git
cd pharmapp
python -m venv .venv
```

Activez l'environnement :

- Windows : `.venv\Scripts\activate`
- macOS / Linux : `source .venv/bin/activate`

Installez les bibliothèques, puis créez une base PostgreSQL vide nommée `pharmapp` :

```bash
pip install -r requirements.txt
```

Copiez `.env.example` en `.env`, puis remplissez `SECRET_KEY` et `DB_PASSWORD`. Sur votre ordinateur, mettez aussi `DEBUG=True`. Pour créer une clé secrète :

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Créez les tables et lancez le serveur :

```bash
python manage.py migrate
python manage.py runserver
```

L'application s'ouvre sur http://127.0.0.1:8000/ et l'espace de travail sur http://127.0.0.1:8000/docteur/.

## Organisation du code

| Dossier | Rôle |
|---|---|
| `authentification` | Accueil, inscription et espaces de travail |
| `gestionStock` | Produits, catégories, alertes de stock et de péremption |
| `GestionVente` | Clients, commandes, factures et historique |
| `pharmapp` | Réglages du projet |

## Limites connues

Ce projet est un prototype d'apprentissage, à ne pas utiliser tel quel dans une vraie pharmacie :

- l'inscription existe, mais pas encore la connexion : les pages ne sont pas protégées ;
- la modification d'un produit n'est pas terminée ;
- les espaces assistant, caissier, vendeur et comptable ne sont pas terminés et affichent une erreur ;
- la réduction d'assurance n'est pas encore appliquée au montant final de la facture.

## Contributeurs

[JDD3021](https://github.com/JDD3021) et [Zaria1234](https://github.com/Zaria1234)
