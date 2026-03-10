#!/usr/bin/env python3
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
#from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
from time import sleep

from PIL import Image


# Setup headless Chrome
options = Options()
options.add_argument("--headless=new")      # modern headless mode
options.add_argument("--window-size=1540,800")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

class Screenshot():

    def __init__(self):
        pass

    def crop(self, image, croppedImage='screenshot.png'):
        # Open the image
        img = Image.open(image)

        # Define coordinates: (left, top, right, bottom)
        # Example: crop from x=50, y=50 to x=200, y=200
        left = 400
        top = 0
        right = 1140
        bottom = 700

        # Crop and save
        cropped_img = img.crop((left, top, right, bottom))
        cropped_img.save(croppedImage)
        return True


    def screenShot(self):
        service = Service("/usr/bin/chromedriver")

        driver = webdriver.Chrome(service=service, options=options)



        try:
            driver.get("http://mqpmaps.n0so.net")

            # wait for page to load fully if needed
            driver.implicitly_wait(10)

            filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            sleep(10)
            driver.save_screenshot(filename)
            print(f"Saved {filename}")

        finally:
            driver.quit()
        return(filename)

if __name__ == '__main__':
    app = Screenshot()
    app.crop(app.screenShot())
