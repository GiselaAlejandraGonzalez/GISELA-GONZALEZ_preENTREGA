from utils.helpers import login 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login(driver):
    login(driver,"standard_user","secret_sauce")

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    #validar existencia de elementos importantes de la interfaz
def test_elementos_interfaz(driver):
    login(driver,"standard_user","secret_sauce")    
    wait = WebDriverWait(driver, 10)

    # Validar que el logo de Sauce Labs esté presente
    logo = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "app_logo")))
    assert logo.is_displayed()  
    
    # Validar que el menú de navegación esté presente
    menu_button = wait.until(
    EC.presence_of_element_located((By.ID, "react-burger-menu-btn")))

    assert menu_button.is_displayed()


def test_catalogo_productos(driver):
    login(driver,"standard_user","secret_sauce")

    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    products = driver.find_elements(By.CSS_SELECTOR, "[data-test^='inventory-item']")
    assert len(products) > 0
    nombre=products[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Sauce Labs Backpack" in nombre
 
def test_agregar_producto_al_carrito(driver):
    login(driver,"standard_user","secret_sauce")
    wait = WebDriverWait(driver, 10)
    
    # Agregar el primer producto al carrito
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Add to cart')]"))).click()
    
    nombre_producto =driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    # Verificar que el producto se haya agregado al carrito
    cart_count = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
    assert cart_count == "1"

    # Hacer clic en el ícono del carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    # Verificar que el producto agregado esté presente en el carrito
    cart_item_name = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item_name"))).text
    assert nombre_producto in cart_item_name  
    


   
    
    








    
  