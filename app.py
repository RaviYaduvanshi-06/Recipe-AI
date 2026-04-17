import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Replace with your actual API key
GEMINI_API_KEY = "AIzaSyBBcFf9S-ONB1a-UoOPvKSJTAthYoAo_sw"
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the model
model = genai.GenerativeModel('models/gemini-1.5-flash')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_recipe():
    data = request.json
    ingredients = data.get('ingredients', '')
    
    prompt = f"Create a delicious recipe using these ingredients: {ingredients}. Include a title, prep time, and step-by-step instructions."

    try:
        response = model.generate_content(prompt)
        # return the generated text
        return jsonify({"recipe": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)