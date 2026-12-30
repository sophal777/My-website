import ctypes
import json
import os
import random
import re
import shutil
import socket
import subprocess
import threading
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

adb_path = r"C:\platform-tools\adb.exe"
print_enabled = True
_real_print = print


def print(*args, **kwargs):
    if print_enabled:
        _real_print(*args, **kwargs)
base_dir = os.path.dirname(os.path.abspath(__file__))
apk_dir = os.path.join(base_dir, "LD_Manager", "APK")
backup_dir = os.path.join(base_dir, "LD_Manager", "Backup")
device_file = os.path.join(base_dir, "LD_Manager", "device.txt")
cpu = "2"
memory = "2048"
resolution = "250,500,120"
DEFAULT_SETTINGS = {"cpu": 2, "memory": 2048, "width": 250, "height": 500, "dpi": 120}
CITY_DB = {
    "phnom penh": {"coord": (11.5564, 104.9282), "tz": "Asia/Phnom_Penh"},
    "siem reap": {"coord": (13.3671, 103.8448), "tz": "Asia/Phnom_Penh"},
    "bangkok": {"coord": (13.7563, 100.5018), "tz": "Asia/Bangkok"},
    "new york": {"coord": (40.7128, -74.0060), "tz": "America/New_York"},
    "tokyo": {"coord": (35.6762, 139.6503), "tz": "Asia/Tokyo"},
    "london": {"coord": (51.5074, -0.1278), "tz": "Europe/London"},
    "los angeles": {"coord": (34.0522, -118.2437), "tz": "America/Los_Angeles"},
    "san francisco": {"coord": (37.7749, -122.4194), "tz": "America/Los_Angeles"},
    "seattle": {"coord": (47.6062, -122.3321), "tz": "America/Los_Angeles"},
    "las vegas": {"coord": (36.1699, -115.1398), "tz": "America/Los_Angeles"},
    "phoenix": {"coord": (33.4484, -112.0740), "tz": "America/Phoenix"},
    "denver": {"coord": (39.7392, -104.9903), "tz": "America/Denver"},
    "dallas": {"coord": (32.7767, -96.7970), "tz": "America/Chicago"},
    "houston": {"coord": (29.7604, -95.3698), "tz": "America/Chicago"},
    "chicago": {"coord": (41.8781, -87.6298), "tz": "America/Chicago"},
    "miami": {"coord": (25.7617, -80.1918), "tz": "America/New_York"},
    "atlanta": {"coord": (33.7490, -84.3880), "tz": "America/New_York"},
    "boston": {"coord": (42.3601, -71.0589), "tz": "America/New_York"},
    "washington": {"coord": (38.9072, -77.0369), "tz": "America/New_York"},
    "toronto": {"coord": (43.6532, -79.3832), "tz": "America/Toronto"},
    "vancouver": {"coord": (49.2827, -123.1207), "tz": "America/Vancouver"},
    "mexico city": {"coord": (19.4326, -99.1332), "tz": "America/Mexico_City"},
    "sao paulo": {"coord": (-23.5505, -46.6333), "tz": "America/Sao_Paulo"},
    "paris": {"coord": (48.8566, 2.3522), "tz": "Europe/Paris"},
    "berlin": {"coord": (52.5200, 13.4050), "tz": "Europe/Berlin"},
    "madrid": {"coord": (40.4168, -3.7038), "tz": "Europe/Madrid"},
    "rome": {"coord": (41.9028, 12.4964), "tz": "Europe/Rome"},
    "amsterdam": {"coord": (52.3676, 4.9041), "tz": "Europe/Amsterdam"},
    "moscow": {"coord": (55.7558, 37.6173), "tz": "Europe/Moscow"},
    "dubai": {"coord": (25.2048, 55.2708), "tz": "Asia/Dubai"},
    "mumbai": {"coord": (19.0760, 72.8777), "tz": "Asia/Kolkata"},
    "delhi": {"coord": (28.6139, 77.2090), "tz": "Asia/Kolkata"},
    "singapore": {"coord": (1.3521, 103.8198), "tz": "Asia/Singapore"},
    "kuala lumpur": {"coord": (3.1390, 101.6869), "tz": "Asia/Kuala_Lumpur"},
    "jakarta": {"coord": (-6.2088, 106.8456), "tz": "Asia/Jakarta"},
    "manila": {"coord": (14.5995, 120.9842), "tz": "Asia/Manila"},
    "ho chi minh": {"coord": (10.8231, 106.6297), "tz": "Asia/Ho_Chi_Minh"},
    "hanoi": {"coord": (21.0278, 105.8342), "tz": "Asia/Ho_Chi_Minh"},
    "vientiane": {"coord": (17.9757, 102.6331), "tz": "Asia/Vientiane"},
    "yangon": {"coord": (16.8409, 96.1735), "tz": "Asia/Yangon"},
    "hong kong": {"coord": (22.3193, 114.1694), "tz": "Asia/Hong_Kong"},
    "taipei": {"coord": (25.0330, 121.5654), "tz": "Asia/Taipei"},
    "shanghai": {"coord": (31.2304, 121.4737), "tz": "Asia/Shanghai"},
    "beijing": {"coord": (39.9042, 116.4074), "tz": "Asia/Shanghai"},
    "seoul": {"coord": (37.5665, 126.9780), "tz": "Asia/Seoul"},
    "osaka": {"coord": (34.6937, 135.5023), "tz": "Asia/Tokyo"},
    "sydney": {"coord": (-33.8688, 151.2093), "tz": "Australia/Sydney"},
    "melbourne": {"coord": (-37.8136, 144.9631), "tz": "Australia/Melbourne"},
    "auckland": {"coord": (-36.8485, 174.7633), "tz": "Pacific/Auckland"},
    "cairo": {"coord": (30.0444, 31.2357), "tz": "Africa/Cairo"},
    "lagos": {"coord": (6.5244, 3.3792), "tz": "Africa/Lagos"},
    "johannesburg": {"coord": (-26.2041, 28.0473), "tz": "Africa/Johannesburg"},
}
models = [
    ("samsung", "SM-S928B"),
    ("samsung", "SM-S918B"),
    ("samsung", "SM-F946B"),
    ("XIAOMI", "23127PN0CC"),
    ("XIAOMI", "2509FPN0BC"),
    ("Google", "Pixel 9 Pro XL"),
    ("samsung", "SM-S911B"),
    ("samsung", "SM-S916B"),
    ("samsung", "SM-S921B"),
    ("samsung", "SM-S926B"),
    ("samsung", "SM-A546B"),
    ("samsung", "SM-A356B"),
    ("samsung", "SM-A256B"),
    ("samsung", "SM-M346B"),
    ("samsung", "SM-F731B"),
    ("XIAOMI", "23049PCD8G"),
    ("XIAOMI", "2312DRA50G"),
    ("XIAOMI", "24030PN60G"),
    ("XIAOMI", "2210132G"),
    ("Redmi", "23124RA7EO"),
    ("Redmi", "23090RA98G"),
    ("Redmi", "23117RA68G"),
    ("POCO", "2311DRK48G"),
    ("POCO", "24069PC21G"),
    ("Google", "Pixel 8 Pro"),
    ("Google", "Pixel 8"),
    ("Google", "Pixel 7 Pro"),
    ("Google", "Pixel 7"),
    ("Google", "Pixel 6a"),
    ("OnePlus", "CPH2581"),
    ("OnePlus", "CPH2449"),
    ("OnePlus", "NE2213"),
    ("OPPO", "CPH2603"),
    ("OPPO", "CPH2487"),
    ("vivo", "V2312"),
    ("vivo", "V2250"),
    ("realme", "RMX3840"),
    ("realme", "RMX3785"),
    ("HONOR", "ELI-NX9"),
    ("HONOR", "MAG-AN00"),
    ("HUAWEI", "ALN-AL00"),
    ("HUAWEI", "BRA-AL00"),
    ("motorola", "XT2301-5"),
    ("motorola", "XT2241-1"),
    ("Sony", "XQ-DQ72"),
    ("Sony", "XQ-CT72"),
]
ld_index = 0
name = ""
status = "Stopped"
adb_name = ""
size = ""
dpi = ""
model = "-"
cpu_ram = "-"
imei = "-"
android_id = "-"
android = "-"
ip = "-"
timezone = "-"
disk = "-"


