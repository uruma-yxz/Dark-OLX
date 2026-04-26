from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

from Model.ConsultaModel import ConsultaModel

class SeleniumBot:
    def __init__(self):
        self.__bot = self.__createChrome()
        self.__limit = 5
        self.__product = []

    def __createChrome(self):
        op = Options()
        op.add_experimental_option('detach',True)
        op.add_argument("--log-level=3")
        # op.add_argument("headless=new")
        return webdriver.Chrome(options=op)
    
    def __getProducts(self):
        try:
            for n in range(1,self.__limit + 1):
                texto = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[11]/section[{n}]/div[1]/div[1]/a/h2')
                valor = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[11]/section[{n}]/div[1]/div[2]/h3')
                link = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[11]/section[{n}]/div[1]/div[1]/a')
                imagem = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[11]/section[{n}]/div[2]/div/picture/img').get_property("src")
                self.dici = {'titulo':texto.text,'valor':valor.text,'link':link.get_property('href'),'imagem':imagem}
                self.__product.append(self.dici)
        except:
            for n in range(1,self.__limit + 1):
                texto = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[10]/section[{n}]/div[1]/div[1]/a/h2')
                valor = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[10]/section[{n}]/div[1]/div[2]/h3')
                link = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[10]/section[{n}]/div[1]/div[1]/a')
                imagem = self.__bot.find_element(By.XPATH,f'//*[@id="main-content"]/div[10]/section[{n}]/div[2]/div/picture/img').get_property("src")
                self.dici = {'titulo':texto.text,'valor':valor.text,'link':link.get_property('href'),'imagem':imagem}
                self.__product.append(self.dici)


    def execute(self, text:str, state:str) -> ConsultaModel:
        state = state.strip().lower()

        self.__product = []
        search = text.replace(" ","%20").lower()
        urlSite = f"https://www.olx.com.br/estado-{state}?q={search}"

        self.__bot.get(urlSite)
        self.__getProducts()
        self.__bot.quit()
        return self.__product 