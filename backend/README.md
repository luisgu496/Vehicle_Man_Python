        # Backend (FastAPI) for Veículos


        ## Como rodar (VSCode / terminal)


        1. Criar e ativar um ambiente virtual (recomendado):

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS / Linux
source .venv/bin/activate
```

2. Instalar dependências:

```bash
pip install -r requirements.txt
```

3. Rodar servidor (dev):

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

O backend ficará disponível em `http://localhost:8080`.

Observações sobre a conversão do Kotlin -> Python estão no README raiz do projeto.
