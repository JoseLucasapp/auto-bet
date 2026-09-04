import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from options import set_chrome_options
from selenium.webdriver.support.ui import Select

import pyautogui


class App:
    def __init__(self, base_url):
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(
                service=service, options=set_chrome_options())
            self.driver.get(base_url)
            self.action = ActionChains(self.driver)
            print("Navegador iniciado com sucesso!")
        except Exception as e:
            print(f"Erro ao iniciar o navegador: {e}")
            raise

    def get_code(self):
        try:
            time.sleep(5)
            code = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "/html/body/ngb-modal-window/div/div/app-pre-aposta-modal/div[2]/div/span"))
            )
            print(f"Código: {code.text}")
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'code': {e}")

    def end(self):
        try:
            select_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "/html/body/app-root/div/app-main-layout/app-loteria-layout/div/main/app-seninha/div/div/div/section/div/div[4]/form/div[2]/button"))
            )
            self.action.move_to_element(
                select_element).click().perform()
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'btn-finalizar': {e}")

    def put_the_player_name(self, player_name):
        try:
            select_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.NAME, "apostador"))
            )

            self.action.move_to_element(
                select_element).click().send_keys(player_name).perform()
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'player-name': {e}")

    def end_the_bet(self):
        try:
            button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "/html/body/app-root/div[1]/app-main-layout/app-loteria-layout/div/main/app-seninha/div/div/div/div/div/div[3]/div/form/div/div[4]/button"))
            )
            button.click()
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'btn-incluir-palpite': {e}")

    def bet_value(self, value="10"):
        try:
            select_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "/html/body/app-root/div[1]/app-main-layout/app-loteria-layout/div/main/app-seninha/div/div/div/div/div/div[3]/div/form/div/div[3]/div/input"))
            )

            self.action.move_to_element(
                select_element).click().send_keys(value).perform()
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'bet-value': {e}")

    def bet(self, palpite=None):
        palpite = palpite or []
        try:
            for number in palpite:
                button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(
                        (By.XPATH, f"/html/body/app-root/div[1]/app-main-layout/app-loteria-layout/div/main/app-seninha/div/div/div/div/div/div[2]/div/div[{number}]"))
                )
                button.click()
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'btn-incluir-palpite': {e}")

    def draw_date(self, date="1: Object"):
        try:

            select_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, "/html/body/app-root/div[1]/app-main-layout/app-loteria-layout/div/main/app-seninha/div/div/div/div/div/div[3]/div/form/div/div[2]/select"))
            )
            select = Select(select_element)
            select.select_by_value(date)

        except Exception as e:
            print(f"Erro ao encontrar o elemento 'draw-date': {e}")

    def amount_of_numbers(self, option="40"):
        try:
            quantidade = int(option)
            if quantidade < 10 or quantidade > 40:
                raise ValueError(
                    f"quantidade de dezenas invalida: {quantidade} (esperado: 10 a 40)"
                )

            if option != "10":
                select_element = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located(
                        (By.NAME, "qtdNumeros"))
                )
                # 13 opções 10 até 40
                select = Select(select_element)
                select.select_by_value(option)

        except Exception as e:
            print(f"Erro ao encontrar o elemento 'amount-of-numbers': {e}")
            raise

    def start(self):
        try:
            time.sleep(1)
            self.driver.find_element(By.ID, "seninha").click()

            # quininha
            time.sleep(2)
        except Exception as e:
            print(f"Erro ao clicar no elemento: {e}")
            self.driver.quit()

    def wait_for_loading(self, timeout=10):
        print("Aguardando carregamento...")
        try:
            time.sleep(4)
            WebDriverWait(self.driver, timeout=timeout).until(
                EC.invisibility_of_element_located(
                    (By.CLASS_NAME, "loading-app"))
            )
            print(f"Encontrado")
            pyautogui.click(5, 150)
        except Exception as e:
            print(f"Erro ao encontrar o elemento 'loading-app': {e}")
            self.driver.quit()
