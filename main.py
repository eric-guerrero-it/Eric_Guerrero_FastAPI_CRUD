from typing import Optional

import pandas as pd
import numpy as np
from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel, Field

# Carreguem el dataset i preparem els valors nuls
DATASET_PATH = "titanic3.csv"
df_titanic = pd.read_csv(DATASET_PATH)
df_titanic = df_titanic.replace({np.nan: None})

# Assignem un identificador únic a cada passatger
df_titanic['id'] = df_titanic.index
seguent_id = len(df_titanic)

# Inicialitzem l'API
app = FastAPI(
    title="API RESTful del Titanic",
    description="API per consultar i gestionar passatgers del Titanic",
    version="1.0.0"
)


# Informació general de l'API
@app.get("/", tags=["General"])
def inici():
    return {
        "missatge": "Benvingut/da a l'API del Titanic!",
        "total_passatgers": len(df_titanic),
        "documentacio_interactiva": "/docs"
    }


# Model de validació per crear passatgers
class PassatgerCreate(BaseModel):
    pclass: int = Field(..., ge=1, le=3)
    survived: int = Field(..., ge=0, le=1)
    name: str
    sex: str
    age: Optional[float] = Field(None, ge=0)
    sibsp: int = Field(0, ge=0)
    parch: int = Field(0, ge=0)
    ticket: Optional[str] = None
    fare: Optional[float] = Field(None, ge=0)
    cabin: Optional[str] = None
    embarked: Optional[str] = None


# Consulta de passatgers amb filtres i paginació
@app.get("/elements", tags=["Passatgers"])
def llistar_passatgers(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    survived: Optional[int] = Query(None, ge=0, le=1),
    pclass: Optional[int] = Query(None, ge=1, le=3),
    sex: Optional[str] = Query(None),
    search: Optional[str] = Query(None)
):
    filtrats = df_titanic.copy()

    # Apliquem els filtres indicats
    if survived is not None:
        filtrats = filtrats[filtrats['survived'] == survived]

    if pclass is not None:
        filtrats = filtrats[filtrats['pclass'] == pclass]

    if sex:
        filtrats = filtrats[filtrats['sex'].str.lower() == sex.lower()]

    if search:
        filtrats = filtrats[filtrats['name'].str.contains(
            search, case=False, na=False, regex=False
        )]

    # Paginació dels resultats
    resultats = filtrats.iloc[skip:skip + limit].to_dict(orient="records")

    return {
        "total_coincidencies": len(filtrats),
        "skip": skip,
        "limit": limit,
        "resultats": resultats
    }


# Consulta d'un passatger pel seu identificador
@app.get("/elements/{id}", tags=["Passatgers"])
def detall_passatger(id: int):
    passatger = df_titanic[df_titanic['id'] == id]

    if passatger.empty:
        raise HTTPException(
            status_code=404,
            detail="Passatger no trobat"
        )

    return passatger.iloc[0].to_dict()


# Creació d'un nou passatger
@app.post("/elements", status_code=201, tags=["Passatgers"])
def crear_passatger(passatger: PassatgerCreate):
    global df_titanic, seguent_id

    nou_dict = passatger.model_dump()
    nou_dict['id'] = seguent_id

    # Afegim el registre i tractem els valors nuls
    df_titanic = pd.concat(
        [df_titanic, pd.DataFrame([nou_dict])],
        ignore_index=True
    )
    df_titanic = df_titanic.replace({np.nan: None})

    seguent_id += 1

    return {
        "missatge": "Passatger afegit correctament",
        "id": nou_dict['id'],
        "dades": nou_dict
    }


# Eliminació d'un passatger pel seu identificador
@app.delete("/elements/{id}", tags=["Passatgers"])
def eliminar_passatger(id: int):
    global df_titanic

    passatger = df_titanic[df_titanic['id'] == id]

    if passatger.empty:
        raise HTTPException(
            status_code=404,
            detail="Passatger no trobat"
        )

    df_titanic = df_titanic.drop(index=passatger.index)

    return {
        "missatge": f"Passatger amb ID {id} eliminat correctament"
    }
