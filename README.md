# Veículos - Python (FastAPI) backend + React frontend


Este projeto é uma conversão do backend Kotlin/Ktor -> Python/FastAPI mantendo o frontend React original.


## Estrutura


- backend/: FastAPI app (ou seja, `app/` é o package). Rode com `uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload`.


- frontend-veiculos/: React + Vite frontend (mesma lógica que você já tinha). O `vite.config.js` já está configurado para proxy `/veiculos` e `/estatisticas` para `http://localhost:8080`.


## Principais mudanças na conversão


1. **Framework:** Ktor (Kotlin) -> FastAPI (Python). Endpoints e comportamento são os mesmos.


2. **Models & validação:** usei `pydantic` (FastAPI) para `Veiculo` e `VeiculoInput`. A validação de `marca` continua no repositório; outras validações (ano, campos vazios) podem ser adicionadas conforme necessidade.


3. **Persitência:** mantive a mesma abordagem em memória (lista). Use um banco (Postgres, SQLite) para produção.


4. **Datas:** `created`/`updated` são strings ISO (`datetime.now().isoformat()`), semelhante ao `LocalDateTime.toString()` do Kotlin.


5. **PATCH:** a implementação aceita tipos mistos (string/number/boolean) e tenta converter, similar ao comportamento do repositório Kotlin.


6. **CORS:** durante dev está `allow_origins=['*']`. Em produção restrinja isso.


## Como rodar (em resumo)


- Backend (Python):
  - python -m venv .venv
  - source .venv/bin/activate  (ou .venv\\Scripts\\activate no Windows)
  - pip install -r backend/requirements.txt
  - cd backend
  - uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload


- Frontend (React):
  - cd frontend-veiculos
  - npm install
  - npm run dev


Abra `http://localhost:5173` (Vite) para ver o frontend. Ele fará proxy para o backend.


