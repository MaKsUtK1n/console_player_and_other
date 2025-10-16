from playwright.sync_api import sync_playwright
from requests import get
from bs4 import BeautifulSoup
from random import choice
from utils._GoogleSearch import GoogleSearch
from proxies import proxies


def username_finder(username):
    results = []
    urls = {
        "https://twitter.com": f"https://twitter.com/{username}",
        "https://www.instagram.com": f"https://www.instagram.com/{username}",
        "https://www.facebook.com": f"https://www.facebook.com/{username}",
        "https://t.me": f"https://t.me/{username}",
        "https://www.youtube.com": f"https://www.youtube.com/{username}",
        "https://www.reddit.com": f"https://www.reddit.com/user/{username}",
        "https://www.roblox.com": f"https://www.roblox.com/users/{username}/profile",
        "https://vk.com": f"https://vk.com/{username}",
        "https://www.tiktok.com": f"https://www.tiktok.com/@{username}",
        "https://www.pinterest.com": f"https://www.pinterest.com/{username}",
        "https://github.com": f"https://github.com/{username}",
        "https://www.twitch.tv": f"https://www.twitch.tv/{username}",
        "https://www.linkedin.com": f"https://www.linkedin.com/in/{username}",
        "https://www.snapchat.com": f"https://www.snapchat.com/add/{username}",
        "https://flickr.com": f"https://flickr.com/people/{username}",
        "https://vimeo.com": f"https://vimeo.com/{username}",
        "https://mixcloud.com": f"https://mixcloud.com/{username}",
        "https://slideshare.net": f"https://slideshare.net/{username}",
        "https://imgur.com": f"https://imgur.com/user/{username}",
        "https://pastebin.com": f"https://pastebin.com/u/{username}",
        "https://keybase.io": f"https://keybase.io/{username}",
        "https://creativemarket.com": f"https://creativemarket.com/{username}",
        "https://ello.co": f"https://ello.co/{username}",
        "https://cash.me": f"https://cash.me/{username}",
        "https://dribbble.com": f"https://dribbble.com/{username}",
        "https://angel.co": f"https://angel.co/{username}",
        "https://tripadvisor.com": f"https://tripadvisor.com/members/{username}",
        "https://500px.com": f"https://500px.com/{username}",
        "https://blogspot.com": f"https://{username}.blogspot.com/",
        "https://deviantart.com": f"https://{username}.deviantart.com/",
        "https://slack.com": f"https://{username}.slack.com/",
        "https://hackerone.com": f"https://hackerone.com/{username}",
        "https://www.etsy.com": f"https://www.etsy.com/shop/{username}",
        "https://hubpages.com": f"https://{username}.hubpages.com",
        "https://steamcommunity.com": f"https://steamcommunity.com/id/{username}",
        "https://www.codementor.io": f"https://www.codementor.io/{username}",
        "https://newgrounds.com": f"https://{username}.newgrounds.com/",
        "https://www.okcupid.com": f"https://www.okcupid.com/profile/{username}",
        "https://www.reverbnation.com": f"https://www.reverbnation.com/{username}",
        "https://plus.google.com": f"https://plus.google.com/{username}",
        "https://houzz.com": f"https://houzz.com/user/{username}",
        "https://bitbucket.org": f"https://bitbucket.org/{username}",
        "http://www.zone-h.org": f"http://www.zone-h.org/archive/notifier={username}",
        "https://codecademy.com": f"https://codecademy.com/{username}",
        "https://last.fm": f"https://last.fm/user/{username}",
        "https://www.trakt.tv": f"https://www.trakt.tv/users/{username}",
        "https://tumblr.com": f"https://{username}.tumblr.com/",
        "https://wordpress.com": f"https://{username}.wordpress.com/",
        "https://disqus.com": f"https://disqus.com/{username}",
        "https://open.spotify.com": f"https://open.spotify.com/user/{username}",
        "https://wattpad.com": f"https://wattpad.com/user/{username}",
        "http://old.reddit.com": f"http://old.reddit.com/user/{username}",
        "https://www.gumroad.com": f"https://www.gumroad.com/{username}",
        "https://badoo.com": f"https://badoo.com/en/{username}",
        "https://www.ifttt.com": f"https://www.ifttt.com/p/{username}",
        "https://contently.com": f"https://{username}.contently.com",
        "https://www.trip.skyscanner.com": f"https://www.trip.skyscanner.com/user/{username}",
        "https://www.wikipedia.org": f"https://www.wikipedia.org/wiki/User:{username}",
        "https://en.gravatar.com": f"https://en.gravatar.com/{username}",
        "https://www.designspiration.net": f"https://www.designspiration.net/{username}",
        "https://buzzfeed.com": f"https://buzzfeed.com/{username}",
        "https://www.behance.net": f"https://www.behance.net/{username}",
        "https://www.bandcamp.com": f"https://www.bandcamp.com/{username}",
        "https://www.instructables.com": f"https://www.instructables.com/member/{username}",
        "https://www.scribd.com": f"https://www.scribd.com/{username}",
        "https://foursquare.com": f"https://foursquare.com/{username}",
        "https://blip.fm": f"https://blip.fm/{username}",
        "https://medium.com": f"https://medium.com/@{username}",
        "https://soundcloud.com": f"https://soundcloud.com/{username}",
        "https://livejournal.com": f"https://{username}.livejournal.com/",
        "https://www.patreon.com": f"https://www.patreon.com/{username}",
        "https://www.dailymotion.com": f"https://www.dailymotion.com/{username}",
        "https://www.goodreads.com": f"https://www.goodreads.com/{username}",
        "https://canva.com": f"https://canva.com/{username}",
        "https://flipboard.com": f"https://flipboard.com/@{username}",
        "https://about.me": f"https://about.me/{username}",
        "https://www.colourlovers.com": f"https://www.colourlovers.com/love/{username}"
    }
    for url, link in urls.items():
        try:
            googleDork = f'''{username} AND site:{url} AND (filetype:pdf | filetype:txt | filetype:csv | filetype:json | filetype:xml | filetype:html)'''
            print(googleDork)
            try:
                r = get(link, proxies=choice(proxies), timeout=1)
                if r.status_code > 308:
                    raise Exception
                else:
                    results.append(link)
            except:
                ...
            res = GoogleSearch.search(googleDork, proxy=choice(proxies))
            print(res)
            for s in res:
                results.append(s['url'])
        except: ...
    dork = f'''{username} intext: {username} | inurl: {username} | inanchor: {username} | intitle: {username}'''
    res = GoogleSearch.search(dork, proxy=choice(proxies))
    print(res)
    for s in res:
        results.append(s['url'])
    return results


if __name__ == "__main__":
    res = username_finder("cacyh")
    for e in res: print(e)