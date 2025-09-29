# Python Azure WebApp Test

Dit is een minimalistische Python 3.11 webapp voor Azure, met een testplaatje op `/test` en een homepage die het plaatje toont.

## Starten lokaal

```bash
pip install -r requirements.txt
python src/app.py
```

## Testen

```bash
python -m unittest src/tests/test_app.py
```

## Deployen naar Azure

Gebruik GitHub Actions of Azure Pipelines. Zie `.github/workflows/deploy.yml` voor een voorbeeld workflow.
