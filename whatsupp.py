from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
# from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium import webdriver
from datetime import date
import xpath as X
import time
import os
import subprocess

def kill_chrome_processes():
    """Kill existing Chrome processes"""
    try:
        # For Windows
        os.system("taskkill /f /im chrome.exe")
        os.system("taskkill /f /im chromedriver.exe")
        # Wait a moment for processes to terminate
        time.sleep(2)
    except:
        pass

# Call this before creating the driver
kill_chrome_processes()
# Configure Chrome options
options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "download.default_directory": os.getcwd(),
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,

})
options.add_argument("--remote-debugging-port=9222")  # Add this line
profile_path = os.path.join(os.getcwd(),'web_profile')

# --- Fail-safe folder creation ---
os.makedirs(profile_path, exist_ok=True)


options.add_argument(f"user-data-dir={profile_path}")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

todayDate=date.today().day
def extract_number(input):
    words = input.split()
    if int(words[2]): 
        return int(words[2]) - int(words[0])
    else:
        return -1

# Function to sleep for a specified number of seconds
def sleep(s=3):
    time.sleep(s)

# Initialize ActionChains and WebDriver
def esc():
    act.send_keys(Keys.ESCAPE).perform()

# bot = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
bot = webdriver.Chrome( options=options)
act = ActionChains(bot)
bot.get('https://web.whatsapp.com')

sleep(2)
line='='*10
# Find chat elements
print(line,'running',line)
while True:

    sleep()
    wait = WebDriverWait(bot,60*60*60*5 , poll_frequency=0.5, ignored_exceptions=[Exception])
    trget = wait.until(EC.visibility_of_element_located((By.XPATH, X.unRead)))
    act.scroll_to_element(trget).perform()
    
    sleep()
    trget.click()
    sleep(5)
    try:
        gText = bot.find_elements(By.XPATH, X.unread_texts)
        print('messages',len(gText))
    except:
        print('no message....')
    
    try:
        imgs_to_load=bot.find_elements(By.XPATH, X.img_load_bt)
        for i in imgs_to_load:
            print(f'image number {i}')
            act.scroll_to_element(trget).perform()
            sleep()
            act.click(i).perform()
    
        img = bot.find_elements(By.XPATH, X.unread_imgs)
        print('img',len(img))
    except:
        print('need loading img....')
    try:
    
        img = bot.find_elements(By.XPATH, X.unread_imgs)
        print('img',len(img))
    except:
        print('no img....')


    print('TRYING TO CLICK')
    sleep()
    name = bot.find_element(By.XPATH, X.chatname).text


    
    try:
        
        

        

        print('looking for all single imgs')
        try:
            
            if img :
                for i in img:
                    act.scroll_to_element(i).perform()
                    if i.is_displayed():
                        bot.execute_script("arguments[0].click();", i)
                        db=wait.until(EC.visibility_of_element_located((By.XPATH, X.download_button)))
                        bot.execute_script("arguments[0].click();", db)
                        sleep()
                        act.send_keys(Keys.ESCAPE).perform()
                        sleep()

        except:
            print('no download button')
        print('looking for group messages')
        
        
    except: 
        print('no message found')

    
    
        
    print(f"last look chat :{name}", end="")
    if img:
        print(f"find imgs:{len(img)}", end="" )
    # if gText:
    #     print(f"find texts as line:{len(gText)}")
    esc()
    #readd.readd(os.path.join(os.getcwd(),'tempRead'))
    # chats = bot.find_elements(By.XPATH, X.chatPresent)
    
