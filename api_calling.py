from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import streamlit as st
import io

#loading the environment variable
load_dotenv()

my_api_key = os.getenv("GENIMI_API_KEY")

#initializing a client
client=genai.Client(api_key=my_api_key)


# Note Generator
def note_generator(images):
    promte="""Summarize the picture in note formate at mas 100 words, 
    make sure to add necessery marksdown to diffierentiate different section."""

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,promte]
    )
    return response.text
 
def audio_trancription(text):
    speech = gTTS(text,lang='en',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(images,difficulty):
    promte=f"Generate 3 quizes based on the {difficulty}. Make sure to add amrkdown to differentiate options. Add Correct Answer too.After the quiz."

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,promte]
    )
    return response.text