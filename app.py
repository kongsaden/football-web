import streamlit as st

st.title("Football Match Predictor")

home_strength = st.slider("Home team strength", 0, 100, 60)
away_strength = st.slider("Away team strength", 0, 100, 55)

total = home_strength + away_strength
home_win = home_strength / total
away_win = away_strength / total
draw = 1 - (home_win + away_win) * 0.9

if st.button("Predict"):
    st.subheader("Result")
    st.write(f"Home win: {home_win*100:.1f}%")
    st.write(f"Draw: {draw*100:.1f}%")
    st.write(f"Away win: {away_win*100:.1f}%")

