import os
import re
import zipfile
import shutil
import sys
import tkinter as tk
from tkinter import messagebox
from typing import List, Optional

# ==== 路径和常量定义 ====
ZIP_PATTERN = re.compile(r"mcpUpdate_\d{6}\.zip")
REMOVE_LIST_NAME = "mcpUpdate_remove.txt"

def find_update_zip(directory: str) -> Optional[str]:
    print(f"🔍 检查目录: {directory}")
    for fname in os.listdir(directory):
        print(f"🔎 检查文件: {fname}")
        if ZIP_PATTERN.fullmatch(fname):
            print(f"📦 匹配到更新包: {fname}")
            return fname
    print("🗂️ 未找到符合格式的更新包")
    return None

def extract_zip(zip_path: str, extract_to: str) -> None:
    print(f"🗜️ 解压路径: {zip_path} -> {extract_to}")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"✅ 解压完成")

def remove_files_from_txt(txt_path: str, base_dir: str) -> List[str]:
    errors: List[str] = []
    print(f"🗑️ 删除列表文件路径: {txt_path}")
    with open(txt_path, 'r', encoding='utf-8') as f:
        for line in f:
            target = line.strip()
            if not target:
                continue
            abs_path = os.path.join(base_dir, target)
            print(f"🗑️ 尝试删除: {abs_path}")
            if os.path.isfile(abs_path):
                try:
                    os.remove(abs_path)
                    print(f"✅ 已删除文件: {abs_path}")
                except Exception as e:
                    print(f"❌ 无法删除文件: {abs_path}, 错误: {e}")
                    errors.append(f"无法删除文件: {abs_path}, 错误: {e}")
            elif os.path.isdir(abs_path):
                try:
                    shutil.rmtree(abs_path)
                    print(f"✅ 已删除目录: {abs_path}")
                except Exception as e:
                    print(f"❌ 无法删除目录: {abs_path}, 错误: {e}")
                    errors.append(f"无法删除目录: {abs_path}, 错误: {e}")
            else:
                print(f"⚠️ 路径不存在: {abs_path}")
    return errors

def main():
    # ===================== 路径获取 =====================
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    if getattr(sys, 'frozen', False):
        current_dir = os.path.dirname(sys.executable)
        print(f"📦 检测到打包环境，使用exe目录: {current_dir}")
    else:
        current_dir = os.path.abspath(os.path.dirname(__file__))
        print(f"📄 脚本环境，使用文件目录: {current_dir}")

    zip_name = find_update_zip(current_dir)
    if not zip_name:
        print("🔕 未找到更新包，无需更新。")
        messagebox.showinfo("整合包更新", "未找到更新包，无需更新。")
        root.destroy()
        return

    # ===================== 进度窗口和操作 =====================
    def show_progress():
        progress_win = tk.Toplevel(root)
        progress_win.title("整合包更新")
        progress_win.geometry("400x180")
        progress_label = tk.Label(progress_win, text="正在准备更新...", font=("微软雅黑", 11), anchor="w", justify="left")
        progress_label.pack(padx=20, pady=20, fill="x")
        progress_win.update()
        progress_win.resizable(False, False)
        # 禁用关闭按钮
        progress_win.protocol("WM_DELETE_WINDOW", lambda: None)

        def update_text(msg: str):
            print(f"📝 进度窗口文本更新:\n{msg}")
            progress_label.config(text=msg)
            progress_win.update()

        info: List[str] = []
        try:
            zip_path = os.path.join(current_dir, zip_name)
            txt_path = os.path.join(current_dir, REMOVE_LIST_NAME)
            print(f"📦 更新包路径: {zip_path}")
            print(f"🗑️ 删除列表文件路径: {txt_path}")
            # 先删除
            if os.path.isfile(txt_path):
                update_text(f"检测到 {REMOVE_LIST_NAME}，正在删除指定文件/目录...")
                errors = remove_files_from_txt(txt_path, current_dir)
                os.remove(txt_path)
                print(f"✅ 已删除删除列表文件: {txt_path}")
                if errors:
                    info.append("部分文件/目录删除失败:")
                    info.extend(errors)
                else:
                    info.append(f"已删除 {REMOVE_LIST_NAME}")
            # 再解压
            update_text("\n".join(info + [f"正在解压 {zip_name}..."]))
            extract_zip(zip_path, current_dir)
            info.append(f"已解压 {zip_name}")
            # 删除 zip 包
            update_text("\n".join(info + [f"正在删除更新包 {zip_name}..."]))
            os.remove(zip_path)
            print(f"✅ 已删除更新包: {zip_path}")
            info.append(f"已删除更新包 {zip_name}")
            info.append("更新完成！")
            update_text("\n".join(info))
            progress_win.after(800, progress_win.destroy)
            messagebox.showinfo("整合包更新", "\n".join(info))
        except Exception as e:
            print(f"❌ 更新失败: {e}")
            progress_win.after(800, progress_win.destroy)
            messagebox.showerror("整合包更新", f"更新失败！\n错误信息: {e}")
        root.destroy()

    def on_confirm():
        print("🟢 用户点击确认更新")
        confirm_win.destroy()
        show_progress()

    def on_cancel():
        print("🔴 用户点击取消更新或关闭窗口")
        confirm_win.destroy()
        root.destroy()

    confirm_win = tk.Toplevel(root)
    confirm_win.title("整合包更新")
    confirm_win.geometry("350x120")
    label = tk.Label(confirm_win, text=f"找到更新包: {zip_name}\n是否确认更新？", font=("微软雅黑", 11))
    label.pack(pady=15)
    btn_frame = tk.Frame(confirm_win)
    btn_frame.pack()
    tk.Button(btn_frame, text="确认", width=10, command=on_confirm).pack(side=tk.LEFT, padx=10)
    tk.Button(btn_frame, text="取消", width=10, command=on_cancel).pack(side=tk.LEFT, padx=10)
    confirm_win.protocol("WM_DELETE_WINDOW", on_cancel)
    root.mainloop()

if __name__ == "__main__":
    main()