import os
import shutil
import zipfile
import subprocess

# ==== 路径和常量定义 ====
TEST_DIR = 'test_env_dist'
DIST_DIR = 'dist'
EXE_NAME = 'mcpack_update.exe'
EXE_SRC_PATH = os.path.join(DIST_DIR, EXE_NAME)
EXE_DST_PATH = os.path.join(TEST_DIR, EXE_NAME)

MODS_DIR = os.path.join(TEST_DIR, 'mods')
CONFIG_DIR = os.path.join(TEST_DIR, 'config')
KUBEJS_DIR = os.path.join(TEST_DIR, 'kubejs')

ORIGINAL_FILES = [
    (os.path.join(TEST_DIR, 'options.txt'), '原始设置内容'),
    (os.path.join(MODS_DIR, 'modA.jar'), '原始modA'),
    (os.path.join(CONFIG_DIR, 'configA.cfg'), '原始configA'),
    (os.path.join(KUBEJS_DIR, 'old_script.js'), '旧脚本内容')
]

ZIP_FILE_PATH = os.path.join(TEST_DIR, 'mcpUpdate_654321.zip')
ZIP_CONTENT = {
    'options.txt': '覆盖后的设置内容',
    'mods/modA.jar': '覆盖后的modA',
    'mods/modB.jar': '新增modB',
    'config/configA.cfg': '覆盖后的configA',
    'config/configB.cfg': '新增configB',
    'kubejs/new_script.js': '新脚本内容'
}

REMOVE_LIST_PATH = os.path.join(TEST_DIR, 'mcpUpdate_remove.txt')
REMOVE_LIST = [
    'kubejs',
    'mods/modB.jar',
    'config/configB.cfg',
    'options.txt'
]

def clean_old_test_env(test_dir: str) -> None:
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
        print("🧹 已清理旧测试环境")

def create_dirs(dirs: list[str]) -> None:
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        print(f"📦 创建目录: {d}")

def copy_exe(src: str, dst: str) -> None:
    if not os.path.exists(src):
        print(f"❌ 未找到 {src}，请先打包 exe！")
        exit(1)
    shutil.copy2(src, dst)
    print(f"📄 已复制 {EXE_NAME} 到测试目录")

def create_original_files(file_list: list[tuple[str, str]]) -> None:
    for path, content in file_list:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"📝 创建原始文件: {path}")

def create_zip(zip_path: str, content_dict: dict[str, str]) -> None:
    with zipfile.ZipFile(zip_path, 'w') as zipf:
        for arcname, content in content_dict.items():
            zipf.writestr(arcname, content)
            print(f"📦 ZIP 包含: {arcname}")
    print(f"🗜️ 已创建 ZIP 包: {zip_path}")

def create_remove_list(path: str, items: list[str]) -> None:
    with open(path, 'w', encoding='utf-8') as f:
        for item in items:
            f.write(f"{item}\n")
    print(f"🗑️ 删除列表已创建: {path}")

def run_exe(exe_path: str, cwd: str) -> tuple[str, str]:
    print("🚀 正在执行 mcpack_update.exe ...")
    proc = subprocess.Popen([exe_path], cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    stdout, stderr = proc.communicate()
    print("✅ mcpack_update.exe 执行完毕！")
    print("--- EXE 输出 ---")
    print(stdout)
    if stderr:
        print("--- EXE 错误输出 ---")
        print(stderr)
    return stdout, stderr

def check_file(path: str, should_exist: bool) -> None:
    if os.path.exists(path):
        print(f"[存在] {path}")
    else:
        print(f"[已删除] {path}")

def check_kubejs_files(new_file: str, old_file: str) -> None:
    if os.path.exists(new_file):
        with open(new_file, encoding='utf-8') as f:
            content = f.read()
        print(f"[存在] {new_file} (内容: {content})")
    else:
        print(f"[缺失] {new_file}")
    if os.path.exists(old_file):
        print(f"[保留] {old_file}")
    else:
        print(f"[已删除] {old_file}")

def main() -> None:
    clean_old_test_env(TEST_DIR)
    create_dirs([MODS_DIR, CONFIG_DIR, KUBEJS_DIR])
    copy_exe(EXE_SRC_PATH, EXE_DST_PATH)
    create_original_files(ORIGINAL_FILES)
    create_zip(ZIP_FILE_PATH, ZIP_CONTENT)
    create_remove_list(REMOVE_LIST_PATH, REMOVE_LIST)

    print(f"🧪 测试环境已创建在: {os.path.abspath(TEST_DIR)}")
    run_exe(EXE_DST_PATH, TEST_DIR)

    # 检查结果
    check_kubejs_files(os.path.join(KUBEJS_DIR, 'new_script.js'), os.path.join(KUBEJS_DIR, 'old_script.js'))
    check_file(os.path.join(MODS_DIR, 'modA.jar'), True)
    check_file(os.path.join(MODS_DIR, 'modB.jar'), False)
    check_file(os.path.join(CONFIG_DIR, 'configA.cfg'), True)
    check_file(os.path.join(CONFIG_DIR, 'configB.cfg'), False)
    check_file(os.path.join(TEST_DIR, 'options.txt'), False)
    print("🎉 测试完成！")

if __name__ == "__main__":
    main()