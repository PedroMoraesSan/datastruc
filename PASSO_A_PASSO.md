# Passo a passo — Autenticador Digital

Este projeto gera um **SHA-1 da raiz da AVL** para **cada linha** de um arquivo `.txt`, seguindo o fluxo: tokenizar → lista encadeada → percorrer ao contrário → inserir na AVL → empilhar → desempilhar e calcular hashes.

---

## 1. Pré-requisitos

- **Python 3.10+** (recomendado)
- Navegador moderno (Chrome, Firefox, Safari, Edge)

---

## 2. Backend (API FastAPI)

Abra um terminal e execute:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

No Windows (PowerShell):

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Suba o servidor (deixe este terminal aberto):

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- API em: **http://127.0.0.1:8000**
- Documentação interativa: **http://127.0.0.1:8000/docs**
- Teste rápido: **http://127.0.0.1:8000/health** → deve responder `{"status":"ok"}`

---

## 3. Frontend (interface web)

### Opção A — Abrir o HTML direto

1. Abra no navegador o arquivo `frontend/index.html` (duplo clique ou arrastar para o Chrome).
2. Confirme que em `frontend/app.js` a linha `API_BASE` aponta para `http://127.0.0.1:8000` (padrão para uso local).
3. Com o **backend rodando** (passo 2), escolha um `.txt`, clique em **Autenticar** e veja a lista de hashes.

> Se o navegador bloquear requisições ao abrir o HTML pelo sistema de arquivos (`file://`), use a opção B.

### Opção B — Servir a pasta `frontend` com HTTP

Em **outro** terminal, na raiz do projeto:

```bash
cd frontend
python3 -m http.server 5500
```

Acesse **http://127.0.0.1:5500** no navegador. O backend continua em `8000`.

### Produção (deploy)

1. Publique o backend (ex.: Railway) e anote a URL pública (`https://...`).
2. Em `frontend/app.js`, altere:

   ```js
   const API_BASE = 'https://SUA-URL-DO-BACKEND';
   ```

3. Publique a pasta `frontend` (ex.: Netlify) sem passo de build.

---

## 4. Uso só pela linha de comando (sem navegador)

Com o ambiente virtual ativado e estando na pasta `backend`:

```bash
python3 authenticator.py
```

Isso valida a frase de exemplo e imprime o hash da raiz (e um aviso se diferir do gabarito do PDF do curso).

Para processar um arquivo e imprimir **um hash por linha**:

```bash
python3 authenticator.py ../sample_text.txt
```

(Ajuste o caminho do `.txt` conforme necessário.)

---

## 5. Testar a API com `curl`

Com o servidor em execução:

```bash
curl -s -X POST "http://127.0.0.1:8000/authenticate" \
  -F "file=@../sample_text.txt"
```

A resposta será JSON no formato: `{"hashes":["...", "..."]}`.

---

## 6. Checklist rápido

| Passo | Ação |
|------|------|
| 1 | `cd backend` → venv → `pip install -r requirements.txt` |
| 2 | `uvicorn main:app --reload --host 0.0.0.0 --port 8000` |
| 3 | Abrir `frontend/index.html` **ou** `python3 -m http.server` dentro de `frontend` |
| 4 | Enviar `.txt` e clicar em **Autenticar** |

Se algo falhar, confira se a API responde em `/health` e se `API_BASE` no `app.js` é exatamente a URL do backend (sem barra no final).
