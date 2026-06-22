from selenium import webdriver
from random import randint
import time
from pymongo import MongoClient
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service


class WpShop:
    def __init__(self):
        print("1. 初始化开始...")
        self.mongo_client = MongoClient()
        self.collection = self.mongo_client['py_spider']['wp_shop']

        print("2. 配置 Chrome Options...")
        options = webdriver.ChromeOptions()

        # 禁用图片加载（提高速度）
        prefs = {"profile.managed_default_content_settings.images": 2}
        options.add_experimental_option("prefs", prefs)

        # 添加反检测选项
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)

        # 关键：防止浏览器自动关闭
        options.add_experimental_option("detach", True)

        print("3. 使用本地 ChromeDriver...")
        service = Service(r'C:\pa\.venv3\chromedriver.exe')
        self.browser = webdriver.Chrome(service=service, options=options)
        print("4. 浏览器启动成功！")

        # 执行反检测脚本
        try:
            self.browser.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            print("5. 反检测脚本执行成功")
        except Exception as e:
            print(f"反检测脚本执行失败: {e}")

        # 使用字典格式的 cookies
        self.cookies_dict = {
            "vip_cps_cid": "1771670132995_5eaea9e575bc9a93910c812e35763b3d",
            "PAPVisitorId": "d0918fa0d8ef5576ad671a57ca461645",
            "vip_new_old_user": "1",
            "mars_cid": "1771670134035_53fdd752cff29c67f7eb4b908c46cac7",
            "mars_pid": "0",
            "vip_sec_fp_vvid": "ZjkxNDdkZTYtYmExYS00Y2VlLWE1NTItZDY2NzNjMTc0NTllMTc3MTY3MDEzNDk1NiOVW+k=",
            "pc_fdc_area_id": "103104116",
            "pc_fdc_source_ip": "1",
            "is_default_area": "1",
            "vip_access_times": "%7B%22list%22%3A1%7D",
            "VipRUID": "656830499",
            "VipUID": "85ec25b649db57851c41dcdaa1e50c64",
            "VipRNAME": "ph_*****************************d26",
            "vip_sec_fp_vid": "656830499",
            "vip_cps_cuid": "CU1777179509944fc51830ff0286dd7b",
            "cps_share": "cps_share",
            "vip_wh": "VIP_NH",
            "cps": "adp%3AC01V4n18slj06d52%3A%40_%401777179509945%3Amig_code%3A735f88a1ef4139d7a21dff9d6f7629ca%3Aac014n18sl0000pnfcektq5h114frxe3",
            "vip_address": "%257B%2522pname%2522%253A%2522%255Cu5e7f%255Cu4e1c%255Cu7701%2522%252C%2522pid%2522%253A%2522104104%2522%252C%2522cname%2522%253A%2522%255Cu5e7f%255Cu5dde%255Cu5e02%2522%252C%2522cid%2522%253A%2522104104101%2522%257D",
            "vip_province": "104104",
            "vip_province_name": "%E5%B9%BF%E4%B8%9C%E7%9C%81",
            "vip_city_name": "%E5%B9%BF%E5%B7%9E%E5%B8%82",
            "vip_city_code": "104104101",
            "user_class": "b",
            "VipUINFO": "luc%3Ab%7Csuc%3Ab%7Cbct%3Ac_new%7Chct%3Ac_new%7Cbdts%3A0%7Cbcts%3A0%7Ckfts%3A0%7Cc10%3A0%7Crcabt%3A0%7Cp2%3A0%7Cp3%3A1%7Cp4%3A0%7Cp5%3A0%7Cul%3A3105",
            "mars_sid": "8398b4e0b65711534987d86436fb9559",
            "sfl_d": "0",
            "tfs_c": "1",
            "visit_id": "8BF666C96C189C039D205E97C960338A",
            "vipshop_passport_src": "https%3A%2F%2Fwww.vip.com%2F%3Ftfs_fp_token%3DBPMBWbGRCt4E0DgPaDXW9OYfuUKEwKvre8gZ1aaTkSZlCx70s1elKll%2FzWvMY%2FiL2kQZwipXai53RLN204RKG7A%3D%3D%26wq%3D1%26waken_from%3Dweixiangke%26waken_uuid%3D1777179507172_265aa33ea7112651%26chanTag%3D735f88a1ef4139d7a21dff9d6f7629ca%26app_no_failed%3D1%26nchl_param%3Dshare%26auto_wakeup%3D1%26tra_from%3Dtra%253AC01V4n18slj06d52%253A%2540_%25401777179509946%253Amig_code%253A735f88a1ef4139d7a21dff9d6f7629ca%253Aac014n18sl0000pnfcektq5h114frxe3",
            "_jzqco": "%7C%7C%7C%7C%7C1.721454155.1771672111408.1771672111409.1777179513310.1771672111409.1777179513310.0.0.0.2.2",
            "vip_tracker_source_from": "",
            "PASSPORT_ACCESS_TOKEN": "F0CA38218D4C4C16E673BDAC4CA7E9D71D76402B",
            "VipLID": "0%7C1777179559%7C49af5a",
            "VipDegree": "D1",
            "fe_global_sync": "1",
            "pg_session_no": "4",
            "vip_sec_fp_smtoken": "Bex6YMmanbVOLyWuvJ0UnkwRuonjWO+Frl5Ec8FiIRIVDggB6mPpyfhwJ7FyS3LabcpdGyDukTCzNMQ/CzAZeow==",
            "tfs_fp_token": "Bex6YMmanbVOLyWuvJ0UnkwRuonjWO+Frl5Ec8FiIRIVDggB6mPpyfhwJ7FyS3LabcpdGyDukTCzNMQ/CzAZeow%3D%3D",
            "vip_sec_fp_wtk": "cwEAAzBqMcq5OOq8WtzCOi_oFJuqxUfiQ0V0hpvPXkWBKSyg_DDEDsfhEojXmHIStzF_nPqFZsYbsXmtJGw5pOapVIa2ebQ",
            "waitlist": "%7B%22pollingId%22%3A%225133A240-9497-48EB-ABD1-4F1DA1C32A6D%22%2C%22pollingStamp%22%3A1777179566815%7D",
            "tfs_fp_timestamp": "1777179567658"
        }

    def add_cookies(self):
        """将cookies字典添加到浏览器"""
        print("开始添加 cookies...")
        self.browser.get('https://www.vip.com')
        print("访问 vip.com 完成")
        time.sleep(3)

        success_count = 0
        for name, value in self.cookies_dict.items():
            try:
                cookie_dict = {
                    'name': name,
                    'value': value,
                    'domain': '.vip.com',
                    'path': '/'
                }
                self.browser.add_cookie(cookie_dict)
                success_count += 1
            except Exception as e:
                print(f"添加cookie失败 {name}: {e}")

        print(f"成功添加 {success_count}/{len(self.cookies_dict)} 个 cookies")
        self.browser.refresh()
        time.sleep(3)

    def base(self):
        """初始化和搜索"""
        print("开始执行搜索...")
        self.add_cookies()
        print("访问搜索页面...")
        self.browser.get('https://category.vip.com/suggest.php?keyword=魅族note16')
        time.sleep(5)
        print("搜索页面加载完成")

    def drop_down(self):
        """滚动页面，触发懒加载"""
        print("开始滚动页面...")
        for i in range(1, 8):  # 增加到8次
            js_coded = f'document.documentElement.scrollTop={i * 800}'
            self.browser.execute_script(js_coded)
            time.sleep(randint(2, 3))  # 增加等待时间
        print("滚动完成")

    def parse_data(self):
        """解析商品数据 - 去重 & 过滤非商品容器"""
        print("开始解析数据...")
        time.sleep(3)
        self.drop_down()

        # 等待商品容器出现
        wait = WebDriverWait(self.browser, 15)
        wait.until(EC.presence_of_all_elements_located((By.XPATH, '//div[contains(@class, "c-goods-item")]')))

        # 滚动到底部
        self.browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)  # 保持原等待时间（您认为足够）

        # 获取所有商品容器
        items = self.browser.find_elements(By.XPATH, '//div[contains(@class, "c-goods-item")]')
        print(f"找到 {len(items)} 个容器")

        valid_count = 0
        saved_titles = set()  # 用于去重

        for index, item in enumerate(items, 1):
            # 先快速检查是否包含标题和价格元素（避免异常）
            title_elems = item.find_elements(By.XPATH, './/div[contains(@class, "c-goods-item__name")]')
            price_elems = item.find_elements(By.XPATH, './/div[contains(@class, "c-goods-item__sale-price")]')

            if not title_elems or not price_elems:
                # 不是有效商品容器（广告、占位符等），直接跳过
                continue

            try:
                title = title_elems[0].text.strip()
                price = price_elems[0].text.strip()

                if not title or not price:
                    continue

                # 去重检查
                if title in saved_titles:
                    print(f"⚠ 跳过重复商品: {title[:40]}...")
                    continue
                saved_titles.add(title)

                # 获取链接（可选）
                link = ""
                try:
                    link_elem = item.find_element(By.XPATH, './/a')
                    link = link_elem.get_attribute('href')
                    if link and not link.startswith('http'):
                        link = 'https:' + link
                except:
                    pass

                valid_count += 1
                item_data = {
                    'title': title,
                    'price': price,
                    'link': link,
                    'create_time': time.time()
                }
                self.save_mongo(item_data)
                print(f"✓ 商品 {valid_count}: {title[:50]}... 价格: {price}")

            except Exception as e:
                # 理论上不会进来，但保留以防万一
                print(f"✗ 第 {index} 个商品解析异常: {str(e)[:80]}")
                continue

        print(f"成功解析 {valid_count} 个商品（去重后）")

    def save_mongo(self, item):
        """保存到MongoDB"""
        try:
            self.collection.insert_one(item)
            print(f"  ✓ 已保存到MongoDB")
        except Exception as e:
            print(f"  ✗ MongoDB保存失败: {e}")

    def main(self):
        """主函数"""
        print("=== 开始执行爬虫 ===")
        self.base()
        self.parse_data()
        print("=== 爬虫执行完成 ===")
        print("浏览器将保持打开30秒...")
        time.sleep(30)
        self.browser.quit()


if __name__ == '__main__':
    print("程序启动...")
    wp_shop = WpShop()
    wp_shop.main()
    print("程序结束")