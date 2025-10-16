import requests
from random import choice
from proxies import proxies
import random, string, json
from time import sleep
from hcaptcha_solver import hcaptcha_solver
from playwright.sync_api import sync_playwright


def rc(x):
    ''.join(random.choices(string.ascii_uppercase + string.digits, k=x))

class DiscordSpammer:
    def __init__(self, tokens) -> None:
        self.headers = [{"Authorization": token, "Content-Type": "application/json"} for token in tokens]
        self.checkHeaders()

    def sendMessage(self, channel, message):
        try:
            res = requests.post(f'https://discordapp.com/api/v9/channels/{channel}/messages', headers=choice(self.headers), json={'content': message}, proxies=choice(proxies))
            if res.status_code == 200:
                return True
            else:
                return False
        except: 
            False
    
    def checkHeaders(self):
        ress = []
        for header in self.headers:
            try:
                res = requests.get("https://discord.com/api/v8/users/@me", headers=header)
                data =  res.json()
                username = data['username']
                avatar = data.get("avatar", False)
                premium_type = data.get("premium_type", None)
                id = data['id']
                name = data['global_name']
                email = data['email']
                phone = data['phone']
                if premium_type == 0:
                    nitroType='None'
                elif premium_type == 1:
                    nitroType = 'Nitro Classic'
                elif premium_type == 2:
                    nitroType = 'Nitro'
                elif premium_type == 3:
                    nitroType = 'Nitro Basic'
                else:
                    nitroType = 'None'
                if avatar:
                    with requests.get(f"https://cdn.discordapp.com/avatars/{data['id']}/{avatar}.png", headers=header, proxies=choice(proxies)) as av:
                        if av.status_code == 200:
                            avLink = f"https://cdn.discordapp.com/avatars/{data['id']}/{avatar}.png"
                        else:
                            avLink = f"https://cdn.discordapp.com/avatars/{data['id']}/{avatar}.gif"
                else:
                    avLink = "https://support.discord.com/hc/user_images/PRywUXcqg0v5DD6s7C3LyQ.jpeg"
                ress.append(header)
            except:
                ...
        self.headers = ress

    

class DiscordClient:
    def __init__(self, proxy: dict = {}) -> None:
        self._proxy = proxy
    
    def registerAccount(self, email: tuple[str, str], name: str, username: str, password: str):
        with sync_playwright() as p:
            print("PENIS")
            browser = p.chromium.launch(headless=False)

            page = browser.new_page()
            page.set_viewport_size({"width": 1600, "height": 900})
            page.goto('https://discord.com/register')
            
            emailInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/div[1]/div/div/input')
            emailInput.hover()
            emailInput.focus()
            emailInput.type(email[0])

            nameInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/div[2]/div/div/input')
            nameInput.hover()
            nameInput.focus()
            nameInput.type(name)

            usernameInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/div[4]/div[1]/div/div/input')
            usernameInput.hover()
            usernameInput.focus()
            usernameInput.type(username)

            passwordinput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/div[5]/div/div/input')
            passwordinput.hover()
            passwordinput.focus()
            passwordinput.type(password)
            
            day = random.randint(1,31)
            dayInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/fieldset/div/div[1]')
            dayInput.hover()
            dayInput.click()
            sleep(1)
            dayin = page.locator('//*[@id="react-select-2-input"]')
            dayin.type(str(day))
            sleep(1)
            dayin.press("Enter")

            month = random.randint(1,12)
            monthInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/fieldset/div/div[1]/div/div/div/div')
            monthInput.hover()
            monthInput.click()
            sleep(1)
            monthin = page.locator('//*[@id="react-select-3-input"]')
            monthin.type(str(month))
            sleep(1)
            monthin.press("Enter")

            year = random.randint(1989, 2005)
            yearInput = page.locator('//*[@id="app-mount"]/div[2]/div[1]/div[1]/div/div/div/form/div[2]/div/fieldset/div/div[3]')
            yearInput.hover()
            yearInput.click()
            sleep(1)
            yearin = page.locator('//*[@id="react-select-4-input"]')
            yearin.type(str(year))
            sleep(1)
            yearin.press("Enter")
            input()
            









if __name__ == "__main__":
    # dc = DiscordSpammer(["NzkzMzgyODEwMjU3NTg4MjM1.GujiEQ.SMtzVgk-Vf-BT_j6J7uFxanxdX9VNj4Cb9wURk"])
    # # print(dc.sendMessage("1236715252263944303", "Пенис"))

    dc = DiscordClient({
            "server": "http://74.124.222.150:59100",
            "username": "thorehatomi8s",
            "password": "ZVAnKKJDNW"
        })
    password = "#exlossiveAutoregV1"
    dc.registerAccount(("cekcupupsik@gmail.com", "dadadadadsdaw"), "Exlossive", "exlossive", password)
    # options = webdriver.ChromeOptions()
    # options.add_experimental_option('prefs', {'intl.accept_languages': 'en,en_US'})
    # driver = webdriver.Chrome(options=options)
    # driver.get("https://accounts.hcaptcha.com/demo")
    # captcha_solver = hcaptcha_solver.Captcha_Solver(verbose=True)
    # captcha_solver.is_captcha_present(driver) 
    # captcha_solver.solve_captcha(driver) 