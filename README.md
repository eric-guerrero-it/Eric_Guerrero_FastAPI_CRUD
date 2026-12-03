# API RESTful del Titanic

Pràctica de desenvolupament d'una API RESTful amb FastAPI
i un client Python independent per a l'anàlisi de dades
amb Pandas i Matplotlib.

El dataset conté 1.309 passatgers i 14 columnes originals.

## Tecnologies

- FastAPI i Pydantic
- Requests
- Pandas i NumPy
- Matplotlib
- Uvicorn

## Instal·lació

```powershell
git clone https://github.com/eric-guerrero-it/Eric_Guerrero_FastAPI_CRUD.git
cd Eric_Guerrero_FastAPI_CRUD
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Execució

Iniciar el servidor:

```powershell
python -m uvicorn main:app --reload
```

Executar el client des d'una altra terminal amb
l'entorn virtual activat:

```powershell
python client.py
```

Documentació Swagger: http://127.0.0.1:8000/docs

## Endpoints

| Mètode | Ruta | Funcionalitat | HTTP |
|---|---|---|---|
| GET | `/` | Informació general | 200 |
| GET | `/elements` | Cerca, filtres i paginació | 200 / 422 |
| GET | `/elements/{id}` | Consulta individual | 200 / 404 |
| POST | `/elements` | Creació d'un passatger | 201 / 422 |
| DELETE | `/elements/{id}` | Eliminació d'un passatger | 200 / 404 |

### Exemples de consulta

- Paginació: `/elements?skip=10&limit=5`
- Cerca: `/elements?search=Allison`
- Filtres: `/elements?survived=1&pclass=1`
- Consulta individual: `/elements/10`

## Anàlisi de dades

El client descarrega els passatgers mitjançant paginació
automàtica, tracta els valors nuls, calcula la taxa de
supervivència i realitza proves de creació i eliminació.

### Taxa de supervivència

| Classe | Dones | Homes |
|---|---:|---:|
| Primera | 96,53 % | 34,08 % |
| Segona | 88,68 % | 14,62 % |
| Tercera | 49,07 % | 15,21 % |

El panell visual es desa a `dashboard_titanic.png`.

![Panell d'anàlisi del Titanic](dashboard_titanic.png)

## Funcionament de les dades

Les modificacions dels registres es mantenen en memòria
sense alterar el CSV original. En reiniciar el servidor,
es recuperen les dades inicials.

## Autor

Eric Guerrero

[GitHub](https://github.com/eric-guerrero-it) · [Email](mailto:egm23f05@gmail.com) · [LinkedIn](https://www.linkedin.com/in/eric-guerrero-matas)
