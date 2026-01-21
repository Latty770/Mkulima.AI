import os
from dotenv import load_dotenv

# --- Load environment variables from .env file ---
load_dotenv()

from flask import Flask, render_template, request, jsonify
# from flask import Flask, render_template, request
from google import genai
from google.genai.errors import APIError

app = Flask(__name__)

# --- 1. Scoring Logic ---
def get_health_data(ndvi_input):
    """Calculates a simple score and problem statement based on a simulated NDVI value."""
    try:
        ndvi = float(ndvi_input)
    except ValueError:
        return None, None, "Invalid NDVI input."

    # Map NDVI to a 0-100 score and determine the problem statement
    score = int(ndvi * 100 / 0.9) # Normalizing to 100 based on max NDVI of ~0.9
    score = min(100, max(0, score)) # Ensure score is between 0 and 100

    if ndvi >= 0.7:
        problem = "Excellent health. Focus on soil maintenance and biodiversity enhancement."
    elif ndvi >= 0.5:
        problem = "Good health. Look for opportunities to increase organic matter and water retention."
    elif ndvi >= 0.3:
        problem = "Moderate degradation. Focus is needed on improving soil structure and covering bare ground."
    else:
        problem = "Severe degradation. Urgent intervention is required to stabilize soil and prevent erosion."
        
    return score, problem

# --- 2. Gemini Integration ---
def get_ai_advice(score, county, problem_statement):
    """Uses the Gemini API to generate localized, actionable advice."""
    try:
        # Client automatically picks up GEMINI_API_KEY from environment variables
        client = genai.Client()
    except Exception as e:
        return f"Error connecting to Gemini API. Check your API key. Error: {e}"

    # CRITICAL: The Prompt Engineering for Localization and Expertise
    system_instruction = (
        "You are an expert regenerative agriculture advisor specializing in Kenyan farming practices. "
        "Your advice must be practical, low-cost, and focused on crops and techniques suitable for the given Kenyan county. "
        "Respond only with the actionable advice, presented as a clear bulleted list."
    )

    prompt = (
        f"A farm located in **{county}** has a **Soil Health Score of {score}/100**. "
        f"The primary finding is: '{problem_statement}'.\n\n"
        "Provide three (3) actionable, low-cost steps the farmer can take to immediately begin soil restoration. "
        "Reference specific local practices, cover crops, or tree species (e.g., Tithonia, Grevillea, Zai pits) where appropriate for the area's climate."
    )

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config={"system_instruction": system_instruction}
        )
        return response.text
    except APIError as e:
        return f"Gemini API Error: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

# --- 3. Flask Routing ---
@app.route('/', methods=['GET', 'POST'])
def index():
    advice = None
    score = None
    problem_statement = None

    if request.method == 'POST':
        ndvi_input = request.form['ndvi']
        county = request.form['county']
        
        # 1. Get Score
        score, problem = get_health_data(ndvi_input)
        
        if score is None:
            # Handle invalid input errors
            return render_template('index.html', advice=problem, score="N/A", problem_statement="")

        # 2. Get AI Advice
        advice = get_ai_advice(score, county, problem)
        
        # Pass all results to the template
        return render_template('index.html', advice=advice, score=score, problem_statement=problem)

    return render_template('index.html', advice=None, score=None, problem_statement=None)

if __name__ == '__main__':
    # Flask will run on http://127.0.0.1:5000/
    app.run(debug=True)