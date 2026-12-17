"""Day 4 · 乌鸦邮局 · 路线日报

先运行一次。按顺序完成三个 TODO，每次只替换一处 raise NotImplementedError。
每完成一处就保存并重新运行。下面的游戏和日报显示已经写好。
"""

import random

ROUTES = ("L", "M", "R")


def count_routes(records: list) -> dict:
    """统计玩家走过每条路的次数，包括被截获的信。"""
    counts = {"L": 0, "M": 0, "R": 0}
    for record in records:
        route = record["route"]
        # TODO 1：只给本次走的那条路加 1。route 已经是 "L"、"M" 或 "R"。
        raise NotImplementedError
    return counts


def route_share(times: int, total: int) -> float:
    """返回一条路的选择占比。例如 10 封信中走了 4 次，返回 0.4。"""
    if total == 0:
        return 0.0
    # TODO 2：用这条路的次数 times 和总封数 total 算出占比并返回。
    # 显示日报时会自动转换成百分数。
    raise NotImplementedError


def busiest_routes(counts: dict) -> list:
    """按 L、M、R 的顺序返回所有并列第一的路线。没有投递时返回空列表。"""
    busiest = []
    highest = max(counts.values())
    if highest == 0:
        return busiest

    for route in ROUTES:
        # TODO 3：如果这条路的次数等于 highest，就把路线字母加入 busiest。
        # 这次可以写两行。留意第二行的缩进。
        raise NotImplementedError
    return busiest


# 以下是日报显示和投递游戏。今天只需要改上面三个函数。
def show_report(records: list) -> None:
    counts = count_routes(records)
    total = len(records)
    sequence = " → ".join(record["route"] for record in records)
    print("\n乌鸦邮局 · 路线日报")
    print("投递顺序  " + (sequence or "暂无记录"))
    print("一颗星代表一次投递。")
    for route in ROUTES:
        times = counts[route]
        share = route_share(times, total)
        print(f"{route}  {'*' * times:<10}  {times:>2} 次  {share:>6.1%}")

    busiest = busiest_routes(counts)
    print(f"共 {total} 封，最常走的路线为 {'、'.join(busiest) if busiest else '无'}。")


def make_record(route: str, guess: str) -> dict:
    points = 0 if route == guess else 1
    return {"route": route, "guess": guess, "points": points}


def play_once() -> dict:
    guess = random.choice(ROUTES)
    while True:
        route = input("选路线，L 松林 / M 小镇 / R 灯塔 > ").strip().upper()
        if route in ROUTES:
            break
        print("无效输入不计入日报。请重新输入，乌鸦还在原地。")

    record = make_record(route, guess)
    message = "信已送达" if record["points"] == 1 else "信被截获"
    print(f"乌鸦守在 {guess}，{message}。")
    return record


def play_mailbag(count: int) -> list:
    records = []
    for i in range(count):
        print(f"\n第 {i + 1} 封 / 共 {count} 封")
        records.append(play_once())
    return records


def main() -> None:
    from report_checks import run_checks

    print("乌鸦邮局 · 路线日报")
    if not run_checks(count_routes, route_share, busiest_routes):
        return

    # 回放 Day 3 的示例，玩家和乌鸦的路线都固定，便于重复核对。
    example = "LMRLMRLMRL"
    guesses = "LLLLLMMLLR"
    sample = [make_record(route, guess) for route, guess in zip(example, guesses)]
    print("\n三组自测通过。先看 Day 3 的示例。")
    show_report(sample)

    print("\n挑战 · 用不同的顺序投十封信，让三条路的次数和示例完全相同。")
    answer = input("输入 Y 开始，直接回车结束 > ").strip().upper()
    if answer != "Y":
        return

    records = play_mailbag(len(sample))
    show_report(records)
    delivered = sum(record["points"] for record in records)
    print(f"本局送达 {delivered} 封，截获 {len(records) - delivered} 封。")
    if count_routes(records) != count_routes(sample):
        print("这次各路线的次数和示例不同。对照两份日报，看看哪条路走多了。")
    elif "".join(record["route"] for record in records) == example:
        print("次数和顺序都相同。下次试着交换两封走不同路线的信。")
    else:
        print("挑战成功！两局的路线次数完全相同，投递顺序却不同。")


if __name__ == "__main__":
    main()
