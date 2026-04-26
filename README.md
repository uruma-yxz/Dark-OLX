# Dark OLX 😈

<p align="center">
<img width="300" height="250" alt="imagem" src="https://github.com/user-attachments/assets/78a5d9e5-1845-4549-9f7d-8430987116de" />
</p>

---

## Descrição

O Dark OLX é um bot automatizado para a OLX. Você passa um produto e o estado da sua cidade onde deseja procurar, e ele retorna os preços, nomes e fotos dos produtos encontrados. Se você encontrar um produto interessante, pode ir ao site para ver melhor, com um botão para redirecionamento direto.

Este bot serve para usuários que não querem ficar abrindo vários sites, oferecendo uma experiência nova, rápida e fácil de usar com nosso bot de automação.

**Tecnologia do Bot:** Selenium Web


## 📊 Arquitetura

O projeto está estruturado da seguinte forma:

```
Dark OLX/
├── src/
│   ├── main.py
│   ├── Bot/
│   │   ├── IBot.py
│   │   ├── PlayBot.py
│   │   └── SeleniumBot.py
│   ├── Full/
│   └── Model/
│       ├── ConsultaModel.py
│       └── ProductModel.py
```

- `src/main.py`: Arquivo principal que contém a interface gráfica usando CustomTkinter. Gerencia a entrada do usuário e exibe os resultados dos produtos.
- `Bot/`: Diretório contendo as implementações dos bots de scraping.
  - `IBot.py`: Interface abstrata que define o contrato para os bots.
  - `SeleniumBot.py`: Implementação concreta do bot usando Selenium para navegar e extrair dados da OLX.
  - `PlayBot.py`: Implementação usando Playwright (atualmente não integrada ao fluxo principal).
- `Model/`: Diretório com os modelos de dados.
  - `ConsultaModel.py`: Modelo para representar uma consulta de busca (chave de busca e estado).
  - `ProductModel.py`: Modelo para representar um produto (nome, URL, imagem, preço).

## Requisitos

Para executar o projeto, você precisa das seguintes bibliotecas Python:

- `requests`: Para fazer requisições HTTP e baixar imagens.
- `customtkinter`: Para a interface gráfica moderna.
- `Pillow`: Para processamento de imagens.
- `selenium`: Para automação do navegador web.
- `playwright`: Para automação alternativa do navegador (opcional, usado em PlayBot.py).

### Instalação das Dependências

1. Certifique-se de ter o Python instalado (versão 3.8 ou superior).
2. Instale as bibliotecas usando pip:

   ```
   pip install requests customtkinter Pillow seleniuma playwright
   ```

3. Para Selenium, você também precisa do ChromeDriver. Instale o Google Chrome e o ChromeDriver compatível, ou use o WebDriver Manager.

   Para instalar o ChromeDriver automaticamente:

   ```
   pip install webdriver-manager
   ```

   E adicione ao código se necessário.

4. Para Playwright, instale os navegadores:

   ```
   playwright install
   ```

## Instalação e Execução

1. Clone o repositório:

   ```
   git clone https://github.com/uruma-yxz/Dark-OLX.git
   cd dark-olx
   ```

2. Instale as dependências conforme descrito acima.

3. Execute o aplicativo:

   ```
   python src/main.py
   ```

## Uso

1. Abra o aplicativo.
2. Digite o nome do produto no campo "Produto...".
3. Digite a sigla do estado (UF) no campo "UF" (ex: SP para São Paulo).
4. Clique em "Buscar".
5. Os resultados aparecerão com título, preço, imagem e botão para abrir o anúncio no site da OLX.

## Contribuição

Sinta-se à vontade para contribuir com melhorias, correções de bugs ou novas funcionalidades. Abra uma issue ou envie um pull request.

### CRIADOR = uruma-yxz
