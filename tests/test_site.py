import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
driver.implicitly_wait(5)
time.sleep(2)

# Acessando o site e realizando o login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
assert driver.find_element(By.XPATH, "//*[@data-test='title']").is_displayed()
time.sleep(2)

# Colocando produtos no carrinho
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.XPATH, "//*[@data-test='shopping-cart-link']").click()
assert driver.find_element(By.XPATH, "//*[@class='inventory_item_name' and text()='Sauce Labs Backpack']").is_displayed()
print("Itens adicionados ao carrinho")
time.sleep(2)

# Voltando para a página de produtos e selecionando um novo produto para o carrinho
driver.find_element(By.ID, "continue-shopping").click()
driver.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)").click()
driver.find_element(By.XPATH, "//*[@data-test='shopping-cart-link']").click()
assert driver.find_element(By.XPATH, "//*[@class='inventory_item_name' and text()='Sauce Labs Backpack']").is_displayed()
assert driver.find_element(By.XPATH, "//*[@class='inventory_item_name' and text()='Test.allTheThings() T-Shirt (Red)']").is_displayed()
print("Novos itens adicionados ao carrinho")
time.sleep(2)

# Removendo um item
driver.find_element(By.ID, "remove-test.allthethings()-t-shirt-(red)").click()
cart_badge = driver.find_element(By.XPATH, "//*[@data-test='shopping-cart-badge']")
qtd_itens = cart_badge.text
if qtd_itens == "1":
    print("Item removido com sucesso!")
else:
    print("Item não foi removido!")
time.sleep(2)

# Prosseguindo com a compra
driver.find_element(By.ID, "checkout").click()
assert driver.find_element(By.XPATH, "//*[@data-test='title']").is_displayed()
driver.find_element(By.ID, "first-name").send_keys("Cesar")
driver.find_element(By.ID, "last-name").send_keys("Henrique")
driver.find_element(By.ID, "postal-code").send_keys("53435200")
driver.find_element(By.ID, "continue").click()
time.sleep(2)

# Finalizando a compra
assert driver.find_element(By.XPATH, "//*[@data-test='title' and text()='Checkout: Overview']").is_displayed()
driver.find_element(By.ID, "finish").click()
assert driver.find_element(By.XPATH, "//*[@data-test='complete-header']").is_displayed()
print("Compra finalizada com sucesso!")
time.sleep(2)

driver.close()
driver.quit()
