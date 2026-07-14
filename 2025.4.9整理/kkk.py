from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def scrape_douban_top250_images(num_pages):
    # 创建用于保存图片的文件夹
    if not os.path.exists("douban_top250_images"):
        os.makedirs("douban_top250_images")

    driver = webdriver.Chrome()  # 确保已安装Chrome浏览器及对应的ChromeDriver

    for page in range(num_pages):
        url = f"https://movie.douban.com/top250?start={page * 25}&filter="
        driver.get(url)
        time.sleep(2)  # 等待页面加载

        # 找到页面中的所有电影图片元素
        image_elements = driver.find_elements(By.CSS_SELECTOR, '.pic img')

        for index, image_element in enumerate(image_elements):
            image_url = image_element.get_attribute('src')

            # 发送请求获取图片内容
            image_response = webdriver.Chrome().execute_script("return arguments[0].toBlob();", image_element)

            # 保存图片到本地文件夹
            with open(f"douban_top250_images/movie_{page * 25 + index}.jpg", "wb") as f:
                f.write(image_response)

    driver.quit()

if __name__ == "__main__":
    num_pages = 10
    scrape_douban_top250_images(num_pages)