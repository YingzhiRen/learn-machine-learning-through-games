"""Day 3 的自测。用固定路线代替随机选路，正式游戏不受影响。"""

import random
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch


def check_record(record, route, guess):
    if type(record) is not dict:
        print(f"需要返回一个字典，实际收到 {record!r}。")
        return False
    if set(record) != {"route", "guess", "points"}:
        print('请检查三个键的拼写，应该是 "route"、"guess"、"points"。')
        return False
    if record["route"] != route or record["guess"] != guess:
        print(f"玩家走 {route}，乌鸦猜 {guess}，实际记录为 {record!r}。检查顺序和变量。")
        return False
    expected = 0 if route == guess else 1
    if type(record["points"]) is not int or record["points"] != expected:
        print(f"这封信的得分应为整数 {expected}，实际记录为 {record['points']!r}。")
        return False
    return True


def check_one(make_record):
    for route in "LMR":
        for guess in "LMR":
            if not check_record(make_record(route, guess), route, guess):
                return False
    print("通过 · 9 种路线组合都能生成正确的记录。")
    return True


def check_bags(play_mailbag):
    # 每组依次给出乌鸦路线、模拟输入、有效路线和送达数。
    cases = [
        ("MLR", [" l ", "X", "LM", "L", "m"], "LLM", 2),
        ("", [], "", 0),
        ("LL", ["L", "L"], "LL", 0),
        ("LMRLMRLMRL", list("LLRMMRMRLM"), "LLRMMRMRLM", 6),
    ]
    bags = []
    for guesses, entries, routes, expected in cases:
        count = len(routes)
        with (
            patch.object(random, "choice", side_effect=guesses) as draw,
            patch("builtins.input", side_effect=entries) as read,
            redirect_stdout(StringIO()),
        ):
            records = play_mailbag(count)

        if type(records) is not list:
            print("请返回整个列表。注意 append 会修改原列表，它自己返回 None。")
            return None
        if len(records) != count:
            print(f"应有 {count} 条记录，实际有 {len(records)} 条。检查 append 和 return 的缩进。")
            return None
        if draw.call_count != count or read.call_count != len(entries):
            print("检查每封信的投递次数。输错路线时，乌鸦应该留在原处。")
            return None
        for record, route, guess in zip(records, routes, guesses):
            if not check_record(record, route, guess):
                return None
        bags.append((records, expected))
    print("通过 · 重试不多记，空邮袋、重复记录和十封信的顺序都正确。")
    return bags


def check_totals(total_score, bags):
    for records, expected in bags:
        original = [r.copy() for r in records]
        with patch("builtins.input", side_effect=()), patch.object(random, "choice", side_effect=()):
            actual = total_score(records)
        if records != original:
            print("计算总分时保留原始记录，之后还要显示它们。")
            return False
        if type(actual) is not int or actual != expected:
            print(f"{len(records)} 封信应得 {expected} 分，实际得到 {actual!r}。")
            print("逐条读取得分，检查 return 是否在循环结束后执行。")
            return False
    print("通过 · 从记录计算的总分与实际送达数一致。")
    return True


def run_checks(make_record, play_mailbag, total_score):
    step = 1
    try:
        print("\n自测 1 · 一封信。玩家走 L，乌鸦猜 M，得分为 1。")
        if not check_one(make_record):
            return False

        step = 2
        print("\n自测 2 · 一个邮袋。三封信，中途输错两次，仍应留下三条记录。")
        bags = check_bags(play_mailbag)
        if bags is None:
            return False

        step = 3
        print("\n自测 3 · 复核总分。得分依次为 1、0、1 时，应返回整数 2。")
        return check_totals(total_score, bags)
    except NotImplementedError:
        print(f"待完成 · 请在 delivery_log.py 找到 TODO {step}，替换它下面的占位语句。")
    except (TypeError, KeyError, NameError, AttributeError, IndexError) as error:
        print(f"请检查 TODO {step}。{type(error).__name__} · {error}")
        print("record 是一封信的字典，records 是装着这些字典的列表。")
    except StopIteration:
        print("模拟输入或路线已经用完。每封信只投一次，统计总分时不要重新投信。")
    return False
