#
import uiautomator2 as u2
import time

import time
import base64
import hashlib
import hmac
import struct
import time
d = u2.connect()

def code_2fa(secret):
    secret = secret.replace(" ", "").upper()
    key = base64.b32decode(secret)
    counter = int(time.time()) // 30
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    number = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(number % 1000000).zfill(6)

#with open(r"LD_Manager\Configs\2fa.txt", encoding="utf-8") as file:
#    secret = file.read().strip()
#
#print(code_2fa(secret))
#

import time
def all_fb(d):



    d(description='Menu').click(timeout=5)
    d(resourceId='mp_location_picker_nav').click(timeout=5)
    d(description='Location').click(timeout=5)
    d(description='Sell').click(timeout=5)
    d(description='Explore, Tab, 1 of 2').click(timeout=5)
    d(description='Local, Tab, 2 of 2').click(timeout=5)
    d(description='Tap to view categories and more').click(timeout=5)
    d(description='Inbox').click(timeout=5)
    d(description='Search Marketplace').click(timeout=5)
    d(description='Tap to view your Marketplace account').click(timeout=5)
    d(descriptionMatches='^Home, tab 1 of 6.*').click(timeout=5)
    d(descriptionMatches='^Reels, tab 2 of 6.*').click(timeout=5)
    d(descriptionMatches='^Friends, tab 3 of 6.*').click(timeout=5)
    d(descriptionMatches='^Marketplace, tab 4 of 6.*').click(timeout=5)
    d(descriptionMatches='^Notifications, tab 5 of 6.*').click(timeout=5)
    d(descriptionMatches='^Profile, tab 6 of 6.*').click(timeout=5)

def click_text_and_xpath(device, text_pht, timeout=30):
    end_time = time.time() + timeout
    text_lower = text_pht.lower()
    xpath = f'//*[translate(@text, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")="{text_lower}" or translate(@content-desc, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")="{text_lower}"]'
    while time.time() < end_time:
        try:
            if device(text=text_pht).exists:
                time.sleep(1)
                device(text=text_pht).click()
                return True
            if device.xpath(xpath).exists:
                time.sleep(1)
                device.xpath(xpath).click()
                return True
        except Exception:
            pass
        time.sleep(0.2)
    return False


def click_optional_text(device, label, wait_sec=1.0):
    if device(textMatches=f"(?i)^{label}$").exists:
        device(textMatches=f"(?i)^{label}$").click(timeout=4)
        time.sleep(wait_sec)
        return True
    return False


def send_keys_with_delay(device, text, delay=0.03, clear_first=False):
    value = str(text)
    if not value:
        return False
    try:
        if clear_first:
            device.clear_text()
        for char in value:
            device.send_keys(char)
            time.sleep(delay)
        return True
    except Exception as e:
        print(f"[Error] Send keys failed: {e}")
        return False


def click_and_send(device, label, text, delay=0.03, timeout=30):
    if not click_text_and_xpath(device, label, timeout=timeout):
        return False
    time.sleep(0.5)
    return send_keys_with_delay(device, text, delay=delay)


def open_settings_from_menu(device):
    collapsed = device.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]')
    expanded = device.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]')
    settings = device.xpath('//*[@text="Settings"]')
    if not settings.exists and collapsed.exists:
        collapsed.click(timeout=8)
        time.sleep(2)
    if settings.exists or expanded.exists:
        settings.click(timeout=10)
        time.sleep(2)
        return True
    return False


