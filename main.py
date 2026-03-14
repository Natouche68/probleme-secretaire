import streamlit as st
import numpy as np
import pandas as pd

st.title("Simulation du problème du secrétaire et de ses variantes")

simul_number = st.slider(
    "Nombre de simulations pour chaque situation", 500, 10000, 5000
)

data = np.empty(100)

for i in range(data.size):  # i=rang arret
    try_data = np.empty(simul_number)

    for j in range(simul_number):
        candidates = np.random.rand(100)
        real_best = np.argmax(candidates)
        if real_best <= i:
            try_data[j] = 0
            continue
        best_seen = 0

        for k in range(100):
            if k <= i and candidates[k] > best_seen:
                best_seen = candidates[k]
            elif k > i:
                if candidates[k] > best_seen:
                    if k == real_best:
                        try_data[j] = 1
                    else:
                        try_data[j] = 0
                    break
                elif k == 100:
                    try_data[j] = 0
    data[i] = np.mean(try_data)

st.line_chart(data)
