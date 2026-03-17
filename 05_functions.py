# ============================================================
# 第05章：函数
# ============================================================

# 1. 定义和调用函数
def greet():
    """最简单的函数"""
    print("你好！欢迎学习 Python！")

greet()  # 调用函数

# 2. 带参数的函数
def greet_person(name):
    print(f"你好，{name}！")

greet_person("小明")
greet_person("小红")

# 3. 带返回值的函数
def add(a, b):
    """计算两数之和"""
    return a + b

result = add(3, 5)
print(f"\n3 + 5 = {result}")

# 4. 默认参数
def introduce(name, age=18, city="北京"):
    print(f"我叫{name}，{age}岁，来自{city}")

introduce("小明")                    # 使用默认值
introduce("小红", 20)                # 覆盖 age
introduce("小李", 25, "上海")        # 覆盖所有

# 5. 关键字参数
print()
introduce(name="小张", city="广州", age=22)  # 顺序可以不同

# 6. 可变参数 *args
def sum_all(*numbers):
    """计算任意多个数的和"""
    total = 0
    for num in numbers:
        total += num
    return total

print(f"\n求和：{sum_all(1, 2, 3)}")
print(f"求和：{sum_all(1, 2, 3, 4, 5, 6)}")

# 7. 关键字可变参数 **kwargs
def print_info(**info):
    """打印任意键值对信息"""
    for key, value in info.items():
        print(f"  {key}: {value}")

print("\n个人信息：")
print_info(姓名="小明", 年龄=18, 爱好="编程", 城市="北京")

# 8. 递归函数
def factorial(n):
    """计算 n 的阶乘（递归）"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"\n5! = {factorial(5)}")   # 120
print(f"10! = {factorial(10)}")  # 3628800

# 9. Lambda 匿名函数
print("\n--- Lambda 函数 ---")
square = lambda x: x ** 2
print(f"5的平方 = {square(5)}")

# 配合 sorted 使用
students = [("小明", 85), ("小红", 92), ("小李", 78)]
sorted_students = sorted(students, key=lambda s: s[1], reverse=True)
print("按成绩排序：")
for name, score in sorted_students:
    print(f"  {name}: {score}")

# 10. 函数作为参数（高阶函数）
def apply(func, value):
    return func(value)

print(f"\napply(square, 6) = {apply(square, 6)}")

# ============================================================
# 🏋️ 练习题：
# 1. 编写函数判断一个数是否是质数
# 2. 编写函数将摄氏度转换为华氏度（F = C × 9/5 + 32）
# ============================================================
