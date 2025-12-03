# Lateral Thinking AI Experiment

A Streamlit-based experiment exploring how different types of AI feedback affect user experience and perception.

## Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure OpenAI API Key:**
   
   You have three options:
   
   **Option A: Streamlit Secrets (Recommended for production)**
   - Create a `.streamlit/secrets.toml` file
   - Add: `OPENAI_API_KEY = "your-api-key-here"`
   
   **Option B: Environment Variable**
   - Export: `export OPENAI_API_KEY="your-api-key-here"`
   
   **Option C: Manual Configuration**
   - Edit `main.py` and replace `"YOUR_OPENAI_API_KEY"` with your actual key
   - ⚠️ **Not recommended for production** - use secrets or environment variables

3. **Run the application:**
   ```bash
   streamlit run main.py
   ```

## Experiment Flow

1. **Welcome & Consent** - Participants agree to participate
2. **Randomization** - Automatic assignment to one of three conditions:
   - **Sincere**: Honest AI feedback based on performance
   - **Flattery**: Exaggerated positive feedback regardless of performance (with disclosure)
   - **Generic**: Standard acknowledgment
3. **Instructions** - Condition-specific manipulation instructions
4. **The Game** - Lateral thinking puzzle with Yes/No questions
5. **Feedback** - Condition-specific AI feedback
6. **Survey** - Post-experiment Likert scale questions

## Data Collection

All responses are automatically saved to `experiment_data.csv` with the following columns:
- Timestamp
- Condition (Sincere/Flattery/Generic)
- Q1_Happiness (1-7)
- Q2_Enjoyment (1-7)
- Q3_Computer_Smartness (1-7)
- Feedback_Text

## Notes

- The puzzle solution: The man has hiccups. The bartender scares him with a gun, which cures his hiccups.
- The Flattery condition includes a disclosure notice as per experimental design requirements.
- Data is stored locally in CSV format for easy analysis.

