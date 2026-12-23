Wszystkie dostępne przepisy:
```bash
curl "http://127.0.0.1:8000/api/recipes/"
```

Lista przepisów filtrowana po tytule:
```bash
curl "http://127.0.0.1:8000/api/recipes/?q=tuna"
```

Pojedynczy przepis:
```bash
curl "http://127.0.0.1:8000/api/recipes/662222/"
```

Edycja rekordu:
```bash
curl -X PATCH "http://127.0.0.1:8000/api/recipes/662222/" -H "Content-Type: application/json" -d '{"title": "better tuna pasta"}'
```

Usunięcie rekordu:
```bash
curl -i -X DELETE "http://127.0.0.1:8000/api/recipes/662222/"
```
