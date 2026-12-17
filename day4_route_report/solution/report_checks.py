"""路线日报的自测。固定每一轮的数据，便于复现结果。"""

from math import isclose


def check_counts(count_routes):
    # 玩家路线、乌鸦路线、预期统计。被截获的信也走过一条路。
    cases = [
        ("LLM", "MLR", {"L": 2, "M": 1, "R": 0}),
        ("", "", {"L": 0, "M": 0, "R": 0}),
        ("RRR", "RRR", {"L": 0, "M": 0, "R": 3}),
        ("LLMM", "LMLM", {"L": 2, "M": 2, "R": 0}),
        ("MRMLM", "LLLLL", {"L": 1, "M": 3, "R": 1}),
        ("LMRLMRLMRL", "LLLLLMMLLR", {"L": 4, "M": 3, "R": 3}),
    ]
    for routes, guesses, expected in cases:
        records = [
            {"route": route, "guess": guess, "points": int(route != guess)}
            for route, guess in zip(routes, guesses)
        ]
        before = [record.copy() for record in records]
        actual = count_routes(records)
        if records != before:
            print("统计时要保留原来的投递记录。请只修改 counts。")
            return False
        if (type(actual) is not dict or actual != expected
                or any(type(n) is not int for n in actual.values())):
            print(f"玩家路线 {routes or '（空邮袋）'}。预期 {expected}，实际得到 {actual!r}。")
            print("每封信都算一次，别漏掉得 0 分的信。三条路线的次数都应该是整数。")
            return False
    print("通过 · 选路次数正确，没走过的路线也保留了 0。")
    return True


def check_shares(route_share):
    cases = [(4, 10, 0.4), (1, 3, 1 / 3), (0, 5, 0.0), (5, 5, 1.0), (0, 0, 0.0)]
    for times, total, expected in cases:
        actual = route_share(times, total)
        if type(actual) not in (int, float) or not isclose(actual, expected):
            print(f"route_share({times}, {total}) 预期返回 {expected}，实际得到 {actual!r}。")
            print("请返回 0 到 1 之间的数。先保留完整精度，日报会负责显示百分数。")
            return False
    print("通过 · 路线占比正确，空邮袋也能处理。")
    return True


def check_busiest(busiest_routes):
    cases = [
        ({"L": 0, "M": 1, "R": 3}, ["R"]),
        ({"L": 4, "M": 3, "R": 3}, ["L"]),
        ({"L": 2, "M": 2, "R": 0}, ["L", "M"]),
        ({"R": 2, "M": 1, "L": 2}, ["L", "R"]),
        ({"L": 1, "M": 1, "R": 1}, ["L", "M", "R"]),
        ({"L": 0, "M": 0, "R": 0}, []),
    ]
    for counts, expected in cases:
        actual = busiest_routes(counts.copy())
        if actual != expected:
            print(f"次数为 {counts}。预期 {expected}，实际得到 {actual!r}。")
            print("按 L、M、R 的顺序逐个比较，全部比较完再返回列表。")
            return False
    print("通过 · 能找到最常走的路线，并列时也没有遗漏。")
    return True


def run_checks(count_routes, route_share, busiest_routes):
    checks = [
        ("统计次数。玩家依次走 L、L、M，共三封信。", check_counts, count_routes),
        ("计算占比。十封信有四封走左路。", check_shares, route_share),
        ("找出最常走的路线。并列第一的路线全部保留。", check_busiest, busiest_routes),
    ]
    for step, (title, check, function) in enumerate(checks, start=1):
        print(f"\n自测 {step} · {title}")
        try:
            if not check(function):
                return False
        except NotImplementedError:
            print(f"待完成 · 在 route_report.py 找到 TODO {step}，替换下面的占位语句。")
            return False
        except KeyError as error:
            print(f"请检查 TODO {step}。字典中找不到键 {error}。")
            print('record 用 "route" 读出路线，counts 的三个键是 "L"、"M"、"R"。')
            return False
        except ZeroDivisionError:
            print("总封数为 0 时需要提前返回 0.0，不能除以 0。")
            return False
        except (NameError, TypeError, AttributeError) as error:
            print(f"请检查 TODO {step}。{type(error).__name__} · {error}")
            return False
    return True
