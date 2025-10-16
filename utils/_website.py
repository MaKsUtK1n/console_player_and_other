from requests import get
from os import mkdir
from shutil import rmtree
from fake_headers import Headers
import lxml
import re
from playwright.sync_api import sync_playwright
from urllib.parse import quote_plus
from sys import argv



class WebCopy:
    def __init__(self, url: str, proxy: str = None, save_files: bool = True, emulation: bool = False) -> None:
        self.save_files = save_files
        self.emulation = emulation
        if url.startswith('https'):
            self.PROTO = "https://"
            self.url = url.replace("https://", "")
        elif url.startswith('http'):
            self.PROTO = "http://"
            self.url = url.replace("http://", "")
        
        self.domain = self.url.split("/")[0]
        self.url = self.PROTO + self.url
        self.folderPath = self.domain
        self.proxy = proxy
        try:
            rmtree(self.folderPath)
        except: ...
        mkdir(self.folderPath)
        self.getHTML()
        self.editHTML()


    
    def getHTML(self):
        try:
            if self.emulation:
                raise Exception
            self.html = get(self.url, headers=Headers("FireFox", "lin", True).generate(), proxies=self.proxy).text
        except:
            if self.proxy:
                mainproxy = self.proxy.split("@")[0]
                username, password = self.proxy.split("@")[1].split(":")
                proxy = {
                    "server": mainproxy,
                    "username": username,
                    "password": password
                }
            with sync_playwright() as pw:
                browser = pw.firefox.launch()
                if self.proxy: browser.new_context(proxy=proxy)
                page = browser.new_page()
                page.goto(self.url,wait_until="load")
                self.html = page.content()
                browser.close()

    
    def editHTML(self):
        scriptpattern = re.compile('<script.+?src="(.+?)".*?>.*?</script>')
        linkpattern = re.compile('<link.*?href="(.+?)".*?>')
        imgpattern = re.compile('<img.*?src="(.+?)".*?>')
        repl_list = {}
        for url in re.findall(scriptpattern, self.html) + re.findall(linkpattern, self.html) + re.findall(imgpattern, self.html):
            if '"' in url: continue
            if not url.startswith(self.PROTO):
                new_url = self.PROTO + self.domain + url
                repl_list[url] = new_url
        if not self.save_files:
            for url, new_url in repl_list.items():
                self.html = self.html.replace(url, new_url)
        else:
            mkdir(self.folderPath + "/fileStorage")
            for url, new_url in repl_list.items():
                file_path = quote_plus(new_url.replace(self.PROTO, "").replace(self.domain, "")[1:]).replace("%", "_")[:31]
                print(file_path)
                with open(self.folderPath + "/fileStorage/" + file_path, 'wb') as fff:
                    try:
                        bytecode = get(new_url).content
                        fff.write(bytecode)
                        self.html = self.html.replace(url, "fileStorage/" + file_path)
                    except Exception as e:
                        print(e)
                        self.html = self.html.replace(url, new_url)
        with open(self.folderPath + "/" + "index.html", "w", encoding="utf-8") as f:
            f.write(self.html)
        



if __name__ == "__main__":
    wc = WebCopy("https://trix.tips/?utm_source=google.com&utm_medium=organic&utm_campaign=google.com&utm_referrer=google.com", save_files=True, emulation=True)