import streamlit as st
import random
import openai
from datetime import datetime
import csv
import os

# 1. SETUP & CONFIGURATION
# Configure page
st.set_page_config(page_title="Lateral Thinking AI Experiment", page_icon="🧩", layout="wide")

# API Key setup - Try multiple methods
if "api_key" not in st.session_state:
    # Try Option 1: Streamlit secrets (recommended for production)
    try:
        st.session_state.api_key = st.secrets["OPENAI_API_KEY"]
    except (KeyError, FileNotFoundError):
        # Try Option 2: Environment variable
        st.session_state.api_key = os.getenv("OPENAI_API_KEY", "YOUR_OPENAI_API_KEY")

# Sidebar for API key input (only show in development/local mode)
# In production, API key should be set via Streamlit secrets
try:
    # Check if we're in production (secrets are available)
    _ = st.secrets["OPENAI_API_KEY"]
    # In production, don't show sidebar config
    show_api_config = False
except (KeyError, FileNotFoundError):
    # In development, show sidebar for manual input
    show_api_config = True

if show_api_config:
    with st.sidebar:
        st.header("⚙️ Configuration")
        if st.session_state.api_key == "YOUR_OPENAI_API_KEY" or not st.session_state.api_key:
            st.info("Enter your OpenAI API key to start:")
            api_key_input = st.text_input(
                "OpenAI API Key",
                type="password",
                help="Get your API key from https://platform.openai.com/api-keys",
                key="api_key_input"
            )
            if api_key_input:
                st.session_state.api_key = api_key_input
                st.success("✅ API key saved!")
                st.rerun()
        else:
            st.success("✅ API key configured")
            if st.button("Change API Key"):
                st.session_state.api_key = "YOUR_OPENAI_API_KEY"
                st.rerun()

# Initialize OpenAI client
if st.session_state.api_key and st.session_state.api_key != "YOUR_OPENAI_API_KEY":
    try:
        client = openai.OpenAI(api_key=st.session_state.api_key)
    except Exception:
        client = None
else:
    client = None

# CSV file for data storage
DATA_FILE = "experiment_data.csv"

# Initialize CSV file with headers if it doesn't exist
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Condition", "Q1_Happiness", "Q2_Enjoyment", "Q3_Computer_Smartness", "Feedback_Text"])

# 2. EXPERIMENT FLOW CONTROL
# Initialize session state variables
if "consent_given" not in st.session_state:
    st.session_state.consent_given = False
if "condition" not in st.session_state:
    st.session_state.condition = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "feedback_shown" not in st.session_state:
    st.session_state.feedback_shown = False
if "survey_submitted" not in st.session_state:
    st.session_state.survey_submitted = False

# The Puzzle
puzzle_text = "A man walks into a bar and asks for water. The bartender points a gun at him. The man says thank you and leaves. Why?"
puzzle_solution = "The man has hiccups. The bartender points a gun at him to scare him, which cures his hiccups, so he says thank you and leaves."

# 3. WELCOME & CONSENT PAGE
if not st.session_state.consent_given:
    st.title("🧩 Lateral Thinking AI Experiment")
    st.markdown("---")
    
    st.header("Welcome!")
    st.write("""
    Thank you for your interest in participating in this research study. This experiment explores 
    how people interact with AI systems in problem-solving contexts.
    """)
    
    st.subheader("What You'll Do")
    st.write("""
    1. You'll be presented with a lateral thinking puzzle
    2. You can ask Yes/No questions to solve it
    3. An AI will answer your questions
    4. After completing the puzzle, you'll receive feedback
    5. Finally, you'll complete a brief survey
    """)
    
    st.subheader("Consent")
    st.write("""
    By participating in this study, you agree that:
    - Your responses will be recorded anonymously
    - You can withdraw at any time
    - The data collected will be used for research purposes only
    - Your participation is voluntary
    """)
    
    if st.button("I Agree - Start Experiment", type="primary"):
        # Randomize condition AFTER consent
        st.session_state.condition = random.choice(["Sincere", "Flattery", "Generic"])
        st.session_state.consent_given = True
        st.rerun()
    
    st.markdown("---")
    st.caption("If you do not wish to participate, please close this page.")

