from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

options = Options()
options.use_chromium = True

service = Service()  # Edge detecta automáticamente el WebDriver local

browser = webdriver.Edge(service=service, options=options)

browser.get("http://localhost:8000")

assert "Congratulations" in browser.title
print("OK")
