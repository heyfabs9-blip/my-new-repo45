import scipy.stats
import streamlit as st
import time

st.header("Lanzar una moneda")

chart = st.empty()

def toss_coin(n):
    trial_outcomes = scipy.stats.bernoulli.rvs(p=0.5, size=n)

    outcome_no = 0
    outcome_1_count = 0
    means = []

    for r in trial_outcomes:
        outcome_no += 1
        if r == 1:
            outcome_1_count += 1

        mean = outcome_1_count / outcome_no
        means.append(mean)

        chart.line_chart(means)
        time.sleep(0.05)

    return mean

number_of_trials = st.slider("¿Número de intentos?", 1, 1000, 10)

if st.button("Ejecutar"):
    st.write(f"Experimento con {number_of_trials} intentos en curso.")
    mean = toss_coin(number_of_trials)
    st.write(f"Media final: {mean:.3f}")
