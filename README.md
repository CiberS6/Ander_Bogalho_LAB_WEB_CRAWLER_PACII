# Web Crawler Ético - Laboratório

Um crawler web simples, educativo e ético desenvolvido em Python para fins de estudo.

## Descrição

Este programa navega por páginas web a partir de um URL inicial, extrai o título e todos os links de cada página, respeitando boas práticas de crawling (robots.txt, delay entre pedidos e identificação clara).

## Requisitos

- Python 3.8 ou superior
- Bibliotecas:
  - requests
  - beautifulsoup4

## Instalação

1. Copie os ficheiros para uma pasta.

2. Abra o terminal na pasta do projeto e instale as dependências:

   pip install requests beautifulsoup4

## Como Executar

1. Execute o ficheiro principal:

   python crawler.py

2. Siga as instruções no terminal:
   - Insira o URL inicial (ex: https://example.com)
   - Defina o número máximo de páginas a visitar

## Estrutura do Projeto

/
├── crawler.py                 # Ficheiro principal
├── README.md                  # Este ficheiro
└── crawler_nomedodominio/      # Pasta criada automaticamente
    └── resultados_crawler.json   # Resultados guardados em JSON

## Explicação das Funções

### can_fetch_url(url, user_agent)

- Verifica se o site permite o acesso através do ficheiro robots.txt.
- Retorna True se pode aceder, False se estiver bloqueado.

### crawler(url_inicial, max_paginas=20)

- Função principal do programa.
- Responsabilidades:
  - Gera a fila de URLs a visitar
  - Controla o limite de páginas
  - Realiza os pedidos HTTP
  - Extrai o título e os links
  - Respeita o delay entre pedidos
  - Guarda os resultados em JSON

Parâmetros:
- url_inicial: URL por onde o crawler começa
- max_paginas: Número máximo de páginas a visitar (padrão = 20)

## Formato da Saída (JSON)

[
  {
    "url": "https://example.com",
    "titulo": "Example Domain",
    "links": [
      "https://www.iana.org/domains/example"
    ]
  }
]

## Boas Práticas Implementadas

- Respeito ao robots.txt
- User-Agent identificável
- Delay entre pedidos
- Evita visitar a mesma página várias vezes
- Timeout nos pedidos

## Avisos Importantes

- Utilize apenas em sites que permitam crawling.
- Não utilize para fins comerciais ou para sobrecarregar servidores.
- Respeite sempre as regras de cada website.

Desenvolvido para fins educativos.