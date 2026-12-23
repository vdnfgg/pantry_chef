import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Recipe


def recipe_list(request):
    recipes = Recipe.objects.values("id", "title", "image")

    q = request.GET.get("q")
    if q:
        recipes = recipes.filter(title__icontains=q)

    return JsonResponse({"results": list(recipes)})


@csrf_exempt
@require_http_methods(["GET", "PATCH", "DELETE"])
def recipe_id(request, pk):
    r = get_object_or_404(Recipe, pk=pk)

    if request.method == "DELETE":
        r.delete()
        return HttpResponse(status=204)

    if request.method == "PATCH":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "invalid json"}, status=400)

        r.title = data.get("title", r.title)
        r.image = data.get("image", r.image)
        r.full_clean()
        r.save()

    return JsonResponse({"id": r.id, "title": r.title, "image": r.image})
