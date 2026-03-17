# ============================================================
# 第06章：列表与字典
# ============================================================

# ===== 列表 (List) =====
print("========== 列表 ==========")

# 1. 创建列表
fruits = ["苹果", "香蕉", "橙子"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]   # 可以混合类型

# 2. 访问元素
print(f"第一个：{fruits[0]}")       # 正向索引
print(f"最后一个：{fruits[-1]}")    # 负向索引
print(f"切片[1:3]：{fruits[1:3]}") # 切片

# 3. 修改列表
fruits.append("葡萄")              # 末尾添加
fruits.insert(1, "草莓")           # 指定位置插入
fruits.remove("香蕉")              # 删除指定元素
popped = fruits.pop()              # 弹出最后一个
print(f"\n修改后：{fruits}")
print(f"弹出的：{popped}")

# 4. 列表方法
nums = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\n原列表：{nums}")
print(f"长度：{len(nums)}")
print(f"最大值：{max(nums)}")
print(f"最小值：{min(nums)}")
print(f"求和：{sum(nums)}")
nums.sort()
print(f"排序后：{nums}")
nums.reverse()
print(f"反转后：{nums}")
print(f"1出现次数：{nums.count(1)}")

# 5. 列表推导式
squares = [x**2 for x in range(1, 6)]
print(f"\n平方列表：{squares}")

# ===== 元组 (Tuple) =====
print("\n========== 元组（不可修改的列表）==========")
point = (3, 4)
rgb = (255, 128, 0)
print(f"坐标：{point}，x={point[0]}，y={point[1]}")
print(f"颜色：{rgb}")
# point[0] = 5  # ❌ 报错！元组不可修改

# ===== 字典 (Dict) =====
print("\n========== 字典 ==========")

# 1. 创建字典
person = {
    "name": "小明",
    "age": 18,
    "city": "北京",
    "hobbies": ["编程", "读书", "游泳"]
}

# 2. 访问值
print(f"姓名：{person['name']}")
print(f"年龄：{person.get('age')}")
print(f"爱好：{person.get('hobbies')}")
print(f"不存在的键：{person.get('email', '未填写')}")  # 默认值

# 3. 修改字典
person["age"] = 19              # 修改
person["email"] = "xm@qq.com"  # 新增
del person["city"]              # 删除
print(f"\n修改后：{person}")

# 4. 遍历字典
print("\n遍历键值对：")
for key, value in person.items():
    print(f"  {key}: {value}")

print("\n所有键：", list(person.keys()))
print("所有值：", list(person.values()))

# 5. 字典推导式
word_lengths = {word: len(word) for word in ["Python", "Java", "Go", "Rust"]}
print(f"\n单词长度：{word_lengths}")

# ===== 集合 (Set) =====
print("\n========== 集合（自动去重）==========")
tags = {"Python", "编程", "学习", "Python", "编程"}  # 重复会被去掉
print(f"集合：{tags}")

a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7}
print(f"交集：{a & b}")
print(f"并集：{a | b}")
print(f"差集：{a - b}")

# ============================================================
# 🏋️ 练习题：
# 1. 统计一段文字中每个字符出现的次数（用字典）
# 2. 给定一个列表，去除重复元素并排序
# ============================================================
