from pathlib import Path
import shutil
import logging

# --- Configuração ---
# Define o caminho para a pasta de Downloads do usuário atual
# Path.home() pega o diretório home (ex: C:/Users/Kaiky)
DIRETORIO_ALVO = Path.home() / "Downloads"

# Mapeamento de extensões para pastas
MAPEAMENTO_PASTAS = {
    # Imagens
    ".jpg": "Imagens", ".jpeg": "Imagens", ".png": "Imagens", ".gif": "Imagens",
    ".webp": "Imagens", ".bmp": "Imagens", ".svg": "Imagens",
    # Vídeos
    ".mp4": "Videos", ".mov": "Videos", ".avi": "Videos", ".mkv": "Videos",
    # Documentos
    ".pdf": "Documentos_PDF", ".docx": "Documentos_Word", ".xlsx": "Documentos_Excel",
    ".pptx": "Apresentacoes", ".txt": "Textos",
    # Áudio
    ".mp3": "Musicas", ".wav": "Audios", ".flac": "Audios",
    # Arquivos Compactados
    ".zip": "Arquivos_Compactados", ".rar": "Arquivos_Compactados", ".7z": "Arquivos_Compactados",
    # Instaladores
    ".exe": "Instaladores", ".msi": "Instaladores",
}

PASTA_OUTROS = "Outros"

# Configuração do logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def organizar_downloads():
    """
    Função principal para organizar os arquivos no diretório alvo.
    """
    logging.info(f"Iniciando organização do diretório: {DIRETORIO_ALVO}")

    # Itera sobre todos os arquivos e pastas no diretório alvo
    for item in DIRETORIO_ALVO.iterdir():
        # Pula se for um diretório
        if item.is_dir():
            continue

        # Pega a extensão do arquivo em minúsculas (ex: '.pdf')
        extensao = item.suffix.lower()

        # Define a pasta de destino com base na extensão
        # Se a extensão não estiver no mapa, usa a pasta "Outros"
        nome_pasta_destino = MAPEAMENTO_PASTAS.get(extensao, PASTA_OUTROS)
        pasta_destino = DIRETORIO_ALVO / nome_pasta_destino

        # Cria a pasta de destino se ela não existir
        pasta_destino.mkdir(exist_ok=True)

        # Move o arquivo para a pasta de destino
        try:
            shutil.move(str(item), str(pasta_destino))
            logging.info(f"Movido: '{item.name}' -> '{nome_pasta_destino}/'")
        except Exception as e:
            logging.error(f"Erro ao mover '{item.name}': {e}")

    logging.info("Organização concluída!")

if __name__ == "__main__":
    organizar_downloads()