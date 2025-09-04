from utils import create_chrome_driver, add_cookies

browser = create_chrome_driver()
browser.get('https://www.taobao.com')
add_cookies(browser, 'taobao2.json')
browser.get('https://s.taobao.com/search?q=%E6%89%8B%E6%9C%BA&s=0')