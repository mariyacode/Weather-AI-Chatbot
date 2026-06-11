import gradio as gr
import os
from weather import get_weather
from chatbot import ask_ai


def weather_chatbot(city, question):

    weather = get_weather(city)

    if not weather:
        return "City not found."

    ai_reply = ask_ai(question, weather)

    result = f"""
Weather Report

City: {weather['city']}
Temperature: {weather['temperature']} °C
Humidity: {weather['humidity']} %
Wind Speed: {weather['wind_speed']} m/s
Condition: {weather['description']}

AI Assistant:

{ai_reply}
"""

    return result


interface = gr.Interface(
    fn=weather_chatbot,
    inputs=[
        gr.Textbox(label="Enter City"),
        gr.Textbox(label="Ask Weather AI")
    ],
    outputs="text",
    title="Weather AI Chatbot",
    description="Weather Forecast + AI Assistant"
)

interface.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)