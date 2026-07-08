# 存储所有学生信息的列表，每个学生为字典
students = []


def show_menu():
    print("\n===== 学生成绩管理系统 =====")
    print("1. 成绩录入")
    print("2. 成绩查询")
    print("3. 成绩统计")
    print("4. 退出系统")
    print("===========================")


def add_student():
    name = input("请输入学生姓名：")
    stu_id = input("请输入学生学号：")

    # 检查学号是否重复
    for stu in students:
        if stu["id"] == stu_id:
            print("错误：该学号已存在！")
            return

    scores = {}
    print("请输入科目和成绩（输入科目为 q 时结束录入）：")
    while True:
        subject = input("科目：")
        if subject == 'q':
            break
        try:
            score = float(input(f"{subject}成绩："))
            if 0 <= score <= 100:
                scores[subject] = score
            else:
                print("成绩需在0-100之间，请重新输入")
        except ValueError:
            print("请输入有效数字！")

    student = {
        "name": name,
        "id": stu_id,
        "scores": scores
    }
    students.append(student)
    print(f"学生 {name} 信息录入成功！")


def query_student():
    keyword = input("请输入要查询的学生姓名或学号：")
    found = False
    for stu in students:
        if stu["name"] == keyword or stu["id"] == keyword:
            found = True
            print(f"\n姓名：{stu['name']}")
            print(f"学号：{stu['id']}")
            print("各科成绩：")
            for sub, sc in stu["scores"].items():
                print(f"  {sub}: {sc}")
    if not found:
        print("未找到该学生信息")


def stat_student():
    stu_id = input("请输入要统计的学生学号：")
    for stu in students:
        if stu["id"] == stu_id:
            scores_list = list(stu["scores"].values())
            if not scores_list:
                print("该学生暂无成绩数据")
                return
            avg = sum(scores_list) / len(scores_list)
            max_sc = max(scores_list)
            min_sc = min(scores_list)
            print(f"\n学生 {stu['name']} 成绩统计：")
            print(f"平均分：{avg:.2f}")
            print(f"最高分：{max_sc}")
            print(f"最低分：{min_sc}")
            return
    print("未找到该学生信息")


# 主程序循环
while True:
    show_menu()
    choice = input("请输入选项(1-4)：")
    if choice == '1':
        add_student()
    elif choice == '2':
        query_student()
    elif choice == '3':
        stat_student()
    elif choice == '4':
        print("系统已退出")
        break
    else:
        print("输入无效，请输入1-4的数字")