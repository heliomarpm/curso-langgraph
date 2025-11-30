# Curso LangChain e LangGraph

_por_: [Otávio Miranda](https://www.otaviomiranda.com.br)

Este repositório acompanha a playlist no YouTube sobre [**LangChain** e
**LangGraph**](https://www.youtube.com/playlist?list=PLbIBj8vQhvm09IqqLYIwLF5dGrcbJzFZc).

O **foco principal é o vídeo**. \
Aqui você encontra apenas o **material de
apoio**: exemplos de código e explicações em texto que complementam o conteúdo
mostrado nas aulas.

---

## Estrutura do repositório

```sh
.
├── docs/               # Textos de apoio (um por aula)
│   ├── 001-*.md
│   ├── 002-*.md
│   └── ...
├── src/examples/       # Exemplos de código (um por aula)
│   ├── ex001/
│   ├── ex002/
│   └── ...
├── pyproject.toml      # Dependências (uv)
└── uv.lock
```

- Os arquivos em `docs/` seguem a numeração das aulas.
- Os diretórios em `src/examples/` seguem a mesma numeração, cada um com os
  códigos usados em aula.
- Assim, fica fácil relacionar **vídeo -> doc -> exemplo de código**.

---

## Comandos básicos

- `pip install -r requirements.txt` para instalar as dependências
- `uv init nome_projeto` para criar/configurar um novo projeto
- `uv init` para configurar um projeto existente
- `uv add langgraph[ollama,openai,google-genai] -U` para adicionar o pacote `langgraph` com as dependências `ollama`, `openai` e `google-genai`
- `uv remove nome_pacote` para remover um pacote
- `uv run app.py` para executar o código python
- `uv run --env-file='.env' app.py` para executar o código python com as variáveis de ambiente carregadas do arquivo `.env`
- `uvx ruff check .` para verificar o código com o `ruff`
- `uvx ruff format .` para formatar o código com o `ruff`
- `uvx black .` para formatar o código com o `black`
- `uvx mypy .` para verificar o código com o `mypy`
- `uvx pytest .` para rodar os testes com o `pytest`
- `uvx pytest --cov` para rodar os testes com o `pytest` e gerar o relatório de cobertura com o `pytest-cov`
- `uvx pytest --cov --cov-report=html` para rodar os testes com o `pytest` e gerar o relatório de cobertura com o `pytest-cov` no formato HTML
- `uvx pytest --cov --cov-report=xml` para rodar os testes com o `pytest` e gerar o relatório de cobertura com o `pytest-cov` no formato XML
- `uvx pytest --cov --cov-report=term-missing` para rodar os testes com o `pytest` e gerar o relatório de cobertura com o `pytest-cov` mostrando apenas os faltantes
- `uvx pytest --cov --cov-report=html --cov-report=term-missing` para rodar os testes com o `pytest` e gerar o relatório de cobertura com o `pytest-cov` mostrando apenas os faltantes no formato HTML

---

## Aulas disponíveis

_(esta lista será atualizada conforme novas aulas forem publicadas - quando/se
eu lembrar disso)_

<details>
<summary>Aulas</summary>

- **001**: [LangChain vs LangGraph e chat simples com LangChain](./docs/001-langchain-vs-langgraph.md)

</details>
