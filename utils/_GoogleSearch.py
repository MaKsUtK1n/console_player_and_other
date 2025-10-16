from requests import get
from bs4 import BeautifulSoup
from urllib.parse import unquote, quote_plus
from fake_headers import Headers


hdr = Headers()


class GoogleSearch:
    def __init__(self, proxy: dict = None, headers: dict = None) -> None:
        self._proxy = proxy
        self._headers = headers
    
    def _search(self, _query: str = "lorem ipsum") -> list:
        query = quote_plus(_query)
        res = get(f"https://www.google.com/search?q={query}", headers=self._headers, proxies=self._proxy).text
        soup = BeautifulSoup(res, "lxml")
        try:
            divs = soup.find("div", {"id": "main"}).find_all("div")
        except: return None
        result = []
        for div in divs[:-2]:
            dv = div
            while True:
                if dv is None: break
                try:
                    a = dv.find("a")
                    if a is None: raise SystemError
                    url = unquote(a.attrs['href'].replace("/url?q=", ""), "utf-8")
                    if url.startswith("/") or ("google.com" in url and "continue" in url): raise SystemError
                    rs = {"text": a.text, "url": url}
                    if rs not in result:
                        result.append(rs)
                    break
                except KeyError:
                    break
                except SystemError: 
                    dv = dv.find("div")
        return result
    
    @staticmethod
    def search(_query: str = "lorem ipsum", proxy: dict = None, headers: dict = None) -> list:
        query = quote_plus(_query)
        res = get(f"https://www.google.com/search?q={query}", headers=headers, proxies=proxy).text
        soup = BeautifulSoup(res, "lxml")
        try:
            divs = soup.find("div", {"id": "main"}).find_all("div")
        except: return []
        result = []
        for div in divs[:-2]:
            dv = div
            while True:
                if dv is None: break
                try:
                    a = dv.find("a")
                    if a is None: raise SystemError
                    url = unquote(a.attrs['href'].replace("/url?q=", ""), "utf-8")
                    if url.startswith("/") or ("google.com" in url and "continue" in url) or ("google.com" in url and "websearch" in url): raise SystemError
                    rs = {"text": a.text, "url": url.split("&")[0]}
                    if rs not in result:
                        result.append(rs)
                    break
                except KeyError:
                    break
                except SystemError: 
                    dv = dv.find("div")
        return result


    

if __name__ == "__main__":
    from json import dumps
    GS = GoogleSearch()
    print(dumps(GS.search(), indent=4, ensure_ascii=False))
    print(dumps(GoogleSearch.search(), indent=4, ensure_ascii=False))