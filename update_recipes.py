import os

import django
import requests

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "track_your_snack.settings")
django.setup()

from track_your_snack.models import Recipe

# 100 random pasta recipes
params = {
    "apiKey": os.environ["API_KEY"],
    "query": "pasta",
    "number": 100,
}

r = requests.get(
    "https://api.spoonacular.com/recipes/complexSearch?query=pasta&number=100",
    params=params,
    timeout=10,
)
r.raise_for_status()
recipes = r.json()["results"]

for r in recipes:
    Recipe.objects.update_or_create(
        id=int(r["id"]),
        defaults={"title": r["title"], "image": r.get("image", "")},
    )
