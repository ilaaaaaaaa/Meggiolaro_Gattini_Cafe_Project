# 🐱 Gattini Cafe — API REST

> Backend REST API per la prima caffetteria al mondo gestita da gatti esigenti.  
> Costruita con **Django**, **Django REST Framework** e autenticazione **JWT**.

---

## Indice

- [Requisiti](#requisiti)
- [Installazione](#installazione)
- [Avvio del server](#avvio-del-server)
- [Credenziali admin](#credenziali-admin)
- [Struttura del progetto](#struttura-del-progetto)
- [Endpoint disponibili](#endpoint-disponibili)
- [Esempi di chiamate API](#esempi-di-chiamate-api)

---

## Requisiti

- Python 3.11+
- pip

---

## Installazione

### 1. Clona la repository

```bash
git clone https://github.com/tuo-username/Meggiolaro_Gattini_Cafe_Project.git
cd Meggiolaro_Gattini_Cafe_Project
```

### 2. Crea e attiva il virtualenv

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Installa le dipendenze

```bash
pip install -r requirements.txt
```

### 4. Esegui le migrazioni

```bash
python manage.py migrate
```

> Il file `gattini_cafe.db` è già incluso nella repository con dati di esempio (categorie, prodotti, ordini).

---

## Avvio del server

```bash
python manage.py runserver
```

Il server sarà disponibile su `http://127.0.0.1:8000/`.

---

## Credenziali admin

| Campo    | Valore         |
|----------|----------------|
| Username | `ilamegg`      |
| Email    | `ilamegg07@gmail.com` |
| Password | `1234`         |

---

## Struttura del progetto

```
Meggiolaro_Gattini_Cafe_Project/
├── manage.py
├── gattini_cafe.db
├── requirements.txt
├── README.md
├── .gitignore
├── gattini_cafe_project/
│   ├── settings.py
│   └── urls.py
└── api/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    └── permissions.py
```

---

## Endpoint disponibili

### Autenticazione

| Metodo | Endpoint | Auth | Descrizione |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | No | Registrazione nuovo utente |
| POST | `/api/auth/login/` | No | Login — restituisce access + refresh token |
| POST | `/api/auth/token/refresh/` | No | Rinnova l'access token |
| GET | `/api/auth/me/` | Sì | Dati dell'utente autenticato |

### Menu (pubblici)

| Metodo | Endpoint | Auth | Descrizione |
|--------|----------|------|-------------|
| GET | `/api/categorie/` | No | Lista categorie |
| GET | `/api/categorie/{id}/` | No | Dettaglio categoria |
| GET | `/api/prodotti/` | No | Lista prodotti |
| GET | `/api/prodotti/{id}/` | No | Dettaglio prodotto |

> Parametri opzionali per `/api/prodotti/`: `?categoria=<id>`, `?disponibile=true`, `?search=<testo>`

### Gestione menu (solo admin)

| Metodo | Endpoint | Auth | Descrizione |
|--------|----------|------|-------------|
| POST | `/api/prodotti/` | Sì (admin) | Crea prodotto |
| PUT/PATCH | `/api/prodotti/{id}/` | Sì (admin) | Modifica prodotto |
| DELETE | `/api/prodotti/{id}/` | Sì (admin) | Elimina prodotto |
| POST | `/api/categorie/` | Sì (admin) | Crea categoria |
| PUT | `/api/categorie/{id}/` | Sì (admin) | Modifica categoria |
| DELETE | `/api/categorie/{id}/` | Sì (admin) | Elimina categoria |

### Ordini (utente autenticato)

| Metodo | Endpoint | Auth | Descrizione |
|--------|----------|------|-------------|
| GET | `/api/ordini/` | Sì | Lista ordini (propri o tutti se admin) |
| POST | `/api/ordini/` | Sì | Crea nuovo ordine |
| GET | `/api/ordini/{id}/` | Sì | Dettaglio ordine |
| PATCH | `/api/ordini/{id}/stato/` | Sì (admin) | Aggiorna stato ordine |

---

## Esempi di chiamate API

### 1. Registrazione utente

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "micio", "email": "micio@gattini.cafe", "password": "password123"}'
```

**Risposta:**
```json
{
    "username": "micio",
    "email": "micio@gattini.cafe"
}
```

---

### 2. Login e ottenimento token JWT

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "micio", "password": "password123"}'
```

**Risposta:**
```json
{
    "refresh": "<refresh_token>",
    "access": "<access_token>"
}
```

---

### 3. Lista prodotti con filtro

```bash
curl http://127.0.0.1:8000/api/prodotti/?disponibile=true&categoria=1
```

---

### 4. Creazione ordine (autenticato)

```bash
curl -X POST http://127.0.0.1:8000/api/ordini/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "note": "Senza lattosio!",
    "prodotti": [
        {"prodotto_id": 1, "quantita": 2},
        {"prodotto_id": 3, "quantita": 1}
    ]
  }'
```

---

*Pallino il Maine Coon ringrazia per il vostro contributo. 🐾*
