# ============================================================
# 第02章：变量与数据类型
# ============================================================

# 1. 变量赋值（Python 不需要声明类型）
name = "小明"
age = 18
height = 1.75
is_student = True

print(f"姓名：{name}，年龄：{age}，身高：{height}m，是学生：{is_student}")

# 2. 四种基本数据类型
print("\n--- 数据类型 ---")
print(type(name))        # <class 'str'>   字符串
print(type(age))         # <class 'int'>   整数
print(type(height))      # <class 'float'> 浮点数
print(type(is_student))  # <class 'bool'>  布尔值

# 3. 字符串操作
print("\n--- 字符串操作 ---")
greeting = "Hello, Python!"
print(len(greeting))           # 长度：14
print(greeting.upper())        # 全大写
print(greeting.lower())        # 全小写
print(greeting.replace("Python", "世界"))  # 替换
print(greeting[0:5])           # 切片：Hello

# 4. 数字运算
print("\n--- 数字运算 ---")
a, b = 10, 3
print(f"{a} + {b} = {a + b}")   # 加
print(f"{a} - {b} = {a - b}")   # 减
print(f"{a} * {b} = {a * b}")   # 乘
print(f"{a} / {b} = {a / b:.2f}")  # 除（保留2位小数）
print(f"{a} // {b} = {a // b}") # 整除
print(f"{a} % {b} = {a % b}")   # 取余
print(f"{a} ** {b} = {a ** b}") # 幂运算

# 5. 类型转换
print("\n--- 类型转换 ---")
num_str = "42"
num_int = int(num_str)     # 字符串 → 整数
num_float = float(num_str) # 字符串 → 浮点数
back_to_str = str(num_int) # 整数 → 字符串
print(f"字符串'{num_str}' → 整数{num_int} → 浮点数{num_float} → 字符串'{back_to_str}'")

# 6. 用户输入
print("\n--- 用户输入 ---")
# user_name = input("请输入你的名字：")  # 取消注释可以交互
# print(f"你好，{user_name}！")
print("（输入示例已注释，取消注释后可交互）")

# ============================================================
# 🏋️ 练习题：
# 1. 创建变量存储你的个人信息（姓名、年龄、城市），并格式化输出
# 2. 计算圆的面积（半径=5，π≈3.14159）
# ============================================================
