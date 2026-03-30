# Autenticador Digital

Trabalho acadêmico da disciplina **Estrutura de Dados** do curso de **Inteligência Artificial** da **Universidade de Fortaleza (Unifor)**.

---

## Ideia do projeto

O **Autenticador Digital** processa um arquivo de texto (`.txt`) **linha a linha** e produz, para cada linha, um código **SHA-1** derivado de uma árvore **AVL** construída a partir das palavras daquela linha.

Fluxo conceitual:

1. **Tokenização** — separar a linha em palavras (por espaços).
2. **Lista dinâmica** — armazenar os tokens em lista encadeada.
3. **Percurso reverso** — percorrer a lista **do fim ao início** e inserir cada palavra em uma **árvore AVL** (comparação **case-insensitive**, **sem duplicatas**).
4. **Pilha** — após montar a AVL da linha, **empilhar** a árvore.
5. Ao terminar todas as linhas, **desempilhar** cada árvore e calcular o **hash SHA-1** em **pós-ordem** (filhos antes do pai): folhas recebem `sha1(palavra)`; nós internos combinam os hashes dos filhos com `sha1(palavra)` conforme a especificação implementada.
6. O **hash da raiz** de cada árvore é o “código” da linha correspondente.

O repositório inclui **backend** em Python (FastAPI), **frontend** estático (upload e exibição dos hashes) e o arquivo [`PASSO_A_PASSO.md`](PASSO_A_PASSO.md) com instruções detalhadas de instalação e uso.

---

## Estrutura do repositório

```
backend/          # FastAPI, lista encadeada, AVL, pilha, orquestrador
frontend/         # Interface web (HTML, CSS, JS)
sample_text.txt   # Texto de exemplo (várias linhas)
PASSO_A_PASSO.md  # Guia passo a passo para rodar o projeto
```

---

## Integrantes do grupo

| Nome |
|------|
| Ramon Barros Cruz |
| Letícia Edla Gondim da Silva |
| Ana Flávia Mauricio Araújo |
| Pedro Henrique Moraes Santos |
| Yarlon Rick Rodrigues Nascimento |
| Silas Rodrigues de Sousa |

---

## Assinatura / responsável pela documentação

**Pedro Moraes**

---

## Como usar

Consulte o arquivo **[`PASSO_A_PASSO.md`](PASSO_A_PASSO.md)** para configurar o ambiente virtual, subir a API (`uvicorn`), abrir o frontend e testar com `curl` ou linha de comando.

---

## Licença e uso

Projeto desenvolvido para fins educacionais no âmbito da disciplina de Estrutura de Dados (Unifor).
