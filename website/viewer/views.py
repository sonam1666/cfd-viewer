import requests
from django.shortcuts import render

API = "http://127.0.0.1:8000"


def home(request):
    try:
        response = requests.get(f"{API}/profile", timeout=10)
        response.raise_for_status()
        profile = response.json()
    except requests.RequestException:
        profile = []
    return render(request, "viewer/home.html", {"profile": profile})