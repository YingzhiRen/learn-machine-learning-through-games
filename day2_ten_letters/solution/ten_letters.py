"""Day 2 · 乌鸦邮局 · 十封信

先运行一次，观察屏幕上的得分和函数的返回值。今天只动手改两个 TODO。
"""

import random


# 这两个函数沿用 Day 1 的解法。
def score_round(route: str, guess: str) -> int:
    """乌鸦猜中得 0 分，没猜中得 1 分。"""
    if route == guess:
        return 0
    else:
        return 1


def normalize_route(text: str) -> str:
    """把有效路线转换为大写，输入无效时返回空字符串。"""
    text = text.strip().upper()
    if text in ("L", "M", "R"):
        return text
    else:
        return ""


def play_once() -> int:
    """投递一封信。输入错误时重新输入，乌鸦始终守在同一条路上。"""
    guess = random.choice(["L", "M", "R"])
    while True:
        route = normalize_route(input("选路线，L 松林 / M 小镇 / R 灯塔 > "))
        if route:
            break
        print("路线无效，请重试。这封信还在邮袋里。")

    points = score_round(route, guess)
    print(f"你走 {route} 路，乌鸦猜 {guess} 路。得分 {points}/1")
    # TODO 1：保留上面的显示，把这一轮的整数得分交给调用者。
    return points


def play_mailbag(count: int) -> int:
    """投递 count 封信，返回总得分。空邮袋的总分是 0。"""
    # TODO 2：把下面的占位语句换成你的代码。
    # 从 0 分开始。每封信调用一次 play_once()，把这一轮的分数加起来。
    # 想一想，什么时候才能把总分交出去？
    total_score = 0
    for i in range(count):
        total_score += play_once()
    return total_score


if __name__ == "__main__":
    from delivery_checks import run_checks

    print("乌鸦邮局 · 十封信")
    if run_checks(play_once, play_mailbag):
        print("\n试投结束。现在轮到你了，邮袋里有 10 封信。")
        delivered = play_mailbag(10)
        print(f"\n送达 {delivered} 封，截获 {10 - delivered} 封。")
