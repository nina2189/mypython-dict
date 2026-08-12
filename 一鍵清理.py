import tkinter as tk
from tkinter import scrolledtext
import pandas
import os, sys
import glob

# 自動將工作目錄切換到目前程式檔案所在的資料夾
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run_ultimate_cleaning():
    # 每次按下按鈕時，先清空下方的文字顯示框
    result_display.delete(1.0, tk.END)
    result_display.insert(tk.END, "🚀 啟動【AI 級全自動批次資料清洗流程 - 完美整數版】...\n\n")

    INPUT_DIR = "raw_data"
    OUTPUT_DIR = "cleaned_data"

    # 如果資料夾不存在，自動建立
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        result_display.insert(tk.END, f"📁 已為您建立【{INPUT_DIR}】資料夾。\n💡 請把要清理的 CSV 檔案丟進這個資料夾後，再次點擊按鈕！\n")
        return

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # 搜尋該資料夾下所有後綴為 .csv 的檔案
    csv_files = glob.glob(os.path.join(INPUT_DIR, "*.csv"))

    if not csv_files:
        result_display.insert(tk.END, f"❌ 提示：【{INPUT_DIR}】資料夾內目前沒有任何 CSV 檔案喔！\n")
        return

    result_display.insert(tk.END, f"🔍 偵測到 {len(csv_files)} 個待處理檔案，開始全自動清洗...\n")
    result_display.insert(tk.END, "==================================================\n")

    success_count = 0

    # 檔案大迴圈：一個接一個檔案處理
    for file_path in csv_files:
        file_name = os.path.basename(file_path)
        result_display.insert(tk.END, f"⏳ 正在處理檔案：{file_name}\n")
        
        try:
            # 📥 1. 自動讀取檔案
            df = pandas.read_csv(file_path)
            result_display.insert(tk.END, f"   📊 原始尺寸: {df.shape} 列 x {df.shape} 欄\n")

            # 🧹 2. 基礎清理：刪除全空橫列與直欄、刪除完全重複的資料
            df.dropna(how="all", inplace=True)
            df.dropna(axis=1, how="all", inplace=True)
            df.drop_duplicates(inplace=True)

            # 🔢 3. 【智慧全數字欄位自動補全 - 完美整數版】
            for col in df.columns:
                converted_col = pandas.to_numeric(df[col], errors='coerce')
                
                if not converted_col.isna().all() and pandas.api.types.is_numeric_dtype(converted_col):
                    df[col] = converted_col  
                    
                    # 檢查有沒有空值，有的話算平均值，並直接轉換成整數型態（去掉小數點）
                    if df[col].isnull().any():
                        # 算出平均值後，先用 round() 四捨五入，再用 int() 去掉小數點
                        mean_value = int(round(df[col].mean()))
                        df[col].fillna(value=mean_value, inplace=True)
                        
                        # 為了讓產出的 Excel 更好看，將整欄有小數點的 .0 自動轉回乾淨的整數格式
                        if (df[col] % 1 == 0).all():
                            df[col] = df[col].astype(int)
                            
                        result_display.insert(tk.END, f"   ✨ 欄位 '{col}' 空值已自動補上四捨五入整數 ({mean_value})\n")

            # 📝 4. 【智慧全文字欄位自動補全】
            for col in df.columns:
                if df[col].isnull().any():
                    df[col].fillna(value="未填寫", inplace=True)
                    result_display.insert(tk.END, f"   📝 欄位 '{col}' 文字空值已自動填補為 [未填寫]\n")

            # 📤 5. 自動匯出到產出資料夾，維持原檔名
            output_path = os.path.join(OUTPUT_DIR, file_name)
            df.to_csv(output_path, index=False, encoding="utf-8-sig")
            
            result_display.insert(tk.END, f"   ✅ 清洗完成！已存檔至 {OUTPUT_DIR}/{file_name}\n\n")
            success_count += 1

        except Exception as e:
            result_display.insert(tk.END, f"   ❌ 檔案 {file_name} 處理失敗，錯誤原因：{e}\n\n")

    result_display.insert(tk.END, "==================================================\n")
    result_display.insert(tk.END, f"🎉 【任務全數完成】成功清理 {success_count} / {len(csv_files)} 個檔案！\n")
    result_display.insert(tk.END, "💡 產出檔案皆已完成 Excel 跨平台編碼最佳化 (utf-8-sig)。\n")

# 🖥️ 建立視窗介面 (Tkinter UI)
win = tk.Tk()
win.title("ETL 全自動批次數據清理大師 - 完美整數版")
win.geometry("680x500")             
win.configure(bg="#2c3e50")         

title_label = tk.Label(win, text="Ultimate Data Cleaning Automation Tool", font=("Arial", 16, "bold"), bg="#2c3e50", fg="#ecf0f1")
title_label.pack(pady=15)

btn_run = tk.Button(win, text="一鍵全自動清理資料夾", font=("Arial", 12, "bold"), bg="#27ae60", fg="white", width=25, height=2, command=run_ultimate_cleaning)
btn_run.pack(pady=10)

result_display = scrolledtext.ScrolledText(win, width=80, height=17, font=("Arial", 11), bg="#34495e", fg="#f1c40f")
result_display.pack(pady=15)
result_display.insert(tk.END, "等待指示... 請點擊上方綠色按鈕開始全自動化處理。")

win.mainloop()





#處理 xlsx 需先安裝套件（pip install openpyxl），然後讀取改成：
#df = pandas.read_excel("你的檔案.xlsx")
# 匯出改成：
#df.to_excel("清理後.xlsx", index=False)

#處理 json 讀取改成：
#df = pandas.read_json("你的檔案.json")
# 匯出改成：
#df.to_json("清理後.json", force_ascii=False)