def add_gmail_flow(device, email_value="codecoka+6tytyrtytry@yandex.com", confirm_code="037533", max_back=5):
    for _ in range(max_back):
        if device(descriptionMatches="^Marketplace, tab 4 of 6.*").exists:
            device(descriptionMatches="^Marketplace, tab 4 of 6.*").click(timeout=3)
            time.sleep(1)
            click_text_and_xpath(device, "Menu", timeout=10)
            open_settings_from_menu(device)
            click_text_and_xpath(device, "Search settings", timeout=10)
            click_and_send(device, "Search settings", "cont", delay=0.05, timeout=10)
            time.sleep(2)
            click_text_and_xpath(device, "Personal details", timeout=10)
            if device(textContains="@gmail.com").exists:
                device(textContains="@gmail.com").click(timeout=8)
                time.sleep(2)
                click_text_and_xpath(device, "Add new contact info", timeout=10)
                click_text_and_xpath(device, "Add email", timeout=10)
                click_and_send(device, "Enter email", email_value, delay=0.04, timeout=10)
                click_text_and_xpath(device, "Next", timeout=10)
                time.sleep(2)
                click_and_send(device, "Enter confirmation code", confirm_code, delay=0.05, timeout=10)
                click_text_and_xpath(device, "Next", timeout=10)
            return True
        device.press("back")
        time.sleep(1)
    return False


def run_profile_setup(d, city_query="Los Angeles"):
   # click_text_and_xpath(d, "Add picture")
    click_optional_text(d, "Allow access")
    click_optional_text(d, "Allow")
    click_text_and_xpath(d, "SAVE")
    click_text_and_xpath(d, "Next")
    time.sleep(20)
    click_and_send(d, "Select a location", city_query)
    click_text_and_xpath(d, "South Los Angeles, California")
    click_text_and_xpath(d, "Save")
    click_and_send(d, "Select a location", city_query)
    click_text_and_xpath(d, "Los Angeles, California")
    click_text_and_xpath(d, "Save")
    click_and_send(d, "Search for a school", city_query)
    click_text_and_xpath(d, "University High School (Los Angeles, California)")
    click_text_and_xpath(d, "Save")
    click_and_send(d, "Search for a college", city_query)
    click_text_and_xpath(d, "California State University, Los Angeles")
    click_text_and_xpath(d, "Save")
    click_and_send(d, "Search for a company", city_query)
    click_text_and_xpath(d, "Los Angeles Times")
    click_text_and_xpath(d, "Save")
    click_text_and_xpath(d, "Add cover photo")
    click_optional_text(d, "Allow access")
    click_optional_text(d, "Allow")
    click_text_and_xpath(d, "Skip")
    click_text_and_xpath(d, "View your profile")
#run_profile_setup(d)

def Delete_gmail(d):

    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)

    time.sleep(2)

    d(description='Menu').click(timeout=5)
    time.sleep(2)

    if d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').exists:
        print('1')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)

    if d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').exists:
        print('2')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)


    d(text="Search settings").click(timeout=6)
    time.sleep(1.5)

    d.send_keys("cont", clear=True)
    time.sleep(3)

    d(text="Personal details").click(timeout=8)
    time.sleep(2)

    d(textContains="@yandex.com").click(timeout=8)
    time.sleep(2)

    d(text='Add or edit contact info').click(timeout=8)
    time.sleep(2)
    d(textContains="+855").click(timeout=8)

    time.sleep(2)
    d(text="Delete mobile number").click(timeout=8)
    time.sleep(2)

    d(resourceId="android:id/button1").click(timeout=8)
    time.sleep(2)

    d(textContains="@gmail.com").click(timeout=8)
    time.sleep(2)
    d(text="Delete email").click()
    time.sleep(2)

    d(resourceId="android:id/button1").click()
    time.sleep(2)
    d(text="Password").click()
    time.sleep(2)

    d.send_keys("#ZoSkJZJ#704", clear=True)
    time.sleep(2)
    d(text="Continue").click()
    time.sleep(2)



    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)

    d.press("back")
    time.sleep(1)

    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)

