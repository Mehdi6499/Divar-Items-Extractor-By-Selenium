from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
from datetime import datetime
current_time = datetime.now()
today = current_time.strftime("%Y/%m/%d")

options = Options()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-images')
options.add_argument('--disable-javascript')  # ✅ اگر جاوااسکریپت نیاز نیست
options.page_load_strategy = 'eager'  # ✅ منتظر لود کامل عناصر نمان
options.add_argument('--disable-extensions')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--start-maximized')  # ✅ حالت ماکزیموم
options.add_argument('--window-size=1920,1080')  # ✅ سایز بزرگ

driver = webdriver.Chrome(options=options)

url="https://divar.ir/s/isfahan/car?body_status=intact%2Csome-scratches%2Cpaintless-dent-removal%2Cone-spot-paint%2Ctwo-spots-paint%2Csome-paint%2Chalf-paint%2Cfull-paint&chassis_status=both-healthy&gearbox=manual&motor_status=healthy&price=50000000-200000000&sort=most_expensive&usage=60000-"
driver.get(url)
time.sleep(3)

list=set()
count=0
for j in range(27):
    if j%5==0:
        try:
            driver.find_element(By.CSS_SELECTOR, ".post-list__load-more-btn-be092").click()
            #driver.find_element(By.CSS_SELECTOR, "kt-button kt-button--primary kt-button--outlined post-list__load-more-btn-be092").click()
            time.sleep(2)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            count+=1
        except:
            pass
    try:
        for i in range(20):
            posts = driver.find_elements(By.CSS_SELECTOR, "div.kt-post-card__body")
            price = posts[i].find_elements(By.CSS_SELECTOR, ".kt-post-card__description")[1].text
            kilo  = posts[i].find_elements(By.CSS_SELECTOR, ".kt-post-card__description")[0].text
            tit = posts[i].find_element(By.CSS_SELECTOR, ".kt-post-card__title").text

            f=f"{tit},{kilo},{price}"
            list.add(f)
    except:
        pass
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(4)
driver.quit()

#print(f"clicks: {count}")
print(f"{len(list)} natije")

#for i in list:
#    print(i)

file = r"C:\Users\Mehdi\Desktop\database.txt"
with open(file, 'w', encoding='utf-8') as t:
    t.write(today + "\n\n")
    for item in list:
        t.write(item + "\n")







