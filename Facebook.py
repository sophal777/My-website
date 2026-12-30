import re
import subprocess
import threading
import time
import xml.etree.ElementTree as ET

adb_path = r"C:\platform-tools\adb.exe"


class Facebook:
    def create_account(self, ID, first_name, last_name, are, gender, phone, password, email, code):
        self.click_text_and_xpath(ID, "Create new account", timeout=60)
        self.click_text_and_xpath(ID, "Get started")
        self.click_text_and_xpath(ID, "ALLOW")
        self.click_and_send(ID, "First name", first_name)
        self.click_and_send(ID, "Last name", last_name)
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Age", are)
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, gender)
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Mobile number", phone)
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Password", password)
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "I agree")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "I didn't get the code")
        self.click_text_and_xpath(ID, "Confirm by email")
        self.click_and_send(ID, "Email", email)
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Confirmation code", code)
        self.click_text_and_xpath(ID, "Next")

    def login_account(self, ID, uid, password):
        self.click_text_and_xpath(ID, "I already have a profile")
        self.click_and_send(ID, "Mobile number or email", uid)
        self.click_and_send(ID, "Password", password)
        self.click_text_and_xpath(ID, "Log in")

    def complete_profile(self, ID, first_name, last_name):
        self.click_text_and_xpath(ID, "Menu")
        self.click_text_and_xpath(ID, first_name + " " + last_name + ", see your profile")
        self.click_text_and_xpath(ID, "Add picture")
        self.click_text_and_xpath(ID, "Allow access")
        self.click_text_and_xpath(ID, "Allow")
        self.click_text_and_xpath(ID, "SAVE")
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Select a location", "Los Angeles")
        self.click_text_and_xpath(ID, "South Los Angeles, California")
        self.click_text_and_xpath(ID, "Save")
        self.click_and_send(ID, "Select a location", "Los Angeles")
        self.click_text_and_xpath(ID, "Los Angeles, California")
        self.click_text_and_xpath(ID, "Save")
        self.click_and_send(ID, "Search for a school", "Los Angeles")
        self.click_text_and_xpath(ID, "University High School (Los Angeles, California)")
        self.click_text_and_xpath(ID, "Save")
        self.click_and_send(ID, "Search for a college", "Los Angeles")
        self.click_text_and_xpath(ID, "California State University, Los Angeles")
        self.click_text_and_xpath(ID, "Save")
        self.click_and_send(ID, "Search for a company", "Los Angeles")
        self.click_text_and_xpath(ID, "Los Angeles Times")
        self.click_text_and_xpath(ID, "Save")
        self.click_text_and_xpath(ID, "Add cover photo")
        self.click_text_and_xpath(ID, "Skip")
        self.click_text_and_xpath(ID, "View your profile")
        self.click_text_and_xpath(ID, "You're all done!")

    def add_new_email(self, ID, old_email, new_email, code, delete_code):
        self.click_text_and_xpath(ID, "Menu")
        self.click_text_and_xpath(ID, "Settings and privacy")
        self.click_text_and_xpath(ID, "Settings")
        self.click_and_send(ID, "Search settings", "Contact")
        self.click_text_and_xpath(ID, "Personal details")
        self.click_text_and_xpath(ID, old_email)
        self.click_text_and_xpath(ID, "Add new contact info")
        self.click_text_and_xpath(ID, "Add email")
        self.click_and_send(ID, "Enter email", new_email)
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Enter confirmation code", code)
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Personal details")
        self.click_text_and_xpath(ID, new_email)
        self.click_text_and_xpath(ID, old_email)
        self.click_text_and_xpath(ID, "Delete email")
        self.click_and_send(ID, "Confirmation code", delete_code)
        self.click_text_and_xpath(ID, "Next")

    def open_two_factor(self, ID):
        self.click_text_and_xpath(ID, "Menu")
        self.click_text_and_xpath(ID, "Settings and privacy")
        self.click_text_and_xpath(ID, "Settings")
        self.click_and_send(ID, "Search settings", "2fa")
        self.click_text_and_xpath(ID, "Two-factor authentication")

    def set_marketplace_location(self, ID):
        self.click_text_and_xpath(ID, "Marketplace, tab 4 of 6")
        self.click_text_and_xpath(ID, "Search")
        self.click_text_and_xpath(ID, "Allow")
        self.click_and_send(ID, "Los Angeles", "Los Angeles")
        self.click_text_and_xpath(ID, "Apply")
        self.click_text_and_xpath(ID, "Home, tab 1 of 6")

    def post_location(self, ID):
        self.click_text_and_xpath(ID, "What's on your mind?")
        self.click_text_and_xpath(ID, "Location")
        self.click_and_send(ID, "Search", "Los Angeles")
        self.click_text_and_xpath(ID, "Los Angeles, Beverly Hills")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Post")

    def create_page(self, ID, first_name, last_name):
        self.click_text_and_xpath(ID, "Menu")
        self.click_text_and_xpath(ID, "Create a new Page")
        self.click_text_and_xpath(ID, "Next")
        self.click_and_send(ID, "Page name", "California Life Daily")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Digital creator")
        self.click_text_and_xpath(ID, "Musician/band")
        self.click_text_and_xpath(ID, "Create a Page")
        self.click_and_send(ID, "Bio", "Sharing daily life, beautiful places, and interesting moments from Los Angeles, California.")
        self.click_and_send(ID, "Website", "https://www.losangelesdailylife.com")
        self.click_and_send(ID, "Email", "losangelesdailylife@gmail.com")
        self.click_and_send(ID, "Phone number", "+1 213-555-0147")
        self.click_and_send(ID, "Address", "123 Main Street")
        self.click_text_and_xpath(ID, "City/Town")
        self.click_and_send(ID, "Search city/town", "Los Angeles, California")
        self.click_text_and_xpath(ID, "Los Angeles, California")
        self.click_and_send(ID, "ZIP code", "90012")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Next")
        self.click_text_and_xpath(ID, "Skip")
        self.click_text_and_xpath(ID, "Skip")
        self.click_text_and_xpath(ID, "Skip")
        self.click_text_and_xpath(ID, "Done")
        self.click_text_and_xpath(ID, "Menu")
        self.click_text_and_xpath(ID, first_name + " " + last_name + ", switch into your profile")

    def open_app(self, ID, package_name):
        output = self.adb_shell(ID, ["monkey", "-p", package_name, "-c", "android.intent.category.LAUNCHER", "1"])
        return "Events injected: 1" in output

    def close_app(self, ID, package_name):
        self.adb_shell(ID, ["am", "force-stop", package_name])
        return True

    def clear_data(self, ID, package_name):
        output = self.adb_shell(ID, ["pm", "clear", package_name])
        return "Success" in output

    def check_text(self, ID, *texts, timeout=10):
        end_time = time.time() + timeout
        while time.time() < end_time:
            try:
                root = ET.fromstring(self.dump_xml(ID))
                for node in root.iter("node"):
                    if node.get("text", "") in texts or node.get("content-desc", "") in texts:
                        return True
            except Exception:
                pass
            time.sleep(0.2)
        return False

    def get_all_text(self, ID):
        texts = []
        try:
            root = ET.fromstring(self.dump_xml(ID))
            for node in root.iter("node"):
                for value in [node.get("text", ""), node.get("content-desc", "")]:
                    if value and value not in texts:
                        texts.append(value)
        except Exception:
            pass
        return texts

    def swipe(self, ID, x1, y1, x2, y2, duration=500):
        self.adb_shell(ID, ["input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)])

    def press_back(self, ID):
        self.adb_shell(ID, ["input", "keyevent", "4"])

    def press_home(self, ID):
        self.adb_shell(ID, ["input", "keyevent", "3"])

    def press_enter(self, ID):
        self.adb_shell(ID, ["input", "keyevent", "66"])

    def adb_shell(self, ID, args):
        device = f"emulator-{5554 + ID * 2}"
        result = subprocess.run([adb_path, "-s", device, "shell"] + args, capture_output=True, text=True, timeout=30)
        return result.stdout

    def dump_xml(self, ID):
        self.adb_shell(ID, ["uiautomator", "dump", "/sdcard/window_dump.xml"])
        return self.adb_shell(ID, ["cat", "/sdcard/window_dump.xml"])

    def tap(self, ID, x, y):
        self.adb_shell(ID, ["input", "tap", str(x), str(y)])

    def click_text_and_xpath(self, ID, text_pht, timeout=10):
        end_time = time.time() + timeout
        while time.time() < end_time:
            try:
                root = ET.fromstring(self.dump_xml(ID))
                for node in root.iter("node"):
                    text = node.get("text", "")
                    desc = node.get("content-desc", "")
                    if text == text_pht or desc == text_pht or text.lower() == text_pht.lower() or desc.lower() == text_pht.lower():
                        bounds = node.get("bounds", "")
                        numbers = [int(number) for number in re.findall(r"\d+", bounds)]
                        if len(numbers) == 4:
                            x = (numbers[0] + numbers[2]) // 2
                            y = (numbers[1] + numbers[3]) // 2
                            time.sleep(1)
                            self.tap(ID, x, y)
                            return True
            except Exception:
                pass
            time.sleep(0.2)
        return False

    def click_text(self, ID, text, timeout=60):
        return self.click_text_and_xpath(ID, text, timeout=timeout)

    def click_and_send(self, ID, text_pht, value, timeout=10, delay=0.1):
        if self.click_text_and_xpath(ID, text_pht, timeout=timeout):
            self.send_keys_with_delay(ID, value, delay=delay)
            return True
        return False

    def send_keys_with_delay(self, ID, text: str, delay: float = 0.1):
        try:
            for char in str(text):
                if char == " ":
                    char = "%s"
                elif char in '&<>()|;*~"\'`$\\!#{}[]':
                    char = "\\" + char
                self.adb_shell(ID, ["input", "text", char])
                time.sleep(delay)
        except Exception as error:
            print("Error sending keys:", error)


facebook = Facebook()
devices = []
otp_lock = threading.Lock()
otp_event = threading.Event()
otp_done = 0
otp_success = 0


def phone_task():
    print("Open phone OTP")


def wait_otp(success=False):
    global otp_done, otp_success
    with otp_lock:
        otp_done += 1
        if success:
            otp_success += 1
        last = otp_done == len(devices)
    if last:
        if otp_success > 0:
            phone_task()
        otp_event.set()
    else:
        otp_event.wait()


def task(ID):
    print(ID)


threads = []

for ID in devices:
    thread = threading.Thread(target=task, args=(ID,))
    threads.append(thread)
    thread.start()
    time.sleep(1)

for thread in threads:
    thread.join()