class ADB:
    def __init__(self, ID):
        self.ID = ID
        self.adb_path = adb_path

    def run(self, *args, timeout=10):
        result = subprocess.run([self.adb_path, "-s", self.ID] + list(args), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return result.stdout.strip()


class SearchDevice:
    def __init__(self):
        self.adb_path = adb_path

    def show_lines(self, lines):
        pass

    def run_adb(self, args, timeout=10):
        try:
            result = subprocess.run([self.adb_path] + args, capture_output=True, text=True, timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
            return (result.stdout + result.stderr).strip()
        except subprocess.TimeoutExpired:
            return "timeout: " + " ".join(args)

    def get_local_ip(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("8.8.8.8", 80))
        local_ip = sock.getsockname()[0]
        sock.close()
        return local_ip

    def check_ping(self, ip):
        result = subprocess.run(["ping", "-n", "1", "-w", "200", ip], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        if "TTL=" in result.stdout:
            return ip
        return ""

    def find_alive_ips(self, prefix, local_ip):
        ips = []
        for number in range(1, 255):
            ips.append(prefix + str(number))
        alive = []
        with ThreadPoolExecutor(max_workers=100) as executor:
            results = executor.map(self.check_ping, ips)
            for ip in results:
                if ip != "" and ip not in alive:
                    alive.append(ip)
        arp_result = subprocess.run(["arp", "-a"], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        for ip in re.findall(r"\d+\.\d+\.\d+\.\d+", arp_result.stdout):
            if ip.startswith(prefix) and ip not in alive:
                alive.append(ip)
        if local_ip in alive:
            alive.remove(local_ip)
        gateway = prefix + "1"
        if gateway in alive:
            alive.remove(gateway)
        alive.sort()
        return alive

    def check_port(self, address):
        ip, port = address
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.15)
        result = sock.connect_ex((ip, port))
        sock.close()
        if result == 0:
            return port
        return 0

    def find_open_ports(self, ip):
        addresses = []
        for port in range(30000, 61001):
            addresses.append((ip, port))
        open_ports = []
        with ThreadPoolExecutor(max_workers=500) as executor:
            results = executor.map(self.check_port, addresses)
            for port in results:
                if port != 0:
                    open_ports.append(port)
        return open_ports

    def save_address(self, address):
        os.makedirs(os.path.dirname(device_file), exist_ok=True)
        with open(device_file, "w", encoding="utf-8") as file:
            file.write(address)

    def search(self, mode="Both"):
        lines = ["Search mode: " + mode]
        addresses = []
        if mode != "ADB" and os.path.exists(device_file):
            with open(device_file, encoding="utf-8") as file:
                saved_address = file.read().strip()
            if saved_address != "":
                lines.append("Try saved address: " + saved_address)
                self.show_lines(lines)
                connect_output = self.run_adb(["connect", saved_address], timeout=3)
                lines.append(connect_output)
                if "connected to" in connect_output:
                    addresses.append(saved_address)
                else:
                    self.run_adb(["disconnect", saved_address], timeout=5)
        if mode != "ADB" and len(addresses) == 0:
            lines.append("Searching phone by WiFi...")
            self.show_lines(lines)
            mdns_output = self.run_adb(["mdns", "services"], timeout=5)
            for line in mdns_output.splitlines():
                if "_adb-tls-connect._tcp" in line or "_adb._tcp" in line:
                    match = re.search(r"\d+\.\d+\.\d+\.\d+:\d+", line)
                    if match and match.group() not in addresses:
                        addresses.append(match.group())
        if mode != "ADB" and len(addresses) == 0:
            local_ip = self.get_local_ip()
            prefix = ".".join(local_ip.split(".")[:3]) + "."
            lines.append("mdns not found. Scanning network " + prefix + "x")
            lines.append("PC IP: " + local_ip)
            self.show_lines(lines)
            alive_ips = self.find_alive_ips(prefix, local_ip)
            lines.append("Found IPs: " + ", ".join(alive_ips))
            self.show_lines(lines)
            for ip in alive_ips:
                lines.append("Scanning ports: " + ip)
                self.show_lines(lines)
                open_ports = self.find_open_ports(ip)
                for port in open_ports:
                    address = ip + ":" + str(port)
                    lines.append("Try connect: " + address)
                    self.show_lines(lines)
                    connect_output = self.run_adb(["connect", address], timeout=2)
                    lines.append(connect_output)
                    if "connected to" in connect_output:
                        addresses.append(address)
                        break
                    self.run_adb(["disconnect", address], timeout=5)
                    lines.append("Removed wrong port: " + address)
                if len(addresses) > 0:
                    break
        for address in addresses:
            if "Try connect: " + address not in lines and "Try saved address: " + address not in lines:
                lines.append("Found: " + address)
                connect_output = self.run_adb(["connect", address])
                lines.append(connect_output)
            self.save_address(address)
        if mode != "ADB" and len(addresses) == 0:
            lines.append("Phone not found")
        devices = []
        output = self.run_adb(["devices"])
        for line in output.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] != "List":
                serial = parts[0]
                status = parts[1]
                if ":" in serial:
                    kind = "IP / WiFi"
                elif serial.startswith("emulator-"):
                    kind = "LDPlayer / Emulator"
                else:
                    kind = "USB"
                devices.append([serial, status, kind])
        # Condition: if USB device exists, do not show WiFi device in table
        has_usb = False
        for device in devices:
            if device[2] == "USB":
                has_usb = True
        rows = []
        for device in devices:
            if mode == "WiFi" and device[2] != "IP / WiFi":
                continue
            if mode == "ADB" and device[2] == "IP / WiFi":
                continue
            if mode == "Both" and has_usb and device[2] == "IP / WiFi":
                lines.append("Hide WiFi device because USB device exists: " + device[0])
                continue
            rows.append([str(len(rows) + 1), device[0], device[1], device[2]])
        lines.append("")
        lines.append("Devices in table: " + str(len(rows)))
        self.show_lines(lines)
        return rows

def wifi():
    search_device = SearchDevice()
    rows = search_device.search("WiFi")
    for row in rows:
        print(row[1])
    return rows


class LDPlayer:
    def __init__(self, path_LD):
        self.path_LD = path_LD
        self.ldconsole_path = os.path.join(path_LD, "ldconsole.exe")

    def GetConfig(self, index):
        config_file = os.path.join(self.path_LD, "vms", "config", f"leidian{index}.config")
        try:
            with open(config_file, encoding="utf-8") as file:
                return json.load(file)
        except (OSError, ValueError):
            return {}

    def GetModel(self, index):
        config = self.GetConfig(index)
        manufacturer = config.get("propertySettings.phoneManufacturer", "")
        model = config.get("propertySettings.phoneModel", "")
        text = f"{manufacturer} {model}".strip()
        return text if text else "-"

    def GetDeviceInfo(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        try:
            android = adb.run("shell", "getprop", "ro.build.version.release", timeout=5)
            timezone = adb.run("shell", "getprop", "persist.sys.timezone", timeout=5)
            ip_text = "-"
            country_code = ""
            output = adb.run("shell", "curl", "-s", "--max-time", "5", "http://ip-api.com/json", timeout=8)
            try:
                data = json.loads(output)
                ip_text = data.get("query", "-") or "-"
                country_code = data.get("countryCode", "")
                if not timezone:
                    timezone = data.get("timezone", "")
            except ValueError:
                pass
        except Exception:
            return {"android": "-", "ip": "-", "country_code": "", "timezone": "-"}
        return {"android": android if android else "-", "ip": ip_text, "country_code": country_code, "timezone": timezone if timezone else "-"}

    def List(self, index=None):
        result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
        instances = []
        gps_file = os.path.join(base_dir, "LD_Manager", "Configs", "gps.txt")
        gps_data = {}
        if os.path.isfile(gps_file):
            for gps_line in open(gps_file, encoding="utf-8"):
                if "|" in gps_line:
                    gps_index, gps_city = gps_line.strip().split("|", 1)
                    gps_data[gps_index] = gps_city
        for line in result.stdout.splitlines():
            parts = line.split(",")
            if len(parts) < 10:
                continue
            if index is not None and int(parts[0]) != index:
                continue
            ld_index = int(parts[0])
            name = parts[1]
            running = parts[4] == "1"
            adb_name = f"emulator-{5554 + ld_index * 2}"
            size = parts[7] + "x" + parts[8]
            dpi = parts[9]
            model = "-"
            cpu_ram = "-"
            imei = "-"
            android_id = "-"
            android = "-"
            ip = "-"
            country_code = ""
            timezone = "-"
            disk = "-"
            if running:
                config = self.GetConfig(ld_index)
                model = self.GetModel(ld_index)
                cpu_count = config.get("advancedSettings.cpuCount")
                memory_size = config.get("advancedSettings.memorySize")
                cpu_ram = f"{cpu_count} / {memory_size}" if cpu_count and memory_size else "-"
                imei = config.get("propertySettings.phoneIMEI", "-") or "-"
                android_id = config.get("propertySettings.phoneAndroidId", "-") or "-"
                info = self.GetDeviceInfo(ld_index)
                android = info["android"]
                ip = info["ip"]
                country_code = info.get("country_code", "")
                timezone = info["timezone"]
            folder = os.path.join(self.path_LD, "vms", f"leidian{ld_index}")
            total = 0
            for root, dirs, files in os.walk(folder):
                for file_name in files:
                    try:
                        total += os.path.getsize(os.path.join(root, file_name))
                    except OSError:
                        pass
            disk = f"{total / 1024 / 1024 / 1024:.2f} GB"
            instances.append({"index": ld_index, "name": name, "running": running, "adb_name": adb_name, "size": size, "dpi": dpi, "model": model, "cpu_ram": cpu_ram, "imei": imei, "android_id": android_id, "android": android, "ip": ip, "country_code": country_code, "timezone": timezone, "gps": gps_data.get(str(ld_index), "-"), "disk": disk})
            status = "Running" if running else "Stopped"
            if running:
                print(ld_index, "|", name, "|", status, "|", adb_name, "| Disk", disk, "| IP", ip, "| Model", model, "| IMEI", imei, "| Android ID", android_id, "| Android", android, "| Timezone", timezone, "| Size", size, "| CPU/RAM", cpu_ram, "| DPI", dpi)
            else:
                print(ld_index, "|", name, "|", status, "|", adb_name, "| Size", size, "| DPI", dpi)
        return instances

    def Rename(self, index, new_name):
        result = subprocess.run([self.ldconsole_path, "rename", "--index", str(index), "--title", new_name], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(index, "Rename", new_name, result.stdout.strip())
        return result.returncode == 0

    def Delete(self, index):
        subprocess.run([self.ldconsole_path, "quit", "--index", str(index)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
        time.sleep(1)
        result = subprocess.run([self.ldconsole_path, "remove", "--index", str(index)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
        if result.returncode == 0:
            print(index, "Deleted")
            return True
        print(index, "Delete failed")
        return False

    def Start(self, indices):
        if isinstance(indices, int):
            indices = [indices]

        def task(ID, order):
            result = subprocess.run([self.ldconsole_path, "launch", "--index", str(ID)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
            if result.returncode != 0:
                print(ID, "not opened")
                return
            adb = ADB(f"emulator-{5554 + ID * 2}")
            start_time = time.time()
            while time.time() - start_time < 120:
                try:
                    if adb.run("shell", "getprop", "sys.boot_completed", timeout=5) == "1":
                        print(ID, "opened")
                        self.Move(ID, (order % 4) * 297, (order // 4) * 540)
                        return
                except Exception:
                    pass
                time.sleep(2)
            print(ID, "not opened")

        threads = []
        for order, ID in enumerate(indices):
            thread = threading.Thread(target=task, args=(ID, order))
            threads.append(thread)
            thread.start()
            if order < len(indices) - 1:
                time.sleep(5)
        for thread in threads:
            thread.join()

    def Stop(self, index):
        result = subprocess.run([self.ldconsole_path, "quit", "--index", str(index)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
        if result.returncode == 0:
            print(index, "Stopped")
            return True
        print(index, "Stop failed")
        return False

    def Restart(self, indices):
        if isinstance(indices, int):
            indices = [indices]
        for index in indices:
            self.Stop(index)
        time.sleep(1)
        self.Start(indices)

    def OpenManager(self):
        names = ["dnmultiplayer.exe", "ldmultiplayer.exe", "dnplayer.exe"]
        for name in names:
            file = os.path.join(self.path_LD, name)
            if os.path.isfile(file):
                subprocess.Popen([file], cwd=self.path_LD)
                print("Open Manager", file)
                return True
        print("Manager not found", self.path_LD)
        return False

    def Move(self, index, x=0, y=0):
        result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
        for line in result.stdout.splitlines():
            parts = line.split(",")
            if len(parts) < 5 or int(parts[0]) != index:
                continue
            hwnd = int(parts[2])
            if parts[4] != "1" or hwnd == 0:
                print(index, "not running")
                return False
            ok = ctypes.windll.user32.SetWindowPos(hwnd, 0, x, y, 0, 0, 0x0001 | 0x0004)
            print(index, "moved", x, y)
            return bool(ok)
        print(index, "not found")
        return False

    def Create(self, name, count=1):
        indices = []
        for number in range(1, count + 1):
            new_name = name if count == 1 else f"{name}{number}"
            result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
            before = {int(line.split(",")[0]) for line in result.stdout.splitlines() if "," in line}
            result = subprocess.run([self.ldconsole_path, "add", "--name", new_name], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
            new_index = None
            start_time = time.time()
            while time.time() - start_time < 60:
                result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
                for line in result.stdout.splitlines():
                    parts = line.split(",")
                    if len(parts) > 1 and int(parts[0]) not in before and parts[1] == new_name:
                        new_index = int(parts[0])
                        break
                if new_index is not None:
                    break
                time.sleep(2)
            if new_index is None:
                print(new_name, "Create failed")
                continue
            manufacturer, model = random.choice(models)
            subprocess.run([self.ldconsole_path, "modify", "--index", str(new_index), "--cpu", cpu, "--memory", memory, "--resolution", resolution, "--manufacturer", manufacturer, "--model", model, "--imei", "auto", "--androidid", "auto", "--mac", "auto"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
            print(new_index, new_name, "Created", manufacturer, model)
            indices.append(new_index)
        return indices[0] if count == 1 and indices else indices

    def Copy(self, index=None, name=None, count=None):
        if index is None:
            result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
            names = {}
            for line in result.stdout.splitlines():
                parts = line.split(",")
                if len(parts) >= 5:
                    names[int(parts[0])] = parts[1]
                    print(parts[0], "|", parts[1], "|", "Running" if parts[4] == "1" else "Stopped")
            while True:
                choose = input("Choose LD index: ").strip()
                if choose.isdigit() and int(choose) in names:
                    index = int(choose)
                    break
                print("Wrong index, choose again")
        if name is None:
            while True:
                name = input("New name: ").strip()
                if name:
                    break
        if count is None:
            while True:
                choose = input("Count: ").strip()
                if choose.isdigit() and int(choose) >= 1:
                    count = int(choose)
                    break
                print("Wrong count, choose again")
        subprocess.run([self.ldconsole_path, "quit", "--index", str(index)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
        time.sleep(1)
        indices = []
        for number in range(1, count + 1):
            new_name = name if count == 1 else f"{name}{number}"
            result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
            before = [int(line.split(",")[0]) for line in result.stdout.splitlines() if line.strip()]
            subprocess.run([self.ldconsole_path, "copy", "--name", new_name, "--from", str(index)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            new_index = None
            for _ in range(30):
                result = subprocess.run([self.ldconsole_path, "list2"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
                for line in result.stdout.splitlines():
                    parts = line.split(",")
                    if len(parts) >= 2 and int(parts[0]) not in before and parts[1] == new_name:
                        new_index = int(parts[0])
                        break
                if new_index is not None:
                    break
                time.sleep(2)
            if new_index is None:
                print(new_name, "Copy failed")
                continue
            manufacturer, model = random.choice(models)
            subprocess.run([self.ldconsole_path, "modify", "--index", str(new_index), "--manufacturer", manufacturer, "--model", model, "--imei", "auto", "--androidid", "auto"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
            print(new_index, new_name, "Copied from", index, manufacturer, model)
            indices.append(new_index)
        return indices[0] if count == 1 and indices else indices

    def InstallGooglePlay(self, index, percent_callback=None):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        folder = os.path.join(base_dir, "LD_Manager", "GooglePlay")
        os.makedirs(folder, exist_ok=True)
        names = ["GoogleServicesFramework.apk", "GooglePlayServices.apk", "GooglePlayStore.apk"]
        files = [os.path.join(folder, name) for name in names]
        for file in files:
            if not os.path.isfile(file):
                print("Missing", file)
                os.startfile(folder)
                return False
        self.Start(index)
        adb = ADB(f"emulator-{5554 + index * 2}")
        for number, file in enumerate(files, 1):
            print(index, "Installing", os.path.basename(file))
            result = subprocess.run([adb_path, "-s", adb.ID, "install", "-r", file], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            print(result.stdout.strip() or result.stderr.strip())
            if percent_callback:
                percent_callback(number * 100 // len(files))
        print(index, "Google Play Done")
        return True

    def ListAPK(self):
        os.makedirs(apk_dir, exist_ok=True)
        names = []
        for name in sorted(os.listdir(apk_dir)):
            app_dir = os.path.join(apk_dir, name)
            if os.path.isdir(app_dir):
                names.append(name)
            elif name.lower().endswith((".apk", ".apkm", ".xapk")):
                names.append(name)
        return names

    def OpenAPKFolder(self):
        os.makedirs(apk_dir, exist_ok=True)
        os.startfile(apk_dir)
        return apk_dir

    def InstallAPK(self, index, apk_name):
        apk_file = os.path.join(apk_dir, apk_name)
        if not os.path.exists(apk_file):
            print("Missing", apk_file)
            return False
        if os.path.isdir(apk_file):
            apk_files = [os.path.join(apk_file, name) for name in sorted(os.listdir(apk_file)) if name.lower().endswith(".apk")]
        else:
            apk_files = [apk_file]
        if not apk_files:
            print("No APK", apk_file)
            return False
        adb = ADB(f"emulator-{5554 + index * 2}")
        if len(apk_files) > 1:
            result = subprocess.run([adb_path, "-s", adb.ID, "install-multiple", "-r", "-d"] + apk_files, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        else:
            result = subprocess.run([adb_path, "-s", adb.ID, "install", "-r", apk_files[0]], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        text = result.stdout.strip() or result.stderr.strip()
        print("install apk", index, text)
        return "Success" in text

    def InstallAPKOffline(self, index, apk_name):
        apk_file = os.path.join(apk_dir, apk_name)
        if os.path.isdir(apk_file):
            apk_files = [os.path.join(apk_file, name) for name in sorted(os.listdir(apk_file)) if name.lower().endswith(".apk")]
        else:
            apk_files = [apk_file]
        for file in apk_files:
            result = subprocess.run([self.ldconsole_path, "installapp", "--index", str(index), "--filename", file], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            print("installapp", index, os.path.basename(file), result.stdout.strip() or result.stderr.strip())
        return bool(apk_files)

    def ListPackages(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        output = adb.run("shell", "pm", "list", "packages", "-3", timeout=30)
        return sorted(line.replace("package:", "").strip() for line in output.splitlines() if line.startswith("package:"))

    def PullAPK(self, index, package):
        adb = ADB(f"emulator-{5554 + index * 2}")
        output = adb.run("shell", "pm", "path", package, timeout=30)
        paths = [line.replace("package:", "").strip() for line in output.splitlines() if line.startswith("package:")]
        app_dir = os.path.join(apk_dir, package)
        os.makedirs(app_dir, exist_ok=True)
        pulled = 0
        for number, remote_path in enumerate(paths, 1):
            result = subprocess.run([adb_path, "-s", adb.ID, "pull", remote_path, os.path.join(app_dir, f"_{number}.apk")], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            text = result.stdout.strip() or result.stderr.strip()
            print("pull apk", package, text)
            if "1 file pulled" in text:
                pulled += 1
        return bool(paths) and pulled == len(paths)

    def DeleteAPK(self, apk_name):
        apk_path = os.path.join(apk_dir, apk_name)
        if not apk_name or not os.path.exists(apk_path):
            return False
        if os.path.isdir(apk_path):
            shutil.rmtree(apk_path)
        else:
            os.remove(apk_path)
        print("delete apk", apk_name)
        return True

    def Uninstall(self, index, package):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("uninstall", package, timeout=120)
        print("uninstall", index, package, result)
        return "Success" in result

    def CheckApp(self, index, package):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "pm", "path", package)
        if "package:" not in result:
            print(index, package, "Not installed")
            return False
        return True

    def StartApp(self, index, package):
        if not self.CheckApp(index, package):
            return False
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "monkey", "-p", package, "-c", "android.intent.category.LAUNCHER", "1", timeout=30)
        print("StartApp", index, package, result)
        return "Events injected: 1" in result

    def OpenFacebook(self, index):
        return self.StartApp(index, "com.facebook.katana")

    def OpenFacebookLite(self, index):
        return self.StartApp(index, "com.facebook.lite")

    def OpenYouTube(self, index):
        return self.StartApp(index, "com.google.android.youtube")

    def OpenLINE(self, index):
        return self.StartApp(index, "jp.naver.line.android")

    def OpenChrome(self, index):
        return self.StartApp(index, "com.android.chrome")

    def OpenGooglePlay(self, index):
        return self.StartApp(index, "com.android.vending")

    def OpenSettingsApp(self, index):
        return self.StartApp(index, "com.android.settings")

    def ExampleFacebook(self, index):
        if not self.OpenFacebook(index):
            return False
        self.ClickOne(index, "Create new account", "Get started", timeout=60)
        self.ClickXPath(index, '//*[contains(@resource-id,"permission_allow")]', timeout=6)

    def ExampleFacebookLite(self, index):
        if not self.OpenFacebookLite(index):
            return False
        self.ClickOne(index, "Create new account", "Get started", timeout=60)

    def ExampleYouTube(self, index):
        if not self.OpenYouTube(index):
            return False
        self.CheckText(index, "Home", timeout=60)
        self.ClickText(index, "Search", timeout=10)

    def ExampleLINE(self, index):
        if not self.OpenLINE(index):
            return False
        self.ClickOne(index, "Log in", "Sign up", timeout=60)

    def ExampleChrome(self, index):
        if not self.OpenChrome(index):
            return False
        self.ClickOne(index, "Accept & continue", "Use without an account", timeout=60)

    def ExampleGooglePlay(self, index):
        if not self.OpenGooglePlay(index):
            return False
        self.ClickText(index, "Sign in", timeout=60)

    def ExampleSettings(self, index):
        if not self.OpenSettingsApp(index):
            return False
        self.ClickText(index, "Apps", timeout=60)

    def FacebookSettings(self, index):
        if not self.OpenFacebook(index):
            return False
        self.ClickOne(index, "Menu", "See your profile", timeout=60)
        self.ClickText(index, "Settings", timeout=60)
        return True

    def FacebookNoAutoplay(self, index):
        if not self.FacebookSettings(index):
            return False
        self.ClickText(index, "Media", timeout=60)
        self.ClickText(index, "Never autoplay videos", timeout=60)
        return True

    def FacebookPostPhoto(self, index, caption=""):
        if not self.OpenFacebook(index):
            return False
        self.ClickOne(index, "Photo", "Photo/video", timeout=60)
        if caption:
            self.ClickWrite(index, "Say something about this photo", caption, timeout=60)
        return True

    def ClickText(self, index, text, timeout=10):
        adb = ADB(f"emulator-{5554 + index * 2}")
        end_time = time.time() + timeout
        clicked = False
        while True:
            adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
            xml_text = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
            try:
                nodes = list(ET.fromstring(xml_text).iter("node"))
            except ET.ParseError:
                nodes = []
            target = None
            for node in nodes:
                if node.get("text", "").strip() == text or node.get("content-desc", "").strip() == text:
                    target = node
                    break
            if target is None:
                for node in nodes:
                    if node.get("text", "").strip().lower() == text.lower() or node.get("content-desc", "").strip().lower() == text.lower():
                        target = node
                        break
            if target is None:
                for node in nodes:
                    if text.lower() in node.get("text", "").strip().lower() or text.lower() in node.get("content-desc", "").strip().lower():
                        target = node
                        break
            if target is not None:
                numbers = target.get("bounds", "").replace("[", " ").replace("]", " ").replace(",", " ").split()
                if len(numbers) == 4:
                    x = (int(numbers[0]) + int(numbers[2])) // 2
                    y = (int(numbers[1]) + int(numbers[3])) // 2
                    time.sleep(1)
                    adb.run("shell", "input", "tap", str(x), str(y), timeout=30)
                    clicked = True
                    time.sleep(1)
            elif clicked:
                print("ClickText", index, text, True)
                return True
            if time.time() >= end_time:
                print("ClickText", index, text, False)
                return False
            time.sleep(0.5)

    def ClickOne(self, index, *texts, timeout=10):
        adb = ADB(f"emulator-{5554 + index * 2}")
        end_time = time.time() + timeout
        clicked_text = None
        while True:
            adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
            xml_text = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
            try:
                nodes = list(ET.fromstring(xml_text).iter("node"))
            except ET.ParseError:
                nodes = []
            target = None
            found_text = None
            for text in texts:
                for node in nodes:
                    if node.get("text", "").strip() == text or node.get("content-desc", "").strip() == text:
                        target = node
                        found_text = text
                        break
                if target is not None:
                    break
            if target is not None:
                numbers = target.get("bounds", "").replace("[", " ").replace("]", " ").replace(",", " ").split()
                if len(numbers) == 4:
                    x = (int(numbers[0]) + int(numbers[2])) // 2
                    y = (int(numbers[1]) + int(numbers[3])) // 2
                    time.sleep(1)
                    adb.run("shell", "input", "tap", str(x), str(y), timeout=30)
                    clicked_text = found_text
                    time.sleep(1)
            elif clicked_text:
                print("ClickOne", index, clicked_text, True)
                return True
            if time.time() >= end_time:
                print("ClickOne", index, texts, False)
                return False
            time.sleep(0.5)

    def SendKeys(self, index, text, delay=0.3):
        adb = ADB(f"emulator-{5554 + index * 2}")
        for char in text:
            adb.run("shell", "input", "text", "%s" if char == " " else char)
            time.sleep(delay)
        print("SendKeys", index, text)
        return True

    def ClickWrite(self, index, text, value, timeout=10):
        adb = ADB(f"emulator-{5554 + index * 2}")
        end_time = time.time() + timeout
        while time.time() < end_time:
            adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
            xml = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
            try:
                nodes = list(ET.fromstring(xml).iter("node"))
            except ET.ParseError:
                nodes = []
            for node in nodes:
                if node.get("text", "").strip() == text or node.get("content-desc", "").strip() == text:
                    numbers = list(map(int, re.findall(r"\d+", node.get("bounds", ""))))
                    if len(numbers) == 4:
                        time.sleep(1)
                        adb.run("shell", "input", "tap", str((numbers[0] + numbers[2]) // 2), str((numbers[1] + numbers[3]) // 2))
                        time.sleep(1)
                        self.SendKeys(index, value)
                        print("ClickWrite", index, text, value)
                        return True
            time.sleep(0.5)
        print("ClickWrite not found", index, text)
        return False

    def GetAllText(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
        xml = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
        texts = []
        try:
            for node in ET.fromstring(xml).iter("node"):
                for value in [node.get("text", "").strip(), node.get("content-desc", "").strip()]:
                    if value and value not in texts:
                        texts.append(value)
        except ET.ParseError:
            pass
        for text in texts:
            print(index, text)
        return texts

    def CheckText(self, index, *texts, timeout=10):
        adb = ADB(f"emulator-{5554 + index * 2}")
        end_time = time.time() + timeout
        while time.time() < end_time:
            adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
            xml = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
            found = re.findall(r'text="([^"]*)"|content-desc="([^"]*)"', xml)
            values = [text or desc for text, desc in found]
            for wanted in texts:
                if wanted in values:
                    print("CheckText found", index, wanted)
                    return True
            time.sleep(0.2)
        print("CheckText not found", index, texts)
        return False

    def ClickXPath(self, index, xpath, timeout=10):
        adb = ADB(f"emulator-{5554 + index * 2}")
        class_name = xpath.split("[")[0].replace("//", "").strip()
        conditions = []
        for attr, value in re.findall(r'contains\(\s*@([\w-]+)\s*,\s*["\'](.*?)["\']\s*\)', xpath):
            conditions.append((attr, value, True))
        for attr, value in re.findall(r'@([\w-]+)\s*=\s*["\'](.*?)["\']', xpath):
            conditions.append((attr, value, False))
        end_time = time.time() + timeout
        clicked = False
        while True:
            adb.run("shell", "uiautomator", "dump", "/sdcard/window_dump.xml", timeout=30)
            xml_text = adb.run("shell", "cat", "/sdcard/window_dump.xml", timeout=30)
            target = None
            try:
                root = ET.fromstring(xml_text)
                for node in root.iter("node"):
                    if class_name != "*" and node.get("class", "") != class_name:
                        continue
                    results = []
                    for attr, value, is_contains in conditions:
                        node_value = node.get(attr, "")
                        results.append(value in node_value if is_contains else node_value == value)
                    matched = True if not results else any(results) if " or " in xpath else all(results)
                    if matched:
                        target = node
                        break
            except ET.ParseError:
                target = None
            if target is not None:
                numbers = target.get("bounds", "").replace("[", " ").replace("]", " ").replace(",", " ").split()
                if len(numbers) == 4:
                    x = (int(numbers[0]) + int(numbers[2])) // 2
                    y = (int(numbers[1]) + int(numbers[3])) // 2
                    time.sleep(1)
                    adb.run("shell", "input", "tap", str(x), str(y), timeout=30)
                    clicked = True
                    time.sleep(1)
            elif clicked:
                print("ClickXPath", index, xpath, True)
                return True
            if time.time() >= end_time:
                print("ClickXPath", index, xpath, False)
                return False
            time.sleep(0.5)

    def StopApp(self, index, package):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "am", "force-stop", package, timeout=30)
        print("StopApp", index, package, result)
        return True

    def ClearAppData(self, index, package):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "pm", "clear", package, timeout=60)
        print("ClearAppData", index, package, result)
        return "Success" in result

    def Backup(self, index, name):
        folder = os.path.join(backup_dir, name)
        os.makedirs(folder, exist_ok=True)
        file = os.path.join(folder, name + ".ldbk")
        self.Stop(index)
        time.sleep(1)
        result = subprocess.run([self.ldconsole_path, "backup", "--index", str(index), "--file", file], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800)
        print(index, "Backup", file, result.stdout.strip() or result.stderr.strip())
        return file if os.path.isfile(file) else None

    def Restore(self, index, file):
        if not os.path.isfile(file):
            print("Missing", file)
            return False
        self.Stop(index)
        time.sleep(1)
        result = subprocess.run([self.ldconsole_path, "restore", "--index", str(index), "--file", file], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800)
        print(index, "Restore", file, result.stdout.strip() or result.stderr.strip())
        if result.returncode == 0:
            self.Start(index)
            return True
        return False

    def BackupAppData(self, index, name, package):
        folder = os.path.join(backup_dir, name, package)
        os.makedirs(folder, exist_ok=True)
        file = os.path.join(folder, "data.tar.gz")
        adb = ADB(f"emulator-{5554 + index * 2}")
        adb.run("shell", "am", "force-stop", package, timeout=30)
        adb.run("shell", "su", "-c", f"tar czf /sdcard/data.tar.gz --exclude=cache --exclude=code_cache -C /data/data/{package} .", timeout=300)
        result = subprocess.run([adb_path, "-s", adb.ID, "pull", "/sdcard/data.tar.gz", file], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        print(index, "BackupAppData", package, result.stdout.strip() or result.stderr.strip())
        return file if os.path.isfile(file) else None

    def RestoreAppData(self, index, name, package):
        file = os.path.join(backup_dir, name, package, "data.tar.gz")
        if not os.path.isfile(file):
            print("Missing", file)
            return False
        adb = ADB(f"emulator-{5554 + index * 2}")
        adb.run("shell", "am", "force-stop", package, timeout=30)
        subprocess.run([adb_path, "-s", adb.ID, "push", file, "/sdcard/data.tar.gz"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        uid = adb.run("shell", "su", "-c", f"stat -c %u /data/data/{package}", timeout=30).strip()
        adb.run("shell", "su", "-c", f"tar xzf /sdcard/data.tar.gz -C /data/data/{package}", timeout=300)
        if uid.isdigit():
            adb.run("shell", "su", "-c", f"chown -R {uid}:{uid} /data/data/{package}", timeout=300)
        print(index, "RestoreAppData", package)
        return True

    def ListBackup(self):
        os.makedirs(backup_dir, exist_ok=True)
        files = []
        for root, dirs, names in os.walk(backup_dir):
            for file_name in names:
                if file_name.lower().endswith((".ldbk", ".tar.gz")):
                    files.append(os.path.relpath(os.path.join(root, file_name), backup_dir))
        return sorted(files)

    def CompactDisk(self, index):
        path = self.path_LD
        tools = [
            os.path.join(base_dir, "VBoxManage.exe"),
            os.path.join(path, "VBoxManage.exe"),
            r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe",
            r"C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe",
        ]
        tool = next((item for item in tools if os.path.isfile(item)), "")
        if not tool:
            print(index, "CompactDisk VBoxManage.exe not found")
            return False
        instances = self.List(index)
        if not instances or not instances[0]["running"]:
            self.Start(index)
        adb = ADB(f"emulator-{5554 + index * 2}")
        for folder in ["/data", "/sdcard"]:
            result = adb.run("shell", f"su -c 'dd if=/dev/zero of={folder}/fillfile bs=1048576; rm {folder}/fillfile; sync; echo done'", timeout=900)
            print(index, "zero fill", folder, result)
        self.Stop(index)
        time.sleep(5)
        folder = os.path.join(self.path_LD, "vms", f"leidian{index}")
        backup = os.path.join(self.path_LD, "vms", f"leidian{index}_backup")
        os.makedirs(backup, exist_ok=True)
        success = True
        for name in ["data.vmdk", "sdcard.vmdk"]:
            vmdk = os.path.join(folder, name)
            if not os.path.isfile(vmdk):
                continue
            stamp = str(int(time.time()))
            vdi = os.path.join(backup, name.replace(".vmdk", f"_{stamp}.vdi"))
            compact = os.path.join(backup, name.replace(".vmdk", f"_{stamp}.vmdk"))
            for command in [[tool, "clonemedium", "disk", vmdk, vdi, "--format", "VDI"], [tool, "modifymedium", "disk", vdi, "--compact"], [tool, "clonemedium", "disk", vdi, compact, "--format", "VMDK"]]:
                result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
                print(index, "CompactDisk", name, result.stdout.strip(), result.stderr.strip())
                if result.returncode != 0:
                    success = False
                    break
            if success and os.path.isfile(compact):
                old = os.path.join(backup, name.replace(".vmdk", "_old.vmdk"))
                if os.path.isfile(old):
                    os.remove(old)
                shutil.move(vmdk, old)
                shutil.move(compact, vmdk)
                subprocess.run([tool, "closemedium", "disk", vdi, "--delete"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
            else:
                success = False
                break
        print(index, "CompactDisk", "Done" if success else "failed")
        return success

    def OpenTimezone(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "am", "start", "-a", "android.settings.DATE_SETTINGS")
        print(index, "Open Timezone", result)
        return "Error" not in result

    def OpenDeveloper(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        adb.run("shell", "settings", "put", "global", "development_settings_enabled", "1")
        adb.run("shell", "settings", "put", "global", "adb_enabled", "1")
        result = adb.run("shell", "am", "start", "-a", "android.settings.APPLICATION_DEVELOPMENT_SETTINGS")
        print(index, "Open Developer", result)
        return "Error" not in result

    def OpenSettings(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        result = adb.run("shell", "am", "start", "-a", "android.settings.SETTINGS")
        print(index, "Open Settings", result)
        return "Error" not in result

    def EnableRoot(self, index):
        was_running = ADB(f"emulator-{5554 + index * 2}").run("shell", "getprop", "sys.boot_completed", timeout=5) == "1"
        if was_running:
            self.Stop(index)
            time.sleep(2)
        result = subprocess.run([self.ldconsole_path, "modify", "--index", str(index), "--root", "1"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        config_file = os.path.join(self.path_LD, "vms", "config", f"leidian{index}.config")
        config = {}
        if os.path.isfile(config_file):
            with open(config_file, encoding="utf-8") as file:
                config = json.load(file)
        config["basicSettings.rootMode"] = True
        config["basicSettings.adbDebug"] = 1
        with open(config_file, "w", encoding="utf-8") as file:
            json.dump(config, file, indent=4)
        print(index, "Root Enable", result.returncode, result.stdout.strip(), result.stderr.strip())
        if was_running:
            self.Start(index)
        return True

    def Reboot(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        if adb.run("shell", "getprop", "sys.boot_completed", timeout=5) != "1":
            print(index, "LD not running")
            return False
        adb.run("reboot", timeout=10)
        print(index, "Reboot")
        start_time = time.time()
        while time.time() - start_time < 120:
            time.sleep(2)
            if adb.run("shell", "getprop", "sys.boot_completed", timeout=5) == "1":
                print(index, "Reboot Done")
                return True
        print(index, "Reboot failed")
        return False

    def SetGPSByIP(self, index):
        adb = ADB(f"emulator-{5554 + index * 2}")
        if adb.run("shell", "getprop", "sys.boot_completed", timeout=5) != "1":
            print(index, "LD not running")
            return False
        try:
            data = json.loads(adb.run("shell", "curl", "-s", "--max-time", "10", "http://ip-api.com/json", timeout=15))
        except Exception:
            print(index, "IP check failed")
            return False
        return self.SetGPS(index, data["city"], data["country"], data["lat"], data["lon"], data["timezone"])

    def SetGPS(self, index, city, country="", lat=None, lng=None, tz=None):
        if lat is None:
            data = CITY_DB[city.lower()]
            lat, lng = data["coord"]
            tz = data["tz"]
        result = subprocess.run([self.ldconsole_path, "locate", "--index", str(index), "--LLI", f"{lng},{lat}"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(index, "locate", result.returncode, result.stdout.strip(), result.stderr.strip())
        adb = ADB(f"emulator-{5554 + index * 2}")
        if adb.run("shell", "getprop", "sys.boot_completed", timeout=5) != "1":
            print(index, "LD not running, start LD first")
            return False
        adb.run("shell", "settings", "put", "global", "auto_time_zone", "0")
        adb.run("shell", "su", "-c", f"setprop persist.sys.timezone {tz}")
        adb.run("shell", "settings", "put", "global", "time_zone", tz)
        timezone = adb.run("shell", "getprop", "persist.sys.timezone")
        if timezone != tz:
            subprocess.run([adb_path, "-s", adb.ID, "root"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
            time.sleep(2)
            adb.run("shell", "setprop", "persist.sys.timezone", tz)
            adb.run("shell", "settings", "put", "global", "time_zone", tz)
            timezone = adb.run("shell", "getprop", "persist.sys.timezone")
        gps_file = os.path.join(base_dir, "LD_Manager", "Configs", "gps.txt")
        os.makedirs(os.path.dirname(gps_file), exist_ok=True)
        gps_data = {}
        if os.path.isfile(gps_file):
            for gps_line in open(gps_file, encoding="utf-8"):
                if "|" in gps_line:
                    gps_index, gps_city = gps_line.strip().split("|", 1)
                    gps_data[gps_index] = gps_city
        gps_data[str(index)] = f"{country} / {city}" if country else city
        with open(gps_file, "w", encoding="utf-8") as file:
            for gps_index, gps_city in gps_data.items():
                file.write(f"{gps_index}|{gps_city}\n")
        print(index, "GPS", country, city, lat, lng, timezone)
        return timezone == tz

    def CheckDisk(self, index=None):
        indexes = [index] if index is not None else [item["index"] for item in self.List()]
        result = {}
        for item_index in indexes:
            folder = os.path.join(self.path_LD, "vms", f"leidian{item_index}")
            total = 0
            for root, dirs, files in os.walk(folder):
                for file_name in files:
                    try:
                        total += os.path.getsize(os.path.join(root, file_name))
                    except OSError:
                        pass
            disk = f"{total / 1024 / 1024 / 1024:.2f} GB"
            result[item_index] = disk
            print(item_index, "Disk", disk)
        return result

    def OpenGmail(self, index):
        return self.StartApp(index, "com.google.android.gm")