def add_facebook_email(d):

    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)
    time.sleep(2)


    d(description='Menu').click(timeout=5)
    time.sleep(2)

    if d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').exists:
        print('1')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)

    if d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').exists:
        print('2')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)


    d(text="Search settings").click(timeout=6)
    time.sleep(1.5)

    d.send_keys("cont", clear=True)
    time.sleep(3)

    d(text="Personal details").click(timeout=8)
    time.sleep(2)

    d(textContains="@gmail.com").click(timeout=8)
    time.sleep(2)

    d(text="Add new contact info").click(timeout=8)
    time.sleep(2)

    d(text="Add email").click(timeout=8)
    time.sleep(2)

    d(text="Enter email").click(timeout=8)
    time.sleep(1)

    d.send_keys("codecoka+6tytyrtytry@yandex.com", clear=True)
    time.sleep(1)

    d(text="Next").click(timeout=8)
    d(text="Enter confirmation code").click(timeout=5)
    time.sleep(2)

    d.send_keys("037533", clear=True)
    d(text="Next").click(timeout=5)







def settings1(d, search_text="2Fa"):
    collapsed_xpath = '//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]'
    expanded_xpath = '//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]'
    settings_xpath = '//*[@text="Settings"]'
    d.swipe(125, 150, 125, 410, 0.25)
    time.sleep(0.5)
    d(description='Menu').click(timeout=5)
    time.sleep(2)
    d.swipe(125, 410, 125, 150, 0.25)
    time.sleep(0.5)
    if d.xpath(collapsed_xpath).exists:
        print('1')
        d.xpath(collapsed_xpath).click()
        d.xpath(settings_xpath).click(timeout=6)
    elif d.xpath(expanded_xpath).exists:
        print('2')
        d.xpath(expanded_xpath).click()
        time.sleep(0.5)
        d.xpath(collapsed_xpath).click()
        d.xpath(settings_xpath).click(timeout=6)
    else:
        print('3')
        d.xpath(settings_xpath).click(timeout=6)
    d(text="Search settings").click(timeout=6)
    time.sleep(1.5)
    d.send_keys(search_text, clear=True)
    time.sleep(3)
def settings(Search = "2Fa"):

    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)
    d.swipe(125, 150, 125, 410, 0.08)


    d(description='Menu').click(timeout=5)
    time.sleep(2)
    d.swipe(125, 410, 125, 150, 0.25)

    if d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').exists:
        print('1')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)

    elif d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').exists:
        print('2')
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is expanded. Double-tap to collapse the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@content-desc="Settings and privacy, header. Section is collapsed. Double-tap to expand the section."]/android.view.ViewGroup[1]').click()
        d.xpath('//*[@text="Settings"]').click(timeout=6)


    d(text="Search settings").click(timeout=6)
    time.sleep(1.5)

    d.send_keys(Search, clear=True)
    time.sleep(3)


def set_marketplace_location(device, city_query="Los Angeles", delay=0.03):
    nav = device(resourceId="mp_location_picker_nav")
    if nav.exists:
        nav.click(timeout=8)
        time.sleep(1.5)
    if d(descriptionMatches="^Marketplace, tab 4 of 6.*").exists:
        d(descriptionMatches="^Marketplace, tab 4 of 6.*").click(timeout=3)

    search_btn = device(description="Search")
    if search_btn.exists:
        search_btn.click(timeout=8)
        time.sleep(1.5)
    allow_text = device(text="Allow")
    if allow_text.exists:
        allow_text.click(timeout=5)
        time.sleep(1)
    perm_btn = device(resourceId="com.android.packageinstaller:id/permission_allow_button")
    if perm_btn.exists:
        perm_btn.click(timeout=5)
        time.sleep(1)
    perm_regex = device(resourceIdMatches=".*:id/permission_allow(_foreground_only)?_button")
    if perm_regex.exists:
        perm_regex.click(timeout=5)
        time.sleep(1)
    input_box = device(resourceId="abstract_typeahead_text_input")
    if input_box.exists:
        input_box.click(timeout=8)
        time.sleep(0.5)
        send_keys_with_delay(device, city_query, delay=delay, clear_first=True)
        time.sleep(1.5)
    apply_btn = device(text="Apply")
    if apply_btn.exists:
        apply_btn.click(timeout=8)
        time.sleep(2)
        return True
    return False
