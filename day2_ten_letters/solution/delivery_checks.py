"""自动试投。测试时固定乌鸦的路线，替玩家输入，正式游戏仍由玩家选择。"""

import random
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch


def trial(label, action, guesses, entries, expected, show_round=False):
    """按事先排好的路线试投，核对返回值和输入次数。"""
    screen = StringIO()
    try:
        with (
            patch.object(random, "choice", side_effect=guesses) as draw,
            patch("builtins.input", side_effect=entries) as read,
            redirect_stdout(screen),
        ):
            result = action()
    except NotImplementedError:
        print("待完成 · TODO 2 还留着占位语句。先试试只装 3 封信的邮袋。")
        return False
    except (StopIteration, RuntimeError) as error:
        # 生成器内部用完测试数据时，Python 会把 StopIteration 包装成 RuntimeError。
        if isinstance(error, RuntimeError) and not isinstance(error.__cause__, StopIteration):
            raise
        print(f"请检查 · {label} 多选了路线或多读了输入。检查投递次数和重试的位置。")
        return False
    except TypeError as error:
        print(f"请检查 · {label} 遇到类型错误，{error}")
        print("看一下参与加法的是不是两个整数。")
        return False

    if show_round:
        print("屏幕显示 →", screen.getvalue().strip() or "（没有输出）")
        print(f"函数返回 → {result!r}")
    if type(result) is not int or result != expected:
        print(f"请检查 · {label} 预期返回整数 {expected}，实际得到 {result!r}。")
        if result is None:
            print("提示 · 函数执行到末尾，没有交回得分。看看 return 写在哪里。")
        return False
    if draw.call_count != len(guesses) or read.call_count != len(entries):
        print(f"请检查 · {label} 预期乌鸦选路 {len(guesses)} 次，输入 {len(entries)} 次。")
        print(f"实际选路 {draw.call_count} 次，输入 {read.call_count} 次。循环提前结束了吗？")
        return False
    print(f"通过 · {label}")
    return True


def run_checks(play_once, play_mailbag):
    print("\n自测 1 · 乌鸦守在 M，程序替你输入 L。先观察下面两个结果。")
    if not trial("送达一封信", play_once, "M", ["L"], 1, show_round=True):
        return False
    if not trial("输错后重试，被乌鸦猜中", play_once, "R", ["LM", " r "], 0):
        return False

    print("\n自测 2 · 自动试投不同大小的邮袋。")
    cases = [
        ("三封信，中途输错一次", "MLR", ["L", "x", " l ", "M"], 2),
        ("空邮袋", "", [], 0),
        ("十封信", "LMRLMRLMRL", list("LLRMMRMRLM"), 6),
    ]
    for label, guesses, entries, expected in cases:
        count = len(guesses)
        if not trial(label, lambda: play_mailbag(count), guesses, entries, expected):
            return False
    return True