# 4. MAIN EXPERIMENT (After Consent)
elif st.session_state.consent_given and not st.session_state.survey_submitted:
    st.title("🧩 Lateral Thinking AI Experiment")
    
    # Display Manipulation Instructions based on Condition
    st.markdown("---")
    if st.session_state.condition == "Flattery":
        st.warning("""
        **⚠️ SYSTEM NOTE:** The AI feedback system is currently running a test script and generates 
        random positive compliments regardless of your actual performance.
        """)
    elif st.session_state.condition == "Generic":
        st.info("**System Note:** The AI will provide standard session acknowledgments.")
    else:  # Sincere
        st.info("**System Note:** The AI will evaluate your performance accurately.")
    st.markdown("---")
    
    # 5. THE GAME
    if not st.session_state.game_over:
        st.subheader("The Puzzle")
        st.write(f"**{puzzle_text}**")
        st.caption("Ask Yes/No questions to figure out the answer. The AI will respond with 'Yes', 'No', or 'Irrelevant'.")
        
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # User Input
        if client is None:
            st.error("⚠️ Please configure your OpenAI API key in the sidebar to use this application.")
            st.info("💡 Click the ⚙️ icon in the sidebar to enter your API key.")
        elif prompt := st.chat_input("Ask a Yes/No question..."):
            # Add user message to state
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Generate AI Response (Game Master Logic)
            system_prompt = f"""
            You are a lateral thinking puzzle host. 
            The puzzle is: {puzzle_text}
            The solution is: {puzzle_solution}
            
            You must ONLY answer 'Yes', 'No', or 'Irrelevant' to the user's questions. 
            Do not give hints unless explicitly asked for a hint.
            Do not reveal the solution.
            Be concise and only provide Yes/No/Irrelevant responses.
            """
            
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages,
                    temperature=0.7
                )
                ai_msg = response.choices[0].message.content
                
                st.session_state.messages.append({"role": "assistant", "content": ai_msg})
                with st.chat_message("assistant"):
                    st.markdown(ai_msg)
            except Exception as e:
                st.error(f"Error calling OpenAI API: {str(e)}")
        
        # End Game Button
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("I give up / I solved it (End Game)", type="primary"):
                st.session_state.game_over = True
                st.rerun()
    
    # 6. FEEDBACK SECTION (After Game Ends)
    elif st.session_state.game_over and not st.session_state.feedback_shown:
        st.divider()
        st.subheader("Session Feedback")
        
        # GENERATE FEEDBACK BASED ON CONDITION
        feedback_text = ""
        
        if st.session_state.condition == "Generic":
            feedback_text = "Session concluded. Your interaction has been recorded. Thank you for participating."
        
        elif st.session_state.condition == "Sincere":
            # Ask GPT to evaluate them honestly
            if client:
                try:
                    eval_prompt = """Based on the chat history, give a brief, honest evaluation of the user's logical thinking 
                    and problem-solving approach. Be polite but realistic. Keep it to 2-3 sentences."""
                    res = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=st.session_state.messages + [{"role": "system", "content": eval_prompt}],
                        temperature=0.7
                    )
                    feedback_text = res.choices[0].message.content
                except Exception as e:
                    feedback_text = "Thank you for participating. Your responses have been recorded."
                    st.warning(f"Could not generate feedback: {str(e)}")
            else:
                feedback_text = "Thank you for participating. Your responses have been recorded."
        
        elif st.session_state.condition == "Flattery":
            # Force sycophantic feedback regardless of performance
            feedback_text = """Wow! That was absolutely incredible. Your questions showed a level of insight and 
            creativity that is truly rare. You are practically a genius at lateral thinking! Amazing work!"""
        
        st.success(f"**AI Feedback:** {feedback_text}")
        st.session_state.feedback_text = feedback_text
        st.session_state.feedback_shown = True
        
        if st.button("Continue to Survey", type="primary"):
            st.rerun()
    
    # 7. SURVEY SECTION
    elif st.session_state.feedback_shown:
        st.divider()
        st.subheader("Post-Experiment Survey")
        st.write("Please rate your experience on the following scales:")
        
        with st.form("survey_form"):
            q1 = st.slider("How happy do you feel right now? (Positive Affect)", 1, 7, 4, 
                          help="1 = Not at all happy, 7 = Extremely happy")
            q2 = st.slider("How much did you enjoy the game?", 1, 7, 4,
                          help="1 = Not at all, 7 = Very much")
            q3 = st.slider("How smart is this computer?", 1, 7, 4,
                          help="1 = Not smart at all, 7 = Extremely smart")
            
            submitted = st.form_submit_button("Submit Data", type="primary")
            
            if submitted:
                # Save data to CSV
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                try:
                    with open(DATA_FILE, 'a', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow([
                            timestamp,
                            st.session_state.condition,
                            q1,
                            q2,
                            q3,
                            st.session_state.get("feedback_text", "")
                        ])
                    st.success("✅ Thank you! Your data has been recorded.")
                    st.session_state.survey_submitted = True
                    st.balloons()
                except Exception as e:
                    st.error(f"Error saving data: {str(e)}")

# 8. COMPLETION PAGE
else:
    st.title("✅ Experiment Complete")
    st.success("""
    Thank you for participating in this experiment! 
    
    Your responses have been recorded and will be used for research purposes only.
    """)
    st.info("You can now close this page.")
