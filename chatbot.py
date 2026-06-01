import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_ai(question, weather_data):

    prompt = f"""
    Current Weather Information:

    City: {weather_data['city']}
    Temperature: {weather_data['temperature']} °C
    Humidity: {weather_data['humidity']} %
    Wind Speed: {weather_data['wind_speed']} m/s
    Condition: {weather_data['description']}

    User Question:
    {question}

    Answer as a weather assistant.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
weather = {
    "city": "Kochi",
    "temperature": 30,
    "humidity": 80,
    "wind_speed": 4,
    "description": "light rain"
}

print(
    ask_ai(
        "Should I carry an umbrella today?",
        weather
    )
)