import requests
from bs4 import BeautifulSoup
import urllib.robotparser
from urllib.parse import urlparse, urljoin
import time
import json
import os


def can_fetch_url(url, user_agent="Ciber_S_crawler"):
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    robots_url = f"{base_url}/robots.txt"
    
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(robots_url)
    try:
        rp.read()
        return rp.can_fetch(user_agent, url)
    except:
        return True


def crawler(url_inicial, max_paginas=20):
    user_agent = "Ciber_S_crawler"
    headers = {"User-Agent": user_agent}
    
    paginas_visitadas = set()
    fila_urls = [url_inicial]
    resultados = []
    
    while fila_urls and len(paginas_visitadas) < max_paginas:
        url_atual = fila_urls.pop(0)
        
        if url_atual in paginas_visitadas:
            continue
            
        paginas_visitadas.add(url_atual)
        
        if not can_fetch_url(url_atual, user_agent):
            continue
        
        try:
            response = requests.get(url_atual, headers=headers, timeout=10)
            
            if response.status_code != 200:
                continue
                
            soup = BeautifulSoup(response.text, 'html.parser')
            
            titulo = soup.title.string.strip() if soup.title else "Sem título"
            
            links = []
            for a_tag in soup.find_all('a', href=True):
                link_completo = urljoin(url_atual, a_tag['href'])
                if link_completo.startswith(('http://', 'https://')):
                    links.append(link_completo)
                    
                    if (link_completo not in paginas_visitadas and 
                        link_completo not in fila_urls):
                        fila_urls.append(link_completo)
            
            resultados.append({
                "url": url_atual,
                "titulo": titulo,
                "links": links
            })
            
        except requests.exceptions.RequestException:
            pass
        
        time.sleep(1.5)
    
    dominio = urlparse(url_inicial).netloc or "sem_dominio"
    pasta = os.path.join(os.getcwd(), f"crawler_{dominio}")
    os.makedirs(pasta, exist_ok=True)
    
    caminho_json = os.path.join(pasta, "resultados_crawler.json")
    
    with open(caminho_json, 'w', encoding='utf-8') as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)
    
    print(f"\nCrawler finalizado! {len(resultados)} páginas visitadas.")
    print(f"Resultados guardados em: {caminho_json}")
    
    return resultados


if __name__ == "__main__":
    print("Web Crawler Ético")
    
    url = input("Insira o URL inicial (ex: https://example.com): ").strip()
    if not url.startswith("http"):
        url = "https://" + url
    
    try:
        max_p = int(input("Número máximo de páginas a visitar: "))
    except:
        max_p = 20
    
    crawler(url, max_p)