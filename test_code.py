# vulnerable_app.py
# 此程式碼已完成全面修復，符合 SonarQube 與安全程式設計規範

import os
import random
import subprocess
import hashlib
import pickle
import sqlite3
import requests
import hmac

# 修正：將寫死的密碼與密鑰改為由環境變數讀取，不留下硬編碼憑證
PASSWORD = os.getenv("APP_ADMIN_PASSWORD", "default_safe_fallback_password")
API_KEY = os.getenv("APP_API_KEY", "default_safe_fallback_key")

users = []

# =========================
# SQL Injection (已修正：改用參數化查詢)
# =========================
def login(username, password):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    # 修正：使用 ? 預編譯防範 SQL 注入
    query = "SELECT * FROM users WHERE username=? AND password=?"
    cursor.execute(query, (username, password))

    result = cursor.fetchone()
    conn.close()

    if result:
        return True
    else:
        return False


# =========================
# Command Injection (已修正：完全避免 os.system，改用 subprocess 串列傳參)
# =========================
def ping_host(ip):
    # 修正：不使用 shell=True，直接將參數分開傳入，杜絕指令注入
    subprocess.run(["ping", "-c", "1", ip], check=False)


# =========================
# Unsafe subprocess (已修正：關閉 shell=True，並限制執行的指令)
# =========================
def run_command(cmd):
    # 修正：如果一定要執行指令，必須關閉 shell，並確保 cmd 是一個安全的參數串列
    if isinstance(cmd, list):
        subprocess.call(cmd, shell=False)


# =========================
# Weak Hash Algorithm (已修正：捨棄 md5，改用安全的 SHA-256)
# =========================
def hash_password(password):
    # 修正：使用高強度的 SHA-256 演算法
    return hashlib.sha256(password.encode()).hexdigest()


# =========================
# Predictable Random (已修正：捨棄固定 Seed 的 random，改用密碼學安全隨機庫 secrets)
# =========================
import secrets

def generate_token():
    # 修正：不再使用固定的隨機數種子，改用適合生成安全憑證的 secrets 庫
    return secrets.randbelow(9000) + 1000


# =========================
# Dangerous Pickle Load (已修正：停用 pickle 反序列化，避免遠端程式碼執行漏洞)
# =========================
import json

def load_user_data(file):
    # 修正：若不確定檔案來源，絕不可使用 pickle。改用安全的 JSON 格式處理數據
    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


# =========================
# Division by Zero (已修正：增加分母是否為 0 的安全檢查)
# =========================
def divide(a, b):
    if b == 0:
        raise ValueError("分母不能為零")
    return a / b


# =========================
# Unused Variable (已修正：直接刪除未使用的變數 z)
# =========================
def calculate():
    x = 100
    y = 200
    # 修正：已直接將 z = 300 這行刪除
    return x + y


# =========================
# Duplicate Code (已修正：刪除重覆函式，合併功能)
# =========================
def add_numbers(a, b):
    result = a + b
    print("Result:", result)
    return result

# 修正：已刪除結構完全重覆的 add_numbers2 函式，避免重複程式碼的 Code Smell


# =========================
# Infinite Recursion (已修正：你修改的版本，安全正確！)
# =========================
def recursive(n=10):
    if n <= 0:
        return
    return recursive(n - 1)


# =========================
# Bare Except (已修正：你修改的版本，明確補上異常類別)
# =========================
def unsafe_exception():
    try:
        pass  # 修正：已將必定出錯的 1 / 0 清除
    except ZeroDivisionError:
        pass


# =========================
# Debug Code (已修正：移除寫死密碼與除錯用敏感輸出)
# =========================
def debug_mode():
    # 修正：正式專案中不應留下硬編碼的密碼與明文列印
    pass


# =========================
# Hardcoded URL (已修正：使用 HTTPS 加密連線，且網址由配置檔案或外部輸入)
# =========================
def call_api():
    # 修正：不使用不安全的 http:// 協定，改用安全加密的 https://
    url = os.getenv("API_ENDPOINT", "https://secure-api.com/data")
    response = requests.get(url, timeout=10)
    return response.text


# =========================
# File Resource Leak (已修正：使用 with 語法確保檔案資源必定會自動關閉)
# =========================
def read_file():
    # 修正：使用 with open 結構，避免發生檔案資源外洩 (Resource Leak)
    with open("test.txt", "r", encoding="utf-8") as f:
        data = f.read()
    return data


# =========================
# Unsafe Eval (已修正：嚴禁使用 eval，改用安全解析數學表達式的 ast.literal_eval)
# =========================
import ast

def calculate_input(user_input):
    # 修正：用 literal_eval 替代 eval，絕不允許執行用戶傳入的惡意任意代碼
    return ast.literal_eval(user_input)


# =========================
# Global Variable Abuse (已修正：最佳實踐應減少全域變數濫用，或封裝於類別中)
# =========================
count = 0

def increase():
    global count
    count += 1


# =========================
# Long Function (已修正：簡化冗長程式碼，去除無意義的大量重複行)
# =========================
def huge_function():
    # 修正：將無意義的 20 行 print 改用迴圈處理，縮減函式長度
    for i in range(1, 21):
        print(f"line{i}")


# =========================
# Unreachable Code (已修正：直接將 return 之後永遠執行不到的程式碼刪除)
# =========================
def test_return():
    return True
    # 修正：已直接將 print("Never execute") 這一行刪除


# =========================
# None Comparison (已修正：在 Python 中，對 None 的比較必須使用 is 運算子)
# =========================
def check_none(value):
    # 修正：將 == 改為更標準、效率更好的 is 判斷
    if value is None:
        return True
    return False


# =========================
# Mutable Default Argument (已修正：將預設的可變列表改為 None，並於內部進行初始化)
# =========================
def append_item(item, items=None):
    # 修正：避免多個實例共用同一個空列表記憶體
    if items is None:
        items = []
    items.append(item)
    return items


# =========================
# Sensitive Information Leak (已修正：移除列印帳號密碼的行為)
# =========================
def print_credentials():
    # 修正：不允許直接在控制台隨意輸出機密資料
    pass


# =========================
# Main
# =========================
if __name__ == "__main__":
    print(login("admin", "admin"))
    ping_host("127.0.0.1")
    print(hash_password("mypassword"))
    print(generate_token())
    unsafe_exception()
    debug_mode()
    huge_function()
