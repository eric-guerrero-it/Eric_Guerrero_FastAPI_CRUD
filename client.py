import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:8000"


# Descarreguem tots els passatgers mitjançant paginació
def carregar_tots_els_passatgers():
    passatgers_acumulats = []
    skip = 0
    limit = 100

    while True:
        params = {"skip": skip, "limit": limit}
        res = requests.get(f"{API_URL}/elements", params=params)

        if res.status_code != 200:
            print(f"Error HTTP {res.status_code}")
            return None

        llista_registres = res.json().get("resultats", [])

        if not llista_registres:
            break

        passatgers_acumulats.extend(llista_registres)
        skip += limit

    return pd.DataFrame(passatgers_acumulats)


# Creem un passatger mitjançant una petició POST
def afegir_passatger(dades_passatger):
    res = requests.post(f"{API_URL}/elements", json=dades_passatger)

    if res.status_code == 201:
        resultat = res.json()
        print(f"Passatger afegit correctament. ID: {resultat['id']}")
        return resultat['id']

    print(f"Error HTTP {res.status_code}: {res.json()}")
    return None


# Eliminem un passatger mitjançant una petició DELETE
def eliminar_passatger(passatger_id):
    res = requests.delete(f"{API_URL}/elements/{passatger_id}")

    if res.status_code == 200:
        print(f"Passatger amb ID {passatger_id} eliminat correctament.")
        return True

    print(f"Error HTTP {res.status_code}: {res.json()}")
    return False


df_titanic = carregar_tots_els_passatgers()

if df_titanic is not None:
    print(f"Total registres rebuts: {len(df_titanic)}")

    # Netegem els valors nuls necessaris per a l'anàlisi
    df_titanic = df_titanic.dropna(subset=['survived', 'sex', 'pclass'])

    # Assignem etiquetes descriptives
    df_titanic['etiqueta_sexe'] = df_titanic['sex'].map({
        'female': 'Dona', 'male': 'Home'
    })
    df_titanic['etiqueta_classe'] = df_titanic['pclass'].map({
        1: '1a Classe', 2: '2a Classe', 3: '3a Classe'
    })

    # Calculem la taxa de supervivència per classe i sexe
    taxa_supervivencia = df_titanic.groupby(
        ['etiqueta_classe', 'etiqueta_sexe']
    )['survived'].mean().unstack() * 100

    print("\nTaxa de supervivència (%):")
    print(taxa_supervivencia.round(2))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Taxa de supervivència per classe i sexe
    taxa_supervivencia.plot(
        kind='bar',
        ax=ax1,
        color=['#e74c3c', '#3498db'],
        rot=0
    )

    ax1.set_title('Taxa de supervivència per classe i sexe')
    ax1.set_xlabel('Classe del bitllet')
    ax1.set_ylabel('Supervivència (%)')
    ax1.set_ylim(0, 100)
    ax1.legend(title='Sexe')

    # Distribució d'edats segons supervivència
    sup_edat = df_titanic[df_titanic['survived'] == 1]['age'].dropna()
    nosup_edat = df_titanic[df_titanic['survived'] == 0]['age'].dropna()

    ax2.hist(
        [sup_edat, nosup_edat],
        bins=15,
        color=['#2ecc71', '#e74c3c'],
        label=['Supervivents', 'No supervivents'],
        edgecolor='black'
    )

    ax2.set_title("Distribució d'edats segons supervivència")
    ax2.set_xlabel('Edat (anys)')
    ax2.set_ylabel('Nombre de passatgers')
    ax2.legend()

    # Desem el panell en format PNG
    plt.tight_layout()
    plt.savefig('dashboard_titanic.png', dpi=150)

    # Comprovem la creació i eliminació d'un passatger
    print("\nProves CRUD:")

    nou_passatger = {
        "pclass": 1,
        "survived": 1,
        "name": "Garcia, Mr. Joan (Passatger de Prova)",
        "sex": "male",
        "age": 34.0,
        "sibsp": 0,
        "parch": 0,
        "ticket": "TEST-999",
        "fare": 85.0,
        "cabin": "B22",
        "embarked": "S"
    }

    id_creat = afegir_passatger(nou_passatger)

    if id_creat is not None:
        eliminar_passatger(id_creat)

    plt.show()
    