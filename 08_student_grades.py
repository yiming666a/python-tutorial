# ============================================================
# 第08章：综合练习 - 学生成绩管理系统
# ============================================================
# 综合运用：变量、条件、循环、函数、列表、字典、文件读写
# ============================================================

import json
import os

DATA_FILE = "grades.json"

# ===== 数据操作函数 =====

def load_data():
    """从文件加载数据"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_data(students):
    """保存数据到文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)

def get_grade(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A（优秀）"
    elif score >= 80:
        return "B（良好）"
    elif score >= 70:
        return "C（中等）"
    elif score >= 60:
        return "D（及格）"
    else:
        return "F（不及格）"

# ===== 业务功能函数 =====

def add_student(students, name, scores):
    """添加学生"""
    # 检查是否已存在
    for s in students:
        if s["name"] == name:
            print(f"❌ 学生 '{name}' 已存在！")
            return
    avg = sum(scores.values()) / len(scores)
    student = {
        "name": name,
        "scores": scores,
        "average": round(avg, 2)
    }
    students.append(student)
    save_data(students)
    print(f"✅ 已添加学生：{name}，平均分：{avg:.2f}")

def list_students(students):
    """列出所有学生"""
    if not students:
        print("暂无学生数据")
        return
    print(f"\n{'姓名':<8} {'语文':<6} {'数学':<6} {'英语':<6} {'平均分':<8} {'等级'}")
    print("-" * 50)
    for s in sorted(students, key=lambda x: x["average"], reverse=True):
        scores = s["scores"]
        print(
            f"{s['name']:<8} "
            f"{scores.get('语文', '-'):<6} "
            f"{scores.get('数学', '-'):<6} "
            f"{scores.get('英语', '-'):<6} "
            f"{s['average']:<8} "
            f"{get_grade(s['average'])}"
        )

def find_student(students, name):
    """查找学生"""
    for s in students:
        if s["name"] == name:
            return s
    return None

def show_statistics(students):
    """显示统计信息"""
    if not students:
        print("暂无数据")
        return
    averages = [s["average"] for s in students]
    print(f"\n📊 班级统计")
    print(f"  学生人数：{len(students)}")
    print(f"  班级平均分：{sum(averages)/len(averages):.2f}")
    print(f"  最高分：{max(averages)}")
    print(f"  最低分：{min(averages)}")

    # 成绩分布
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for s in students:
        grade = get_grade(s["average"])[0]
        grade_count[grade] += 1
    print(f"\n  成绩分布：")
    for grade, count in grade_count.items():
        bar = "█" * count
        print(f"    {grade}: {bar} ({count}人)")

# ===== 主程序 =====

def main():
    print("=" * 50)
    print("     🎓 学生成绩管理系统")
    print("=" * 50)

    # 初始化示例数据
    students = load_data()
    if not students:
        print("初始化示例数据...")
        add_student(students, "小明", {"语文": 88, "数学": 92, "英语": 85})
        add_student(students, "小红", {"语文": 95, "数学": 87, "英语": 91})
        add_student(students, "小李", {"语文": 72, "数学": 68, "英语": 75})
        add_student(students, "小张", {"语文": 60, "数学": 55, "英语": 62})
        add_student(students, "小王", {"语文": 98, "数学": 96, "英语": 94})

    # 展示功能
    print("\n📋 所有学生成绩：")
    list_students(students)

    show_statistics(students)

    print("\n🔍 查找学生'小红'：")
    student = find_student(students, "小红")
    if student:
        print(f"  姓名：{student['name']}")
        print(f"  各科成绩：{student['scores']}")
        print(f"  平均分：{student['average']}")
        print(f"  等级：{get_grade(student['average'])}")

    # 清理数据文件
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
        print(f"\n（测试数据文件 {DATA_FILE} 已清理）")

if __name__ == "__main__":
    main()

# ============================================================
# 🏋️ 扩展练习：
# 1. 添加"删除学生"功能
# 2. 添加"修改成绩"功能
# 3. 添加"导出为 CSV"功能
# 4. 用 input() 实现交互式菜单
# ============================================================
