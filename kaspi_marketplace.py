from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://kaspi.kz/shop/search/?text=omron%20%D1%82%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D1%8B")

time.sleep(5)

items_name = driver.find_elements(By.CLASS_NAME, "item-card__name")
prices = driver.find_elements(By.CLASS_NAME, "item-card__prices-price")

for i in range(len(items_name)):
    name = items_name[i].text
    price = prices[i].text if i < len(prices) else "Цена не найдена"

    print(name, "|", price)

driver.quit()