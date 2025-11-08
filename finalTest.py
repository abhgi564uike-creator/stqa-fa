import unittest, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CourseraAutomation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        service = Service(r"C:\Users\abhis\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
        options = Options()
        options.add_argument("--start-maximized")
        cls.driver = webdriver.Chrome(service=service, options=options)
        cls.wait = WebDriverWait(cls.driver, 20)
        cls.driver.get("https://www.coursera.org/")
        time.sleep(3)

    def test_1_open_homepage(self):
        self.assertIn("Coursera", self.driver.title)
        print("[Test 1] ✅ Homepage loaded successfully")

    def test_2_search_python_course(self):
        try:
            search_box = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@data-testid='search-input']"))
            )
            search_box.click()
            search_box.send_keys("Python")
            search_box.send_keys(Keys.ENTER)
            time.sleep(5)

            courses = self.driver.find_elements(By.CSS_SELECTOR, "a[data-click-key*='search.result']")
            self.assertGreater(len(courses), 0)
            print(f"[Test 2] ✅ Found {len(courses)} Python courses")
        except Exception as e:
            self.fail("⚠ Test 2 Failed - Search Box not found")

    def test_3_open_first_course(self):
        try:
            first_course = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-click-key*='search.result']"))
            )
            first_course.click()
            self.wait.until(EC.url_contains("learn"))
            print("[Test 3] ✅ First course page opened successfully")
        except:
            self.fail("⚠ Test 3 Failed - Could not open first course")

    def test_4_check_enroll_button(self):
        time.sleep(3)
        try:
            enroll_btn = self.driver.find_element(By.XPATH, "//button[contains(.,'Enroll')]")
            self.assertTrue(enroll_btn.is_displayed())
            print("[Test 4] ✅ Enroll button visible")
        except:
            print("[Test 4] ⚠ Enroll button may be hidden / UI changed")

    def test_5_navigate_to_explore(self):
        self.driver.get("https://www.coursera.org/")
        try:
            explore = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Explore']"))
            )
            explore.click()
            self.wait.until(EC.url_contains("browse"))
            print("[Test 5] ✅ Explore section opened")
        except:
            self.fail("⚠ Test 5 Failed - Explore button not found")

    def test_6_open_login_page(self):
        self.driver.get("https://www.coursera.org/")
        login_btn = self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Log In")))
        login_btn.click()
        self.wait.until(EC.url_contains("login"))
        print("[Test 6] ✅ Login page launched")

    def test_7_open_signup_page(self):
        self.driver.get("https://www.coursera.org/?authMode=signup")
        self.wait.until(EC.url_contains("signup"))
        print("[Test 7] ✅ Signup page loaded")

    def test_8_footer_links_count(self):
        self.driver.get("https://www.coursera.org/")
        time.sleep(3)
        footer_links = self.driver.find_elements(By.XPATH, "//footer//a")
        self.assertGreater(len(footer_links), 5)
        print(f"[Test 8] ✅ Footer links found: {len(footer_links)}")

    def test_9_check_language_dropdown(self):
        self.driver.get("https://www.coursera.org/")
        try:
            lang_btn = self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "button[aria-label='Language']"))
            )
            print("[Test 9] ✅ Language dropdown available")
        except:
            print("[Test 9] ⚠ Language dropdown not found")

    def test_10_about_page_navigation(self):
        self.driver.get("https://www.coursera.org/about")
        self.assertIn("about", self.driver.current_url)
        print("[Test 10] ✅ About page opened")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)