def Fa2(d):
    settings(Search = "2Fa")


    d(text="Two-factor authentication").click()
    time.sleep(2)

    d(text="Get started").click()
    time.sleep(2)

    d(text="Next").click()

    time.sleep(2)
    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)
    d.press("back")
    time.sleep(1)

def Create_Page(d):


    d(description='Menu').click(timeout=5)
    d(text='Create Facebook Page').click(timeout=5)
    d(text="Next").click()
    time.sleep(2)

    d(text="Page name").click(timeout=8)
    time.sleep(0.5)
    send_keys_with_delay(d, "My Page Name", delay=0.04, clear_first=True)
    time.sleep(0.5)
    d(text="Next").click(timeout=8)
    time.sleep(2)

    d(text="Search category").click(timeout=8)
    time.sleep(0.5)
    send_keys_with_delay(d, "Digital creator", delay=0.04, clear_first=True)
    time.sleep(1.5)
    d(text="Digital creator").click(timeout=8)
    time.sleep(2)
    d(text="Create a Page").click(timeout=10)
    time.sleep(2)

    d(text="Next").click()
    time.sleep(2)

    d(text='Bio').click()
    d.send_keys("Welcome to my page", clear=True)
    time.sleep(2)

    d(text='Website').click()
    d.send_keys("https://www.facebook.com", clear=True)

    d(text='Email').click()
    d.send_keys("sophal6779@gmail.com", clear=True)






    d.swipe(125, 410, 125, 150, 0.25)



    d(text='Phone number').click()
    d.send_keys("+85597456544", clear=True)

    d(text='Address').click()
    d.send_keys("Los Angeles", clear=True)

    d(text="City/Town").click()
    time.sleep(3)
    d(text="Search city/town").click()
    time.sleep(1)

    d.send_keys("Los Angeles", clear=True)
    time.sleep(1)

    d(text="Los Angeles, California").click()
    time.sleep(1)

    d(text='ZIP code').click()
    d.send_keys("90001", clear=True)
    time.sleep(3)

    d(text='Next').click()
    time.sleep(3)

    d(text='Next').click()

    time.sleep(3)

    d(text='Next').click()

    time.sleep(3)

    d(text='Next').click()

    time.sleep(3)

    d(text='Next').click()

    time.sleep(3)

    d(text='Next').click()
    time.sleep(3)

    d(text="Go to Feed").click()
    time.sleep(3)

    d(text="Done").click()



def PublicFB(d):

    settings1(d,search_text = "Default")
    time.sleep(3)


    d(text="Default audience settings").click()
    time.sleep(3)

    d(text="Public").click()
    time.sleep(3)
    d(text='Next').click()
    time.sleep(3)

    d(text="Confirm").click()
    time.sleep(3)

    d(text="Done").click()
    time.sleep(3)



    
def post_with_location(d, text_body="Hello", location_query="Los Angeles", location_text="Los Angeles, Beverly Hills"):
    d(text="What's on your mind?").click(timeout=8)
    time.sleep(1)
    d.send_keys(text_body, clear=True)
    d(text="Location").click(timeout=8)
    d(text="Search").click(timeout=8)
    time.sleep(1)
    d.send_keys(location_query, clear=True)
    time.sleep(2.5)
    d(textContains=location_text).click(timeout=10)
    next_btn = d.xpath('//*[@content-desc="Next"]/android.view.ViewGroup[1]')
    if next_btn.wait(timeout=6):
        next_btn.click()
    else:
        d(description="Next").click(timeout=6)
    d(text="Post").click(timeout=8)
post_with_location(d, text_body="Testing post", location_query="Los Angeles", location_text="Los Angeles, Beverly Hills")

