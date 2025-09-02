import os
from flask import Flask, request, jsonify
from langchain_cohere.llms import Cohere
import cohere
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
cohere_api_key = os.getenv("COHERE_API_KEY")
co = cohere.Client(cohere_api_key)
#@app.after_request
def add_cors_headers(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Methods', 'GET, PUT, POST, DELETE, OPTIONS')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type, Authorization')
    return response

@app.route('/generate_recipe', methods=['POST'])
def generate_recipe():
    #extracting the data user has provided
    data = request.json
    print("data: ", data)

    vegan = data["isVegan"]
    glutenFree = data["isGlutenFree"]
    dishName = data["dishName"]
    specialInstructions = data["specialInstructions"]

    userInput = f"Create a recipe for {dishName}. Vegan: {vegan}. Gluten-Free: {glutenFree}. Special Instrauction: {specialInstructions} to consider while creating the recipe. Please provide a detailed recipe including ingredients and steps. For example, if the special instruction is irrelavent, please notify the same to the user in a gentle tone."
    #invoking cohere LLm with the prompt(userInput)
    #completion = llm2.invoke(input = userInput)

    response = co.chat(
        message = userInput
    )
    completion = response.text
    #the response that is sent will be sent in the form of json with key "suggestion"
    return jsonify({"suggestion": completion})

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    print("data: ", data)

    #extract the message user has provided
    user_message = data["message"]

    chat_history_received = data["chatHistory"] #Assuming 'chatHistory' is sent from JS

    print("chat_history: ", chat_history_received)

    response = co.chat(
        chat_history = chat_history_received,
        message = user_message
    )
    answer = response.text

    #send the repsonse to the front end
    return jsonify({"suggestion": answer})

if __name__ == '__main__':
    # Run the Flask app
    app.run(debug=True)