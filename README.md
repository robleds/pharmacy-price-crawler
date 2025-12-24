# Pharmacy Price Crawler

Sistema de web scraping para coleta de preços de medicamentos em farmácias brasileiras

## 📋 Sobre o Projeto

Sistema de crawlers desenvolvido com Scrapy para minerar preços e informações de medicamentos de diversas farmácias brasileiras online. O projeto coleta dados de preços, disponibilidade e informações de produtos de múltiplas fontes.

## 🛠️ Tecnologias Utilizadas

- **Python** - Linguagem de programação
- **Scrapy** - Framework de web scraping
- **SQLite** - Banco de dados para armazenamento local
- **SQLAlchemy** - ORM para Python

## 🚀 Como Configurar

### Pré-requisitos

- Python 2.7 ou Python 3.4+
- pip

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/robleds/pharmacy-price-crawler.git
cd pharmacy-price-crawler
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🏃 Como Executar

### Executar um crawler específico

```bash
scrapy crawl <nome_do_spider>
```

### Farmácias Suportadas

- Drogasil
- Venancio
- Onofre
- Pacheco
- Ultrafarma
- Farmadelivery
- Consulta Remédios

### Exemplo

```bash
scrapy crawl drogasil
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📌 Status do Projeto

Este projeto está arquivado e é mantido apenas para fins de portfólio. Não há suporte ativo ou atualizações planejadas.

