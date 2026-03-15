import streamlit as st
import numpy as np
import pandas as pd

st.title("Simulation du problème du secrétaire et de ses variantes")

candidates_number = st.slider("Nombre de candidats", 10, 1000, 200)
simul_number = st.slider(
    "Nombre de simulations pour chaque situation", 500, 10000, 1200
)


@st.cache_data
def simulation(candidates_number, simul_number, best_cutoff):
    data = np.empty(candidates_number)

    for i in range(data.size):  # i=rang arret
        try_data = np.empty(simul_number)

        for j in range(simul_number):
            candidates = np.random.rand(candidates_number)
            real_best = np.argpartition(candidates, -best_cutoff)[-best_cutoff:]
            if np.max(real_best) <= i:
                try_data[j] = 0
                continue
            best_seen = 0

            for k in range(candidates.size):
                if k <= i and candidates[k] > best_seen:
                    best_seen = candidates[k]
                elif k > i:
                    if candidates[k] > best_seen:
                        if k in real_best:
                            try_data[j] = 1
                        else:
                            try_data[j] = 0
                        break
                    elif k == candidates_number - 1:
                        try_data[j] = 0
        data[i] = np.mean(try_data)

    return data


data_1 = simulation(candidates_number, simul_number, 1)
data_5 = simulation(candidates_number, simul_number, 5)
data_10 = simulation(candidates_number, simul_number, 10)

data = pd.DataFrame({"Seuil 1": data_1, "Seuil 5": data_5, "Seuil 10": data_10})

st.line_chart(data)


st.subheader("Seuil personnalisé")

best_cutoff = st.slider(
    "Seuil de succès par rapport au classement des candidats", 1, 50, 1
)

data_perso = simulation(candidates_number, simul_number, best_cutoff)
st.line_chart(data_perso)
