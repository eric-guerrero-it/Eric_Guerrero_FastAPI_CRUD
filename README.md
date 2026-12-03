# API RESTful del Titanic

Pràctica de desenvolupament d'una API RESTful amb FastAPI
i un client Python per a l'anàlisi de dades amb Pandas
i Matplotlib.

## Instal·lació

```bash
python -m pip install -r requirements.txt
```

## Execució

Iniciar el servidor:

```bash
python -m uvicorn main:app --reload
```

Executar el client des d'una altra terminal:

```bash
python client.py
```

Documentació Swagger: http://127.0.0.1:8000/docs

## Endpoints

| Mètode | Ruta | Funcionalitat |
|---|---|---|
| GET | `/` | Informació general |
| GET | `/elements` | Cerca, filtres i paginació |
| GET | `/elements/{id}` | Consulta individual |
| POST | `/elements` | Creació d'un passatger |
| DELETE | `/elements/{id}` | Eliminació d'un passatger |

## Anàlisi de dades

El client descarrega els 1.309 passatgers, tracta els valors
nuls, calcula la taxa de supervivència per classe i sexe,
genera dos gràfics i realitza proves de creació i eliminació.

El panell visual es desa a `dashboard_titanic.png`.

Les modificacions dels registres es mantenen en memòria
sense alterar el CSV original.

![Panell d'anàlisi del Titanic](dashboard_titanic.png)

## Autor

Eric Guerrero
