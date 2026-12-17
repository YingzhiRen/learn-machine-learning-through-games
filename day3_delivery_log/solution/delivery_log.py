"""Day 3 · 乌鸦邮局 · 投递记录

先运行本文件。按顺序完成三个 TODO，每做完一处就保存并重新运行。
只需要替换三行 raise NotImplementedError，其余代码已经准备好。
"""

import random


def make_record(route: str, guess: str) -> dict:
    """把一封信的路线、乌鸦的猜测和得分放进同一个字典。"""
    points = score_round(route, guess)
    # TODO 1：返回一个字典，三个键分别是 "route"、"guess"、"points"。
    # 值要用这一轮的变量。换一条路线，记录也应该跟着变化。
    record = {
        "route": route,
        "guess": guess,
        "points": points
    }
    return record


def play_mailbag(count: int) -> list:
    """按投递顺序记录每一封信。空邮袋返回空列表。"""
    records = []
    for i in range(count):
        print(f"\n第 {i + 1} 封 / 共 {count} 封")
        record = play_once()
        # TODO 2：用 append 把刚拿到的 record 放到 records 末尾。
        records.append(record)
    return records


def total_score(records: list) -> int:
    """从已有记录计算送达总数，无需重新投递。"""
    total = 0
    for record in records:
        # TODO 3：读取这一条记录的得分，累加到 total。
        total += record["points"]
    return total


# 以下是前两天的规则和今天的显示功能。先读懂上面三个函数即可。
def score_round(route: str, guess: str) -> int:
    if route == guess:
        return 0
    else:
        return 1


def normalize_route(text: str) -> str:
    text = text.strip().upper()
    if text in ("L", "M", "R"):
        return text
    else:
        return ""


def play_once() -> dict:
    """有效输入才产生一条记录。重试时，乌鸦仍守在同一路线。"""
    guess = random.choice(["L", "M", "R"])
    while True:
        route = normalize_route(input("选路线，L 松林 / M 小镇 / R 灯塔 > "))
        if route:
            break
        print("路线无效，请重试。这次输入不会记入投递记录。")

    record = make_record(route, guess)
    if record["points"] == 0:
        print(f"乌鸦守在 {guess}，信被截获。")
    else:
        print(f"乌鸦守在 {guess}，信已送达。")
    return record


def show_log(records: list) -> None:
    print("\n乌鸦邮局 · 本局投递记录")
    print("轮次    玩家    乌鸦    得分")
    for number, record in enumerate(records, start=1):
        print(f" {number:>2}      {record['route']}       {record['guess']}       {record['points']}")
    delivered = total_score(records)
    print(f"\n共投递 {len(records)} 封，送达 {delivered} 封，截获 {len(records) - delivered} 封。")


if __name__ == "__main__":
    from log_checks import run_checks

    print("乌鸦邮局 · 投递记录")
    if run_checks(make_record, play_mailbag, total_score):
        print("\n全部自测通过。轮到你了，邮袋里有 10 封信。")
        records = play_mailbag(10)
        show_log(records)
