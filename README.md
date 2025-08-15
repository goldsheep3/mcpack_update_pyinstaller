# mcpack_update 使用说明

## 一、程序用途

本程序用于自动更新 Minecraft 整合包内容。
将 `mcpack_update.exe` 放在 Minecraft 版本目录（与版本 jar、json 文件同级），可自动完成如下操作：

1. 检查目录下是否存在符合格式的更新包（如 `mcpUpdate_123456.zip`）。
2. 若存在，先根据 `mcpUpdate_remove.txt` 删除指定文件/目录，再解压 zip 包覆盖所有内容。
3. 删除 zip 包和 txt 文件，完成自动更新。

## 二、使用方法

1. 将 `mcpack_update.exe`、`mcpUpdate_xxxxxx.zip`（6位数字）和 `mcpUpdate_remove.txt` 一同放入目标版本目录。
2. 双击运行 `mcpack_update.exe`，按提示操作即可。
3. 程序会自动弹窗提示更新进度和结果。

## 三、mcpUpdate_remove.txt 写法

- 每行写一个需要删除的文件或目录的相对路径（相对于版本目录）。
- 支持文件和文件夹，支持中文和特殊字符。
- 示例：

```
mods/modB.jar
config/configB.cfg
options.txt
kubejs
```

- 删除文件请写完整文件名，删除目录只需写目录名（如 `kubejs`）。
- 路径分隔符建议用 `/`，如 `mods/xxx.jar`。

## 四、注意事项

- zip 包文件名必须为 `mcpUpdate_` 加 6 位数字，如 `mcpUpdate_123456.zip`。
- 删除操作会在解压前进行，确保如 `kubejs` 等目录能被彻底清理后再覆盖。
- 程序运行结束后，更新包和删除列表会自动清理。

---

如需补充特殊规则或自定义说明，请联系开发者。
