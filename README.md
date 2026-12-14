# TP Django : Gestion de bibliothèque

Application web Django pour gérer une bibliothèque : ajouter des livres, les consulter, les modifier et gérer les emprunts.

## Fonctionnalités

- Liste des livres disponibles
- Détail d'un livre et historique de ses emprunts
- Ajout et modification d'un livre
- Liste des livres non disponibles
- Emprunt d'un livre (le livre passe automatiquement en « non disponible »)
- Interface d'administration Django

## Technologies

- Python 3
- Django 5.2
- SQLite

## Structure du projet

```
TP_DJANGO/
├── bibliotheque/          # configuration du projet
│   ├── settings.py
│   └── urls.py
├── livres/                # application
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   └── livres/
│   │       ├── ajouter_livre.html
│   │       ├── detail_livre.html
│   │       ├── emprunter_livre.html
│   │       ├── liste_livres.html
│   │       ├── livres_non_disponibles.html
│   │       └── update_livre.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── styles.css
├── manage.py
└── requirements.txt
```

## Modèles

**Livre**

| Champ | Type | Remarque |
|---|---|---|
| `titre` | CharField | |
| `auteur` | CharField | |
| `date_publication` | DateField | |
| `disponible` | BooleanField | `True` par défaut |

**Emprunt**

| Champ | Type | Remarque |
|---|---|---|
| `livre` | ForeignKey → Livre | `on_delete=CASCADE` |
| `nom_emprunteur` | CharField | |
| `date_emprunt` | DateField | date du jour par défaut |

## URLs

| URL | Vue | Description |
|---|---|---|
| `/` | `liste_livres` | Livres disponibles |
| `/livre/<id>/` | `detail_livre` | Détail d'un livre |
| `/ajouter/` | `ajouter_livre` | Formulaire d'ajout |
| `/livre/<id>/modifier/` | `update_livre` | Formulaire de modification |
| `/non-disponibles/` | `livres_non_disponibles` | Livres empruntés |
| `/livre/<id>/emprunter/` | `emprunter_livre` | Formulaire d'emprunt |
| `/admin/` | | Administration |

## Installation

```bash
git clone https://github.com/azizjaouadii/TP_DAJNGO.git
cd TP_DAJNGO

python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

L'application est alors disponible sur http://127.0.0.1:8000/ et l'administration sur http://127.0.0.1:8000/admin/.

## Tests

```bash
python manage.py test livres
```

- `test_liste_livres` : la liste des livres retourne un statut HTTP 200
- `test_ajouter_livre` : un livre est ajouté avec succès

## Auteur

Aziz Jaouadi
