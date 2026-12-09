import random
from datetime import date, timedelta
import pandas as pd

# 1. Configuracoes
random.seed(42)

DATA_INICIAL = date(2023, 1, 1)
DATA_FINAL = date(2026, 10, 26)

QUANTIDADE_VEICULOS = 50
QUANTIDADE_MANUTENCOES = 500

# 2. Cadastro de Modelos
modelos = [
    ("Honda", "HR-V"),
    ("Honda", "Prelude"),
    ("Volvo", "EX30"),
    ("Volvo", "XC60"),
    ("Audi", "Q5"),
    ("Audi", "Q5 Sportback"),
    ("BMW", "iX3"),
    ("Hyundai", "Creta"),
    ("Audi", "Q3"),
    ("BMW", "X1"),
    ("BMW", "X2"),
    ("BMW", "320i"),
    ("BMW", "X6"),
    ("BMW", "530 M Sport"),
    ("Renault", "Kardian"),
    ("Honda", "Civic G9"),
    ("Honda", "Civic G10"),
    ("Honda", "Civic G11"),
    ("BYD", "Seal"),
    ("Volkswagen", "Nivus Comfort"),
    ("Volkswagen", "Nivus Highline"),
    ("Mercedes-Benz", "C180 Avantgarde"),
]

veiculos = []
for i in range(1, QUANTIDADE_VEICULOS + 1):
    marca, modelo = random.choice(modelos)
    ano = random.randint(2018, 2026)
    idade = max(0, 2026 - ano)
    km_base = (idade * random.randint(8000, 18000)) + random.randint(500, 12000)

    veiculos.append({
        "veiculo_id": f"V{i:03d}",
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "quilometragem_inicial": km_base,
    })

df_veiculos = pd.DataFrame(veiculos)

# 3. Tabela de Pecas e Custos
pecas_por_tipo = {
    "Preventiva": [
        ("Oleo do motor", 180, 450),
        ("Filtro de oleo", 35, 100),
        ("Filtro de ar", 50, 180),
        ("Pastilhas de freio", 180, 650),
    ],
    "Corretiva": [
        ("Bomba d'agua", 250, 1100),
        ("Alternador", 450, 1800),
        ("Sensor automotivo", 120, 750),
        ("Radiador", 400, 1600),
        ("Bateria", 350, 1200),
    ],
    "Pneus e suspensao": [
        ("Pneu", 400, 1600),
        ("Amortecedor", 300, 1100),
        ("Bieleta", 80, 300),
        ("Bucha de suspensao", 70, 350),
    ],
}

# 4. Geracao das Manutencoes
manutencoes = []
dias_no_periodo = (DATA_FINAL - DATA_INICIAL).days

for i in range(1, QUANTIDADE_MANUTENCOES + 1):
    veiculo = random.choice(veiculos)
    tipo = random.choices(
        ["Preventiva", "Corretiva", "Pneus e suspensao"], weights=[50, 30, 20], k=1
    )[0]
    peca, custo_min, custo_max = random.choice(pecas_por_tipo[tipo])

    custo_pecas = round(random.uniform(custo_min, custo_max), 2)
    horas = round(random.uniform(0.5, 8), 1)
    valor_hora = random.uniform(90, 180)
    custo_mao_obra = round(horas * valor_hora, 2)

    if tipo == "Preventiva":
        tempo_parado = round(random.uniform(1, 4), 1)
    elif tipo == "Corretiva":
        tempo_parado = round(random.uniform(3, 24), 1)
    else:
        tempo_parado = round(random.uniform(2, 10), 1)

    custo_total = round(custo_pecas + custo_mao_obra, 2)
    data_manutencao = DATA_INICIAL + timedelta(
        days=random.randint(0, dias_no_periodo)
    )
    km_atual = veiculo["quilometragem_inicial"] + random.randint(0, 60000)

    manutencoes.append({
        "manutencao_id": f"M{i:04d}",
        "veiculo_id": veiculo["veiculo_id"],
        "data": data_manutencao.isoformat(),
        "quilometragem": km_atual,
        "tipo_manutencao": tipo,
        "peca_substituida": peca,
        "custo_pecas": custo_pecas,
        "horas_mao_de_obra": horas,
        "custo_mao_de_obra": custo_mao_obra,
        "tempo_parado_horas": tempo_parado,
        "custo_total": custo_total,
    })

df_manutencoes = pd.DataFrame(manutencoes)

# 5. Exportacao dos CSVs
df_veiculos.to_csv("veiculos.csv", index=False, encoding="utf-8-sig")
df_manutencoes.to_csv("manutencoes.csv", index=False, encoding="utf-8-sig")

# 6. Validacao no Terminal
print("\n=== BASE GERADA COM SUCESSO! ===")
print(f"Total de veiculos cadastrados: {len(df_veiculos)}")
print(f"Total de manutencoes registradas: {len(df_manutencoes)}")
print(f"Custo total acumulado da frota: R$ {df_manutencoes['custo_total'].sum():,.2f}")
print("\nPrimeiros registros de manutencao:")
print(
    df_manutencoes[[
        "manutencao_id",
        "veiculo_id",
        "peca_substituida",
        "custo_total",
    ]].head()
)
# 7. Adicionando URLs de Logos das Marcas e Fotos dos Modelos

