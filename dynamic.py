from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

email = "buikkubyivyxrpebje@nesopf.com"
password = "password123"
jobindex_base_url = "https://www.jobindex.dk"
kolding_data_jobs_url = f"{jobindex_base_url}/jobsoegning/kolding?q=data"
login_url = f"{jobindex_base_url}/bruger/log-ind"

driver = webdriver.Chrome()

# login
driver.get(login_url)
time.sleep(2)  # wait for page to load

# no to cookies
button_wrapper = driver.find_element(By.CLASS_NAME, "jix-cookie-consent-modal__buttons")
button_wrapper.find_element(By.CLASS_NAME, "btn-secondary").click()
time.sleep(1)  # wait for cookies dialog to close

# fill in login form
email_input = driver.find_element(By.NAME, "email")
password_input = driver.find_element(By.NAME, "password")
email_input.send_keys(email)
password_input.send_keys(password)
password_input.send_keys(Keys.RETURN)
time.sleep(1)

# stay logged in?
no_button = driver.find_element(By.ID, "no_button")
no_button.click()
time.sleep(2)


# go to kolding data jobs
driver.get(kolding_data_jobs_url)
job_ads = driver.find_elements(By.CLASS_NAME, "PaidJob")

for job_ad in job_ads[:5]:  # print first 5 job ads
    title = job_ad.find_element(By.TAG_NAME, "h4").text
    company = job_ad.find_element(By.CLASS_NAME, "jix-toolbar-top__company").text
    print(f"Title: {title}, Company: {company}")
