from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests

LINK_FORM='https://docs.google.com/forms/d/e/1FAIpQLSeo72mPtF1zl4e6U9xCi1ib32nfjcD8ForUc2FPxn1JyHENnQ/viewform?usp=header'
LINK_WEBSITE='https://appbrewery.github.io/Zillow-Clone/'

browser_option=webdriver.ChromeOptions()
browser_option.add_experimental_option('detach',True)

response=requests.get(url=LINK_WEBSITE)
content=response.text
soup=BeautifulSoup(content,'html.parser')

prices_list=[item.text.strip('+/mo 1bd') for item in soup.select('.PropertyCardWrapper__StyledPriceLine')]
addresses_list=[item.text.strip().replace('|','') for item in soup.select('address')]
link_list=[item.get('href') for item in soup.select('.StyledPropertyCardDataArea-anchor')]

driver=webdriver.Chrome(options=browser_option)
driver.get(url=LINK_FORM)
time.sleep(2)
for item in range(len(addresses_list)):
    inputs = driver.find_elements(By.CSS_SELECTOR, 'input.whsOnd.zHQkBf')
    button = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    inputs[0].send_keys(addresses_list[item])
    inputs[1].send_keys(prices_list[item])
    inputs[2].send_keys(link_list[item])
    button.click()
    new_button=driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/div[1]/div/div[4]/a')
    new_button.click()
    time.sleep(2)

driver.close()