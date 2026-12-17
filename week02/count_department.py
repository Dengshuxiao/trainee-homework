import json
import sys

# 取第一个参数作为 JSON 文件路径，没传就用默认的 contacts.json
path = sys.argv[1] if len(sys.argv) > 1 else "contacts.json"

try:
    # 打开文件并解析成 Python 的列表
    with open(path, "r", encoding="utf-8") as f:
        people = json.load(f)
except FileNotFoundError:
    print(f"找不到文件：{path}")
    sys.exit(1)
except json.JSONDecodeError:
    print("JSON 文件格式错误，请检查文件内容。")
    sys.exit(1)

# 用字典统计每个部门的人数
counts = {}
for person in people:
    dept = person["department"]
    counts[dept] = counts.get(dept, 0) + 1

# 打印结果
print("部门人数统计：")
for dept, num in counts.items():
    print(f"  {dept}: {num} 人")
