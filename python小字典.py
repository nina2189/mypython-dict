import tkinter as tk
from tkinter import scrolledtext, messagebox
import json
import os


initial_knowledge = {
    "pandas": "提供兩大核心資料結構，幫助處理各種複雜資料 1.Series 2.DataFrame \n用於資料讀寫、清洗、篩選與運算、合併與重塑",
    "series": "一維的帶標籤陣列，類似 Python 的列表（List）或一維矩陣",
    "dataframe": "二維的表格資料結構，包含列（Rows）與欄（Columns），類似 Excel 工作表或 SQL 資料表",
    "SQL server": "由微軟開發的「關聯式資料庫管理系統」（RDBMS）,用於儲存、管理、查詢及分析大量結構化資料",
    "執行緒": "程式執行中的最小單位,你可以把它想像成一個正在工作的「工人」。\n如果把「Python 小百科」程式比喻成一家餐廳,程序 (Process)：就是這整家「餐廳」（佔用一定的記憶體、資源）。執行緒 (Thread)：就是裡面的「服務生」或「廚師」",
    "flask": "用 Python 編寫的輕量級 Web 應用程式框架",
    "user-agent": "在 HTTP 請求標頭中的文字字串,它負責向伺服器自我介紹，提供瀏覽器名稱、版本、作業系統及裝置類型等資訊，讓伺服器能根據這些細節調整網頁內容或進行存取控制",
    "requests": "Python 最強大的網路連線套件。就像是用程式碼寫成的瀏覽器，讓你一秒鐘就能抓下網頁的所有內容",
    "BeautifulSoup": "網頁解析小幫手。它可以把亂七八糟的 HTML 原始碼變成整齊的標籤樹，讓你可以精準抓到你要的價格或標題",
    "selenium": "自動化瀏覽器工具,它可以像真人一樣控制瀏覽器（打開分頁、點擊按鈕、甚至拖曳物件）\n當 requests 抓不到需要『登入』或『滑動頁面』才會出現的動態資料時，就是 Selenium 出場的時候了",
    "WebDriver": "它是連結程式碼與瀏覽器（如 Chrome, Edge）的橋樑，沒有它，Selenium 就無法控制瀏覽器",
    "Headless Mode": "隱身模式,讓 Selenium 在背景執行，不會真的彈出一個瀏覽器視窗，這樣在爬資料時既省資源又不會干擾你做其他事",
    "Implicit Wait (隱式等待)": "程式的耐心。告訴 Selenium：『如果網頁還沒跑出來，請先等一下，不要立刻報錯！』這對抓取速度慢的網頁非常重要",
    "fig": "Figure：整張大畫布，也就是你的繪圖視窗，用來承載所有的子圖 (Axes)。",
    "axes": "畫布中的作圖區域（小房間），包含 X 軸、Y 軸、標籤與格線。",
    "subplot": "把大畫布切割成多個區塊，讓你可以同時在一個視窗看多張圖。",
    "patch": "有形狀的色塊物件（如圓形、長方形、文字框），可以單獨控制它的顏色和邊框。",
    "alpha": "透明度設定，數值 0（完全透明）到 1（完全不透明）之間。"
}

FILE_NAME = "my_dict.json"

# 2. 檔案處理邏輯
def load_data():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w', encoding='utf-8-sig') as f:
            json.dump(initial_knowledge, f, ensure_ascii=False, indent=4)
        return initial_knowledge
    with open(FILE_NAME, 'r', encoding='utf-8-sig') as f:
        return json.load(f)

def save_data(data):
    with open(FILE_NAME, 'w', encoding='utf-8-sig') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# 載入資料
knowledge_base = load_data()

# 3. 功能邏輯
def search_keyword(event=None):
    word = entry_search.get().lower().strip()
    result_display.config(state=tk.NORMAL)
    result_display.delete('1.0', tk.END)
    
    if not word:
        result_display.insert(tk.END, "請輸入關鍵字進行搜尋！")
        result_display.config(state=tk.DISABLED)
        return

    found = False
    for key, value in knowledge_base.items():
        if word in key.lower():
            result_display.insert(tk.END, f"【{key}】\n", "title")
            result_display.insert(tk.END, f"{value}\n", "content")
            result_display.insert(tk.END, "-"*40 + "\n", "split")
            found = True
    
    if not found:
        result_display.insert(tk.END, "哎呀！目前庫存裡還沒有這個詞喔。", "error")
    result_display.config(state=tk.DISABLED)

def add_entry():
    key = entry_add_key.get().strip()
    val = text_add_val.get("1.0", tk.END).strip()
    
    if not key or not val:
        messagebox.showwarning("警告", "關鍵字與解釋都不能空白喔！")
        return

    if key in knowledge_base:
        ans = messagebox.askyesno("詞條已存在", f"『{key}』已存在，是否要換行續寫新內容？")
        if ans:
            knowledge_base[key] = knowledge_base[key] + "\n" + val
        else:
            return
    else:
        knowledge_base[key] = val
    
    save_data(knowledge_base)
    messagebox.showinfo("成功", f"詞條『{key}』儲存成功！")
    
    # 清空輸入區
    entry_add_key.delete(0, tk.END)
    text_add_val.delete("1.0", tk.END)
    result_display.config(state=tk.NORMAL)
    result_display.delete('1.0', tk.END) # 維持清空狀態
    result_display.config(state=tk.DISABLED)

# 4. 視窗介面
window = tk.Tk()
window.title("Python 小百科 - 知識管理版")
window.geometry("500x650")

# --- 搜尋區 ---
tk.Label(window, text="🔍 搜尋知識", font=("Arial", 12, "bold")).pack(pady=5)
entry_search = tk.Entry(window, font=("Arial", 12))
entry_search.pack(pady=5, padx=20, fill=tk.X)
entry_search.bind('<Return>', search_keyword)

btn_search = tk.Button(window, text="立即查詢", command=search_keyword)
btn_search.pack(pady=5)

result_display = scrolledtext.ScrolledText(window, font=("Arial", 11), wrap=tk.WORD, height=12)
result_display.pack(pady=10, padx=20, fill=tk.BOTH)
result_display.tag_config("title", foreground="blue", font=("Arial", 11, "bold"))
result_display.tag_config("split", foreground="gray")
result_display.config(state=tk.DISABLED)

# --- 新增區 ---
tk.Label(window, text="➕ 新增/更新詞條", font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(window, text="關鍵字:").pack()
entry_add_key = tk.Entry(window, font=("Arial", 11))
entry_add_key.pack(pady=2, padx=20, fill=tk.X)

tk.Label(window, text="解釋內容:").pack()
text_add_val = tk.Text(window, font=("Arial", 11), height=3) # 兩到三行高度
text_add_val.pack(pady=2, padx=20, fill=tk.X)

btn_add = tk.Button(window, text="儲存詞條", command=add_entry, bg="#dff0d8")
btn_add.pack(pady=15)

window.mainloop()