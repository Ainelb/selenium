from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.mig.kz/")

time.sleep(5)

currencies = driver.find_elements(By.CLASS_NAME, "currency")
buy_prices = driver.find_elements(By.CLASS_NAME, "buy")
sell_prices = driver.find_elements(By.CLASS_NAME, "sell")

for i in range(len(currencies)):
    name = currencies[i].text
    buy = buy_prices[i].text
    sell = sell_prices[i].text

    print(name, "| Покупка:", buy, "| Продажа:", sell)

driver.quit()