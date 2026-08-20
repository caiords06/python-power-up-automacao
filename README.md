# Python Power Up — Automação de Cadastro

Projeto educacional em Python para automatizar o cadastro de produtos em uma página web utilizando **PyAutoGUI** e **Pandas**.

> Este repositório foi organizado a partir de um exercício de estudo do Python Power Up / Hashtag Treinamentos. A estrutura e as melhorias de organização aqui presentes têm finalidade educacional e de portfólio.

## Funcionalidades

- abertura automática do Google Chrome;
- acesso à página de login;
- preenchimento de credenciais por variáveis de ambiente;
- leitura e validação da base `CSV` com Pandas;
- cadastro sequencial de produtos com PyAutoGUI;
- modo `--dry-run` para validar os dados sem controlar mouse e teclado;
- utilitário para descobrir as coordenadas do cursor;
- workflow simples do GitHub Actions para verificar a sintaxe dos arquivos Python.

## Estrutura

```text
.
├── .github/
│   └── workflows/
│       └── python-check.yml
├── app/
│   ├── __init__.py
│   ├── automation.py
│   └── config.py
├── data/
│   └── produtos.csv
├── tools/
│   └── cursor_position.py
├── .editorconfig
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Requisitos

- Python 3.10 ou superior;
- Google Chrome instalado;
- ambiente desktop com interface gráfica;
- Windows recomendado, pois o script abre o menu Iniciar com a tecla `Win`.

## Instalação

Clone o repositório e entre na pasta:

```bash
git clone URL_DO_SEU_REPOSITORIO.git
cd python-power-up-automacao
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração

Copie `.env.example` para `.env` e informe suas credenciais locais:

```powershell
Copy-Item .env.example .env
```

Edite o `.env`:

```env
PYTHON_POWERUP_EMAIL=seu_email@exemplo.com
PYTHON_POWERUP_PASSWORD=sua_senha
```

O arquivo `.env` está no `.gitignore`, portanto não deve ser enviado ao GitHub.

### Ajustar coordenadas

As posições dos campos variam conforme resolução, escala do Windows e monitor utilizado. Para descobrir uma coordenada:

```bash
python tools/cursor_position.py
```

Posicione o cursor sobre o elemento desejado antes do fim da contagem e atualize os valores correspondentes no `.env`.

## Uso

Primeiro valide a base sem executar automação gráfica:

```bash
python main.py --dry-run
```

Depois execute a automação:

```bash
python main.py
```

### Segurança do PyAutoGUI

O `FAILSAFE` está habilitado. Em caso de comportamento inesperado, mova rapidamente o cursor para um dos cantos da tela para interromper a automação.

## Limitações conhecidas

A automação ainda depende de coordenadas fixas da interface. Alterações de resolução, zoom, layout da página ou posição da janela podem exigir nova calibração. Em uma evolução futura, seletores de navegador com Selenium ou Playwright podem tornar o processo mais robusto.

## Publicando no GitHub

Depois de criar um repositório vazio no GitHub, execute na pasta do projeto:

```bash
git init
git add .
git commit -m "feat: organiza projeto de automação"
git branch -M main
git remote add origin URL_DO_SEU_REPOSITORIO.git
git push -u origin main
```

## Aviso

Use a automação apenas em sistemas e contas nos quais você tenha autorização. Revise os dados antes de executar cadastros em massa.
