import streamlit as st
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ----------------------------------
# PAGE SETTINGS
# ----------------------------------

st.set_page_config(
    page_title="Smart Fitness Recommendation System",
    page_icon="🏋️",
    layout="centered"
)

st.title("🏋️ Smart Fitness Recommendation System")
st.write("Fuzzy Logic Based Workout Recommendation")

# ----------------------------------
# USER INPUTS
# ----------------------------------

weight = st.number_input(
    "Enter Weight (kg)",
    min_value=20.0,
    max_value=200.0,
    value=70.0
)

height = st.number_input(
    "Enter Height (m)",
    min_value=1.0,
    max_value=2.5,
    value=1.75
)

calories_input = st.slider(
    "Calories Consumed Today",
    0,
    4000,
    2200
)

activity_input = st.slider(
    "Activity Level (0-10)",
    0,
    10,
    5
)

# ----------------------------------
# BMI CALCULATION
# ----------------------------------

bmi_value = weight / (height * height)

st.info(f"Your BMI = {bmi_value:.2f}")

# ----------------------------------
# FUZZY VARIABLES
# ----------------------------------

bmi = ctrl.Antecedent(np.arange(0, 41, 1), 'bmi')
calories = ctrl.Antecedent(np.arange(0, 4001, 1), 'calories')
activity = ctrl.Antecedent(np.arange(0, 11, 1), 'activity')

workout = ctrl.Consequent(np.arange(0, 101, 1), 'workout')

# ----------------------------------
# MEMBERSHIP FUNCTIONS
# ----------------------------------

# BMI

bmi['underweight'] = fuzz.trimf(
    bmi.universe,
    [0, 0, 18.5]
)

bmi['normal'] = fuzz.trimf(
    bmi.universe,
    [18, 22, 25]
)

bmi['overweight'] = fuzz.trimf(
    bmi.universe,
    [24, 40, 40]
)

# Calories

calories['low'] = fuzz.trimf(
    calories.universe,
    [0, 0, 1500]
)

calories['medium'] = fuzz.trimf(
    calories.universe,
    [1200, 2200, 3200]
)

calories['high'] = fuzz.trimf(
    calories.universe,
    [2800, 4000, 4000]
)

# Activity

activity['sedentary'] = fuzz.trimf(
    activity.universe,
    [0, 0, 4]
)

activity['moderate'] = fuzz.trimf(
    activity.universe,
    [3, 5, 7]
)

activity['active'] = fuzz.trimf(
    activity.universe,
    [6, 10, 10]
)

# Workout Output

workout['light'] = fuzz.trimf(
    workout.universe,
    [0, 0, 40]
)

workout['moderate'] = fuzz.trimf(
    workout.universe,
    [30, 50, 70]
)

workout['heavy'] = fuzz.trimf(
    workout.universe,
    [60, 100, 100]
)

# ----------------------------------
# RULES
# ----------------------------------

rule1 = ctrl.Rule(
    bmi['overweight'] &
    calories['high'] &
    activity['sedentary'],
    workout['heavy']
)

rule2 = ctrl.Rule(
    bmi['normal'] &
    calories['medium'] &
    activity['moderate'],
    workout['moderate']
)

rule3 = ctrl.Rule(
    bmi['underweight'] &
    calories['low'],
    workout['light']
)

rule4 = ctrl.Rule(
    bmi['overweight'] &
    activity['active'],
    workout['moderate']
)

rule5 = ctrl.Rule(
    calories['high'] &
    activity['active'],
    workout['heavy']
)

rule6 = ctrl.Rule(
    bmi['normal'] &
    activity['active'],
    workout['moderate']
)

rule7 = ctrl.Rule(
    calories['low'] &
    activity['sedentary'],
    workout['light']
)

# ----------------------------------
# CONTROL SYSTEM
# ----------------------------------

fitness_ctrl = ctrl.ControlSystem([
    rule1,
    rule2,
    rule3,
    rule4,
    rule5,
    rule6,
    rule7
])

# ----------------------------------
# BUTTON
# ----------------------------------

if st.button("Generate Recommendation"):

    fitness_sim = ctrl.ControlSystemSimulation(
        fitness_ctrl
    )

    fitness_sim.input['bmi'] = bmi_value
    fitness_sim.input['calories'] = calories_input
    fitness_sim.input['activity'] = activity_input

    fitness_sim.compute()

    score = fitness_sim.output['workout']

    st.subheader("Result")

    st.success(
        f"Workout Score = {score:.2f}"
    )

    st.progress(int(score))

    if score < 40:

        st.warning("LIGHT WORKOUT")

        st.write("""
        ✅ Walking 20 Minutes
        
        ✅ Light Stretching
        
        ✅ Yoga
        
        ✅ Mobility Exercises
        """)

    elif score < 70:

        st.info("MODERATE WORKOUT")

        st.write("""
        ✅ Jogging
        
        ✅ Cycling
        
        ✅ Pushups
        
        ✅ Bodyweight Exercises
        """)

    else:

        st.error("HEAVY WORKOUT")

        st.write("""
        ✅ Cardio 45 Minutes
        
        ✅ Strength Training
        
        ✅ HIIT Workout
        
        ✅ Reduce Excess Calories
        """)

# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")
