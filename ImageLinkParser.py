from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class ImageLinkParser:

    def __init__(self):
        self.options = webdriver.ChromeOptions()
        self.options.add_argument("headless")
        self.options.add_experimental_option("excludeSwitches", ["enable-logging"])
        self.options.add_argument('window-size=1920x1080')
        self.options.add_argument("disable-gpu")
        

    def getGoogleLink(self, search_word):     
        driver = webdriver.Chrome(options=self.options)   
        url = "https://www.google.co.kr/search?q="+ search_word +"&hl=ko&tbm=isch"
        driver.get(url)
        time.sleep(1)

        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            # Scroll down to bottom
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")  # 브라우저 끝까지 스크롤을 내림
            # Wait to load page
            time.sleep(1)
            # Calculate new scroll height and compare with last scroll height
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                try:
                    driver.find_element(by=By.CSS_SELECTOR, value='.mye4qd').click()
                except:
                    break
            last_height = new_height

        imgurl = ""
        for img in driver.find_elements(by=By.CSS_SELECTOR, value='img.rg_i.Q4LuWd'):
            img.click()
            time.sleep(1)
            big_image = driver.find_element(by=By.CSS_SELECTOR, value='img.n3VNCb')
            imgurl = big_image.get_attribute('src')
            if 'http' in imgurl:
                break
        driver.quit()
        return imgurl

    '''
    def getNaverLink(self, search_word):
        url =  "https://search.naver.com/search.naver?where=image&query="+search_word
        html = requests.get(url)
        bs_html = BeautifulSoup(html.content, "html.parser")
        time.sleep(5)
        photowall = bs_html.find('div',{"class":"photo_group"})
        print(photowall)
        
        img = photowall.find("img",{"class":"_image _listImage"})
        print(img)
        img_link = re.findall('data-source="(.+?)"',str(img))[0]
        
        return img_link
    '''