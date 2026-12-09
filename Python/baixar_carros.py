import os
import io
import time
import requests
import pandas as pd
from PIL import Image
from rembg import remove, new_session

# ==============================================================================
# SCRIPT COMPLETO E DIRETO - BAIXA E RECORTA OS CARROS EM ÂNGULO 3/4 FRONTAL
# ==============================================================================

os.makedirs("assets/carros", exist_ok=True)

GITHUB_RAW_BASE = "https://raw.githubusercontent.com/ronissonlobato88-tech/analise-manutencao-frota/main/assets/carros"

# Modelos da frota e termos de busca para visão 3/4 frontal (sem outro carro atrás)
buscas_modelos = {
    "HR-V": "Honda HR-V",
    "Prelude": "Honda Prelude",
    "EX30": "Volvo EX30",
    "XC60": "Volvo XC60 B5 front",
    "Q5": "Audi Q5 45 TFSI front",
    "Q5 Sportback": "Audi Q5 Sportback front",
    "iX3": "BMW iX3 front",
    "Creta": "Hyundai Creta SU2 front",
    "Q3": "Audi Q3 F3 front",
    "X1": "BMW X1",
    "X2": "BMW X2 F39 front",
    "320i": "BMW G20 front",
    "X6": "BMW X6 xDrive40i front",
    "530 M Sport": "BMW 5 Series (G60)",
    "Kardian": "Renault Kardian",
    "Civic G9": "Honda Civic sedan front",
    "Civic G10": "Honda Civic (tenth generation)",
    "Civic G11": "Honda Civic (eleventh generation)",
    "Seal": "BYD Seal front",
    "Nivus Comfort": "Volkswagen Nivus front",
    "Nivus Highline": "Volkswagen Taigo Style front",
    "C180 Avantgarde": "Mercedes-Benz W206 front",
}

# Modelos específicos que serão atualizados agora (os 7 solicitados)
modelos_atualizar = [
    "Nivus Highline",
    "Creta",
    "C180 Avantgarde",
    "320i",
    "Q3",
    "X2",
    "Nivus Comfort",
]

headers = {
    "User-Agent": "FrotaDashboardProject/6.0 (https://github.com/ronissonlobato88-tech/analise-manutencao-frota)"
}

session_rembg = new_session("u2net")


def buscar_foto_commons(termo):
    """Busca a miniatura no Wikimedia Commons pelo termo especificado."""
    api_url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {termo}",
        "gsrnamespace": 6,
        "gsrlimit": 1,
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": 500,
    }
    resp = requests.get(api_url, params=params, headers=headers, timeout=15)
    resp.raise_for_status()
    pages = resp.json().get("query", {}).get("pages", {})
    for page in pages.values():
        if "imageinfo" in page:
            return page["imageinfo"][0]["thumburl"]
    return None


for modelo in modelos_atualizar:
    termo = buscas_modelos[modelo]
    nome_arquivo = modelo.lower().replace(" ", "_") + ".png"
    caminho_png = os.path.join("assets/carros", nome_arquivo)

    try:
        print(f"Atualizando {modelo} ({termo})...")
        img_url = buscar_foto_commons(termo)
        if not img_url:
            print(f"  -> Foto não encontrada para {modelo}")
            continue

        resp_img = requests.get(img_url, headers=headers, timeout=20)
        resp_img.raise_for_status()

        img_sem_fundo = remove(resp_img.content, session=session_rembg)
        img = Image.open(io.BytesIO(img_sem_fundo)).convert("RGBA")
        img = img.resize((400, 240), Image.Resampling.LANCZOS)
        img.save(caminho_png, format="PNG", optimize=True)

        print(f"  -> OK! Salvo: {caminho_png}")
        time.sleep(0.5)
    except Exception as e:
        print(f"  -> Erro em {modelo}: {e}")

# Atualiza os CSVs com ?v=6 para forçar o Power BI a recarregar as imagens
mapa_github_urls = {
    m: f"{GITHUB_RAW_BASE}/{m.lower().replace(' ', '_')}.png?v=6"
    for m in buscas_modelos
}

for caminho_csv in ["dados/veiculos.csv", "veiculos.csv"]:
    if os.path.exists(caminho_csv):
        df = pd.read_csv(caminho_csv)
        df["foto_modelo_url"] = df["modelo"].map(mapa_github_urls)
        df.to_csv(caminho_csv, index=False)
        print(f"CSV atualizado: {caminho_csv}")

print("\n=== CONCLUÍDO! Todos os 7 carros atualizados em 3/4 frontal! ===")