logos_marcas = {
    "Honda": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/honda.png",
    "Volvo": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/volvo.png",
    "Audi": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/audi.png",
    "BMW": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/bmw.png",
    "Hyundai": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/hyundai.png",
    "Renault": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/renault.png",
    "BYD": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/byd.png",
    "Volkswagen": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/volkswagen.png",
    "Mercedes-Benz": "https://raw.githubusercontent.com/filippofilip95/car-logos-dataset/master/logos/optimized/mercedes-benz.png",
}


# Substitua apenas este bloco fotos_modelos (linhas 157 a 180)
fotos_modelos = {
    "HR-V": "https://upload.wikimedia.org/wikipedia/commons/5/5b/2023_Honda_HR-V_Sport_AWD_in_Nordic_Forest_Pearl%2C_front_right%2C_2023-08-19.jpg",
    "Prelude": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Honda_Prelude_Concept_at_Japan_Mobility_Show_2023_%28front_quarter%29.jpg",
    "EX30": "https://upload.wikimedia.org/wikipedia/commons/1/12/Volvo_EX30_IAA_2023_1X7A0306.jpg",
    "XC60": "https://upload.wikimedia.org/wikipedia/commons/9/9e/2018_Volvo_XC60_R-Design_D5_PP_AWD_2.0_Front.jpg",
    "Q5": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Audi_Q5_FY_50_TFSI_e_Facelift_IMG_5931.jpg",
    "Q5 Sportback": "https://upload.wikimedia.org/wikipedia/commons/b/b3/Audi_Q5_Sportback_50_TFSI_e_IMG_4284.jpg",
    "iX3": "https://upload.wikimedia.org/wikipedia/commons/0/08/BMW_iX3_Facelift_IMG_5522.jpg",
    "Creta": "https://upload.wikimedia.org/wikipedia/commons/6/64/2022_Hyundai_Creta_1.5_Prime_%28Indonesia%29_front_view.jpg",
    "Q3": "https://upload.wikimedia.org/wikipedia/commons/1/1e/Audi_Q3_F3_IMG_2433.jpg",
    "X1": "https://upload.wikimedia.org/wikipedia/commons/4/45/2023_BMW_X1_xDrive23i_M_Sport_Automatic_2.0_Front.jpg",
    "X2": "https://upload.wikimedia.org/wikipedia/commons/a/a2/2024_BMW_X2_xDrive28i_in_Portimao_Blue_Metallic%2C_front_left.jpg",
    "320i": "https://upload.wikimedia.org/wikipedia/commons/9/91/BMW_G20_IMG_0167.jpg",
    "X6": "https://upload.wikimedia.org/wikipedia/commons/4/41/2020_BMW_X6_M50i_Front.jpg",
    "530 M Sport": "https://upload.wikimedia.org/wikipedia/commons/8/86/BMW_G60_530e_1X7A2443.jpg",
    "Kardian": "https://upload.wikimedia.org/wikipedia/commons/6/65/Renault_Kardian_1.0_TCe_2024_%28cropped%29.jpg",
    "Civic G9": "https://upload.wikimedia.org/wikipedia/commons/5/5d/2012_Honda_Civic_EX_--_07-11-2012.JPG",
    "Civic G10": "https://upload.wikimedia.org/wikipedia/commons/2/23/2018_Honda_Civic_SR_VTEC_1.0_Front.jpg",
    "Civic G11": "https://upload.wikimedia.org/wikipedia/commons/b/b5/2022_Honda_Civic_Sport_in_Rallye_Red%2C_Front_Left%2C_05-03-2022.jpg",
    "Seal": "https://upload.wikimedia.org/wikipedia/commons/8/8c/BYD_Seal_IAA_2023_1X7A0583.jpg",
    "Nivus Comfort": "https://upload.wikimedia.org/wikipedia/commons/2/26/Volkswagen_Nivus_Highline_200_TSI_2021_%28cropped%29.jpg",
    "Nivus Highline": "https://upload.wikimedia.org/wikipedia/commons/3/3c/2021_Volkswagen_Nivus_1.0_TSI_Highline_%28Colombia%29_front_view.png",
    "C180 Avantgarde": "https://upload.wikimedia.org/wikipedia/commons/b/be/Mercedes-Benz_W206_IMG_6380.jpg",
}
df_veiculos["logo_marca_url"] = df_veiculos["marca"].map(logos_marcas)
df_veiculos_atualizado = pd.read_csv("dados/veiculos.csv")
df_veiculos_atualizado["logo_marca_url"] = df_veiculos_atualizado["marca"].map(logos_marcas)
df_veiculos_atualizado["foto_modelo_url"] = df_veiculos_atualizado["modelo"].map(fotos_modelos)
df_veiculos_atualizado.to_csv("dados/veiculos.csv", index=False)

print("Colunas 'logo_marca_url' e 'foto_modelo_url' adicionadas com sucesso em dados/veiculos.csv!")

df_veiculos["logo_marca_url"] = df_veiculos["marca"].map(logos_marcas)
df_veiculos["foto_modelo_url"] = df_veiculos["modelo"].map(fotos_modelos)
df_veiculos.to_csv("dados/veiculos.csv", index=False, encoding="utf-8-sig")

print("\nColunas 'logo_marca_url' e 'foto_modelo_url' salvas com sucesso em veiculos.csv!")