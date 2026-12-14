# API de IMC

IMC = peso / altura². Python 3, sem dependências externas.

- Rodar: `python server.py [porta]` (padrão 8000) e abrir http://localhost:8000
- Testes: `python -m unittest`
- API: `POST /api/imc` com `{"peso": 70, "altura": 1.75}` ou `GET /api/imc?peso=70&altura=1.75`

Resposta: `{"peso":70,"altura":1.75,"imc":22.86,"classificacao":"Normal"}`

Faixas: Magreza (< 18,5), Normal (18,5–24,9), Sobrepeso (> 24,9 e ≤ 30), Obesidade (> 30).
