# Anonimizador (FastAPI + Presidio)

Resumo
- Backend FastAPI que expõe endpoints para anonimizar texto usando Presidio.
- Serve um `index.html` simples na raiz para enviar texto.

Pré-requisitos
- Python 3.9+ instalado
- (Windows) PowerShell ou CMD

Instalação (rápido)
1. Criar e ativar venv (Windows):
   ```
   python -m venv .venv
   .venv\Scripts\Activate
   ```
2. Instalar dependências:
   ```
   pip install -r requirements.txt
   ```

Iniciar servidor
```
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
- Abra no navegador: http://localhost:8000




