import requests
from bs4 import BeautifulSoup
import re 

URL = "https://programathor.com.br/jobs?page=1&search=python"

print(f"Buscando vagas de Python em: {URL}\n")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
}
try:
    response = requests.get(URL, headers=headers)
    response.raise_for_status() 

    soup = BeautifulSoup(response.text, 'html.parser')

    vagas = soup.find_all('div', class_='cell-list')

    if not vagas:
        print("Nenhuma vaga encontrada com esse critério.")
    else:
        print(f"--- {len(vagas)} VAGAS ENCONTRADAS ---\n")

        for vaga in vagas:
            
            titulo_el = vaga.find('h3', class_='text-gray-dark')
            
            empresa_el = vaga.find('span', class_='font-weight-bold')

            tags_els = vaga.find_all('span', class_='cell-tag')

            if titulo_el:

                titulo = titulo_el.text.strip()
                
                titulo = re.sub(r'(Remoto|Híbrido|Presencial)', '', titulo, flags=re.IGNORECASE).strip()

                empresa = empresa_el.text.strip() if empresa_el else "Empresa não informada"
            
                habilidades = [tag.text.strip() for tag in tags_els]

                print(f"✅ Título: {titulo}")
                print(f"   Empresa: {empresa}")
                print(f"   Habilidades: {', '.join(habilidades)}")
                print("-" * 30) 

except requests.exceptions.RequestException as e:
    print(f"Erro ao acessar a página: {e}")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")