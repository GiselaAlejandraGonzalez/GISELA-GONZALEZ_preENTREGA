# Automatización de Tests con Selenium y Pytest

## Propósito del proyecto

Este proyecto tiene como objetivo automatizar pruebas funcionales sobre la página SauceDemo utilizando Selenium WebDriver y Pytest.

Las pruebas realizadas validan:

- Inicio de sesión
- Visualización de elementos importantes de la interfaz
- Existencia de productos en el catálogo
- Agregado de productos al carrito

---

## Tecnologías utilizadas

- Python
- Selenium
- Pytest
- WebDriver Manager

---

## Instalación de dependencias

Ejecutar el siguiente comando en la terminal:

```bash
pip install 
selenium 
pytest 
webdriver-manager 
pytest-html
```

---

## Ejecución de las pruebas

Ejecutar todos los tests:

```bash
pytest -v
```

Generar reporte HTML:

```bash
pytest -v --html=reporte.html
```

---

## Usuario de prueba

Usuario: `standard_user`  
Contraseña: `secret_sauce`

---

## Autor

Gisela Gonzalez