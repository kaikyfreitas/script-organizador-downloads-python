# Script Organizador de Downloads com Python

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)

Um script de automação que organiza a pasta de Downloads (ou qualquer outro diretório) movendo os arquivos para subpastas específicas com base em suas extensões.

## ⚠️ Aviso de Segurança

Este script **MOVE ARQUIVOS REAIS** no seu sistema. Ele é configurado por padrão para operar na sua pasta de Downloads. Antes de executar, é **altamente recomendado** fazer um backup ou testar o script em uma pasta separada com arquivos de exemplo. Para testar, altere a variável `DIRETORIO_ALVO` no topo do script `organizer.py`.

## ✨ Features

-   **Organização Automática:** Classifica arquivos `.jpg`, `.pdf`, `.zip`, `.exe`, etc., em pastas como `Imagens`, `Documentos_PDF`, `Arquivos_Compactados`, `Instaladores`.
-   **Criação de Pastas:** Cria as subpastas necessárias automaticamente se elas não existirem.
-   **Pasta "Outros":** Arquivos com extensões não mapeadas são movidos para uma pasta "Outros", mantendo o diretório principal limpo.
-   **Facilmente Customizável:** A lógica de organização é baseada em um dicionário Python (`MAPEAMENTO_PASTAS`), que pode ser facilmente editado para adicionar novas regras.
-   **Uso de `pathlib`:** Utiliza a biblioteca moderna `pathlib` para uma manipulação de caminhos de arquivo segura e independente de sistema operacional.

## 📦 Instalação e Configuração

1.  **Clone o repositório e configure o ambiente:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd script-organizador-downloads-python
    python -m venv venv
    .\venv\Scripts\Activate
    ```

2.  Este script não requer a instalação de pacotes externos, pois utiliza apenas a biblioteca padrão do Python.

3.  **(Opcional) Para Testar com Segurança:**
    -   Altere a linha `DIRETORIO_ALVO = Path.home() / "Downloads"` no arquivo `organizer.py` para o caminho de uma pasta de teste. Exemplo: `DIRETORIO_ALVO = Path("C:/Users/Kaiky/Desktop/pasta_de_teste")`.

## ▶️ Como Executar

Com o ambiente virtual ativo, execute o script:

```bash
python organizer.py