# ============================================================
# 第07章：文件读写
# ============================================================
import os

# ===== 写文件 =====
print("--- 写文件 ---")

# 1. 写入文本文件（'w' 模式会覆盖原文件）
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("第一行：Hello, Python!\n")
    f.write("第二行：文件读写很简单\n")
    f.write("第三行：记得关闭文件（with 语句自动关闭）\n")
print("写入成功：test.txt")

# 2. 追加内容（'a' 模式不覆盖，追加到末尾）
with open("test.txt", "a", encoding="utf-8") as f:
    f.write("第四行：这是追加的内容\n")
print("追加成功")

# ===== 读文件 =====
print("\n--- 读文件 ---")

# 3. 读取全部内容
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("全部内容：")
print(content)

# 4. 逐行读取
print("逐行读取：")
with open("test.txt", "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, 1):
        print(f"  第{line_num}行：{line.strip()}")

# 5. 读取所有行到列表
with open("test.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print(f"\n共 {len(lines)} 行")

# ===== 文件操作 =====
print("\n--- 文件操作 ---")

# 6. 检查文件是否存在
print(f"test.txt 存在：{os.path.exists('test.txt')}")
print(f"文件大小：{os.path.getsize('test.txt')} 字节")

# 7. 写入 CSV 格式数据
print("\n写入 CSV 文件...")
students = [
    ["姓名", "年龄", "成绩"],
    ["小明", 18, 92],
    ["小红", 17, 88],
    ["小李", 19, 95],
]
with open("students.csv", "w", encoding="utf-8") as f:
    for row in students:
        f.write(",".join(str(x) for x in row) + "\n")
print("students.csv 写入成功")

# 8. 读取 CSV
print("\n读取 CSV 文件：")
with open("students.csv", "r", encoding="utf-8") as f:
    for line in f:
        cols = line.strip().split(",")
        print(f"  {cols}")

# 9. 清理测试文件
os.remove("test.txt")
os.remove("students.csv")
print("\n测试文件已清理")

# ===== 异常处理 =====
print("\n--- 异常处理 ---")
try:
    with open("不存在的文件.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("文件不存在！请检查文件路径")
except PermissionError:
    print("没有权限读取该文件")
except Exception as e:
    print(f"发生未知错误：{e}")
finally:
    print("无论如何都会执行（finally）")

# ============================================================
# 🏋️ 练习题：
# 1. 将一个列表的内容写入文件，每行一个元素，再读取回来
# 2. 统计一个文本文件中的行数、单词数、字符数
# ============================================================
