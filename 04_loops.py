# ============================================================
# 第04章：循环
# ============================================================

# 1. for 循环 - 遍历列表
print("--- for 循环遍历列表 ---")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
for fruit in fruits:
    print(f"  水果：{fruit}")

# 2. range() 生成数字序列
print("\n--- range() 循环 ---")
for i in range(5):          # 0, 1, 2, 3, 4
    print(f"  i = {i}")

print()
for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(f"  {i} x 2 = {i * 2}")

print()
for i in range(0, 11, 2):   # 0, 2, 4, 6, 8, 10（步长为2）
    print(f"  偶数：{i}")

# 3. while 循环
print("\n--- while 循环 ---")
count = 0
while count < 5:
    print(f"  count = {count}")
    count += 1

# 4. break 和 continue
print("\n--- break（跳出循环）---")
for i in range(10):
    if i == 5:
        print(f"  遇到5，停止！")
        break
    print(f"  i = {i}")

print("\n--- continue（跳过本次）---")
for i in range(10):
    if i % 2 == 0:
        continue    # 跳过偶数
    print(f"  奇数：{i}")

# 5. enumerate() 同时获取索引和值
print("\n--- enumerate() ---")
colors = ["红", "绿", "蓝"]
for index, color in enumerate(colors):
    print(f"  第{index + 1}个颜色：{color}")

# 6. 嵌套循环 - 九九乘法表
print("\n--- 九九乘法表 ---")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()  # 换行

# 7. 列表推导式（Pythonic 写法）
print("\n--- 列表推导式 ---")
squares = [x ** 2 for x in range(1, 6)]
print(f"  1到5的平方：{squares}")

evens = [x for x in range(20) if x % 2 == 0]
print(f"  0到19的偶数：{evens}")

# ============================================================
# 🏋️ 练习题：
# 1. 用循环计算 1+2+3+...+100 的和
# 2. 打印一个由 * 组成的三角形（高度为5）
# ============================================================
