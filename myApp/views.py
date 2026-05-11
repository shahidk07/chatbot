from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import json
from django.http import JsonResponse
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
# Create your views here.
def home(request):
    return render(request,'index.html')

@csrf_exempt
def chat(request):

    if request.method == "POST":

        data = json.loads(request.body)

        user_message = data.get("message")
        
        response=client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{
                "role":"user",
                "content":user_message
            }]
        )
        
        bot_reply=response.choices[0].message.content
        return JsonResponse({
            "reply":bot_reply
        })

    return JsonResponse({
        "error": "Invalid request"
    })
