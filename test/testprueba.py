import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),".." )))
from selenium.webdriver.common.by import By
from utils.helpers import login_saucedemo , get_driver

@pytest.fixture
def driver():
    #configuracion para consultar a selenium web driver
    driver=get_driver()
    yield driver
    driver.quit()

def test_login(driver):
    login_saucedemo(driver)
    assert "/inventory.html" in driver.current_url
    titulo= driver.find_element(By.CSS_SELECTOR , "div.header_secondary_container title").text
    assert titulo =="Products"
    
    #logeo de usuario con username y password

    #click al boton de login

    #redirija a la pagina de inventario

    #verificar el titulo de la pagina


def test_catalogo(driver):
    login_saucedemo (driver)
    products =driver.find_element(By.CLASS_NAME,"inventory item")
    assert len(products)>0
    #logeo de usuario con username y  password
    #click al boton de login

    #podemos verificar el titulo pero del html
    #comprobar si existen productos en las paginas visibles (len())
    #   

def test_carrito(driver):

    login_saucedemo (driver)
    products =driver.find_element(By.CLASS_NAME,"inventory item")
    total_products =len (products)

    products[0].find_elements()

    #logeo de usuario con username y  password
    #click al boton de login
    #llevarme a la pagina de carrito de compras
    #incremento de carrito al agregar un producto

    #comprobar que el carrito aparezca el producto seleccionado

