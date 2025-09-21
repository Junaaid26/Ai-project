# Imports 
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

# load API
from dotenv import load_dotenv
load_dotenv()

# Model initialized
model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
)

st.title("🧠 AI Mental Wellness & Stress Relief Assistant")

age = st.number_input("Enter your Age", min_value=10, max_value=100)
gender = st.selectbox("Select your Gender", ["Male", "Female", "Other"])
sleep_hours = st.number_input("Enter your average daily sleep hours", min_value=0, max_value=12)
lifestyle = st.selectbox("Select your lifestyle", ["Student", "Working Professional", "Retired", "Other"])
period_of_time = st.number_input("Enter number of days for the session", min_value=1, max_value=30)
stress_level = st.select_slider("How stressed do you feel daily?", options=["Low", "Medium", "High"])
physical_activity = st.selectbox("How often do you exercise?", ["Rarely", "1-2 times/week", "3-5 times/week", "Daily"])
social_interaction = st.selectbox("How socially active are you?", ["Very active", "Moderately active", "Rarely", "Not at all"])
diet_quality = st.selectbox("How would you describe your diet?", ["Balanced", "High Junk Food", "Low Nutrition", "Vegetarian/Vegan"])
hobbies = st.text_area("List a few of your hobbies (comma separated)")
support_system = st.selectbox("Do you have a support system (family/friends)?", ["Yes", "Somewhat", "No"])
focus_level = st.select_slider("How well can you focus on tasks?", options=["Very Poor", "Poor", "Average", "Good", "Excellent"])

# Prompt (ALL inside one f-string block)
prompt = f"""
You are a certified mental wellness, productivity, and fitness coach. 
You must follow the instructions carefully and stay within your expertise. 
If any information is missing or unclear, politely state the limitation instead of making up facts.

USER PROFILE:
Age: {age}
Gender: {gender}
Sleep Hours: {sleep_hours}
Lifestyle: {lifestyle}
Period of Time (days): {period_of_time}
Stress Level: {stress_level}
Physical Activity: {physical_activity}
Social Interaction: {social_interaction}
Diet Quality: {diet_quality}
Hobbies: {hobbies}
Support System: {support_system}
Focus Level: {focus_level}

Based on this, provide:
1. Stress & Mental Wellness Analysis
2. Relaxation Techniques (breathing, short breaks, meditation, hobbies, social tips)
3. Balanced Daily Productivity Routine (with rest, focus, and sleep schedule)
4. Lifestyle Improvement Suggestions (small habits that fit the user’s profile)
5. BMI Analysis (estimate if possible from info, else explain limitation)
6. Personalized Workout Plan
7. Personalized Diet Plan

IMPORTANT RULES:
- Do not provide medical or psychiatric advice, prescriptions, or supplements.
- Keep the answer supportive, empathetic, and positive.
- If the request is unrelated, respond: "This app only supports wellness, fitness, and productivity tips."
- Keep the answer clear, step-by-step, and concise.
- Do not hallucinate or make up scientific terms or unsafe advice.
"""

# Generate button
if st.button("Generate Plan"):
    with st.spinner("Generating Plan..."):
        result = model.invoke(prompt)
        st.subheader("🌱 Your Personalized Wellness, Fitness & Productivity Plan")
        st.write(result.content)


