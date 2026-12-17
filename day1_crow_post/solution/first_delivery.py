"""乌鸦邮局 · 第 1 天 / 约 30 分钟

在这个文件所在的目录运行  py -3 first_delivery.py
先运行一次，再完成下面两个 TODO。今天只投真信，路线用 L / M / R。
可以直接改这个文件。自测区相当于你的第一份游戏规则说明。
"""

import random


def score_round(route: str, guess: str) -> int:
    """收到两条合法路线。乌鸦猜中得 0 分，没猜中得 1 分。"""
    # TODO 1：用一条判断写出这轮的得分。删掉下面的占位语句。
    if route == guess:
        return 0
    else:
        return 1


def normalize_route(text: str) -> str:
    """去掉首尾空格并转为大写。只有 L、M、R 合法，其余返回空字符串。"""
    # TODO 2：试试字符串的 strip 和 upper 方法。删掉下面的占位语句。
    text = text.strip().upper()
    if text in ("L","M","R"):
        return text
    else:
        return ""


# 先在上面动手。下面提供自测和试玩入口，理解之后可以自己重写。
def check(label, function, cases):
    passed = 0
    for args, expected in cases:
        try:
            actual = function(*args)
        except NotImplementedError:
            print(f"[ ] {label} 还没写，先试试 {function.__name__}{args}，预期 {expected!r}")
            return False
        if type(actual) is type(expected) and actual == expected:
            passed += 1
        else:
            print(f"  {function.__name__}{args} 返回 {actual!r}，预期 {expected!r}")
    print(f"{label} 通过 {passed}/{len(cases)}")
    return passed == len(cases)


def run_checks():
    scoring = check("计分", score_round, [
        (("L", "L"), 0), (("L", "M"), 1), (("L", "R"), 1),
        (("M", "L"), 1), (("M", "M"), 0), (("M", "R"), 1),
        (("R", "L"), 1), (("R", "M"), 1), (("R", "R"), 0),
    ])
    parsing = check("输入", normalize_route, [
        ((" l ",), "L"), (("M",), "M"), (("r",), "R"),
        (("",), ""), (("   ",), ""), (("x",), ""), (("LM",), ""),
    ])
    return scoring and parsing


def play_once():
    guess = random.choice(["L", "M", "R"])
    while True:
        route = normalize_route(input("投一封真信，输入 L 左 / M 中 / R 右，回车确认 > "))
        if route:
            break
        print("路线无效，请重试。本轮乌鸦不会重新选路。")
    points = score_round(route, guess)
    print(f"你走 {route} 路，乌鸦猜 {guess} 路。得分 {points}/1")
    print("下一关：让 play_once 返回得分，自己用循环完成十轮并统计总分。")


if __name__ == "__main__":
    print("乌鸦邮局 / 第一封信")
    if run_checks():
        print("全部通过。现在试投一封信！")
        play_once()
    else:
        print("练习提示：先做 TODO 1，保存后重新运行。每次只改一个地方。")

