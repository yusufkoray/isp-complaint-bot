import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support import wait
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=options)

driver.get("https://www.speedtest.net/")

sleep(2)

driver.maximize_window()

go_button=driver.find_element(By.XPATH,'//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[2]/a')
go_button.click()

wait=WebDriverWait(driver,10) # 10 sn bekle
sleep(20)
download_speed=wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR,".download-speed")))
print(download_speed.text)
sleep(20)
upload_speed=wait.until(ec.visibility_of_element_located((By.CSS_SELECTOR,".upload-speed")))
print(upload_speed.text)

driver.get("https://x.com/?lang=tr")

twitter_login=wait.until(ec.visibility_of_element_located((By.XPATH,'//*[@id="react-root"]/div/div/div[2]/main/div/div/div[1]/div[1]/div/div[3]/div[4]/a')))
twitter_login.click()
user_id_field=wait.until(ec.visibility_of_element_located((By.NAME,"text")))
user_id_field.send_keys("********",Keys.ENTER) # Enter your id here.
user_password_field=wait.until(ec.visibility_of_element_located((By.NAME,"password")))
user_password_field.send_keys("*****.",Keys.ENTER) # Enter your password here.

message=f"Hey Internet Provider, why is my internet speed {download_speed}down/{upload_speed}up when i pay for 50down/20up"

tweet_compose = driver.find_element(By.XPATH, value='//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[2]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/div/div[1]/div/div/div/div[2]/div/div/div/div')

tweet_compose.send_keys(message)
sleep(3)

tweet_button = driver.find_element(By.XPATH,value='//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[2]/div/div[2]/div[1]/div/div/div/div[2]/div[4]/div/div/div[2]/div[3]')
tweet_button.click()

sleep(3)

driver.quit()