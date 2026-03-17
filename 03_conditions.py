# ============================================================
# 第03章：条件判断
# ============================================================

# 1. 基本 if-else
score = 85

if score >= 90:
    print("优秀 🏆")
elif score >= 80:
    print("良好 👍")
elif score >= 60:
    print("及格 ✅")
else:
    print("不及格 ❌")

# 2. 比较运算符
print("\n--- 比较运算符 ---")
a, b = 10, 20
print(f"{a} > {b}  → {a > b}")
print(f"{a} < {b}  → {a < b}")
print(f"{a} == {b} → {a == b}")
print(f"{a} != {b} → {a != b}")
print(f"{a} >= {b} → {a >= b}")
print(f"{a} <= {b} → {a <= b}")

# 3. 逻辑运算符
print("\n--- 逻辑运算符 ---")
age = 20
has_id = True

# and：两个条件都要满足
if age >= 18 and has_id:
    print("可以进入 ✅")

# or：满足其中一个即可
is_vip = False
has_coupon = True
if is_vip or has_coupon:
    print("享受折扣 🎉")

# not：取反
is_raining = False
if not is_raining:
    print("今天适合出门 ☀️")

# 4. 嵌套条件
print("\n--- 嵌套条件 ---")
temperature = 28
is_sunny = True

if temperature > 25:
    if is_sunny:
        print("天气炎热且晴朗，记得防晒！")
    else:
        print("天气炎热但多云，还好")
else:
    print("天气凉爽，舒适")

# 5. 三元表达式（一行写完 if-else）
print("\n--- 三元表达式 ---")
num = 7
result = "奇数" if num % 2 != 0 else "偶数"
print(f"{num} 是 {result}")

# 6. in 运算符
print("\n--- in 运算符 ---")
fruits = ["苹果", "香蕉", "橙子"]
if "苹果" in fruits:
    print("有苹果 🍎")
if "葡萄" not in fruits:
    print("没有葡萄 🍇")

# ============================================================
# 🏋️ 练习题：
# 1. 判断一个年份是否是闰年（能被4整除但不能被100整除，或能被400整除）
# 2. 根据 BMI 值（体重kg/身高m²）输出体重状态
# ============================================================
