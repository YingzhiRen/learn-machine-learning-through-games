# Day 2 · 乌鸦邮局 · 十封信

[学习目录](../README.md) · [Day 1 的代码](../day1_crow_post/solution/first_delivery.py) · [原题](starter/ten_letters.py) · [动手练习](solution/ten_letters.py) · [笔记](NOTES.md)

邮袋里有十封信。每投一封，乌鸦就选一条路等你。猜中得 0 分，避开它得 1 分。输错路线时，信还在手里，乌鸦也留在原地。十封信都投完，再数一数送达了几封。

**今天的问题**　上一关已经能显示每轮得分了，为什么程序还没法把十轮的分数加起来？

## 先运行一次

在 VS Code 打开 `solution/ten_letters.py`，点右上角的 ▶。也可以在仓库根目录运行下面的命令。只用 Python 标准库。

```sh
py -3.14 day2_ten_letters/solution/ten_letters.py
```

第一次运行时，程序会替你投递一封信。乌鸦固定在 `M`，玩家走 `L`。先猜猜下面两行会不会显示同一个分数。

```text
屏幕显示 → 你走 L 路，乌鸦猜 M 路。得分 1/1
函数返回 → None
```

这就是第一道练习的起点。想从头独立挑战，可以把整个 `starter/` 复制到仓库外再练。两个 Python 文件要放在一起。

## 用十分钟读懂 Day 1 的后半段

打开 [Day 1 的个人解法](../day1_crow_post/solution/first_delivery.py)。先从最下面读起，顺着函数调用往回找。

| 阅读顺序 | 在代码里找什么 | 观察哪件事 |
| --- | --- | --- |
| 1 | [第 72–78 行](../day1_crow_post/solution/first_delivery.py#L72-L78) · `__main__` | 直接运行文件时，先做自测。只有 `run_checks()` 返回 `True`，才会进入游戏。 |
| 2 | [第 47–57 行](../day1_crow_post/solution/first_delivery.py#L47-L57) · `run_checks` | 这里列出了 9 个计分例子和 7 个输入例子。`scoring and parsing` 要求两组都通过。 |
| 3 | [第 31–44 行](../day1_crow_post/solution/first_delivery.py#L31-L44) · `check` | 逐个调用待测函数，同时检查结果的类型和值。`passed += 1` 每次把通过数加一。 |
| 4 | [第 60–69 行](../day1_crow_post/solution/first_delivery.py#L60-L69) · `play_once` | 乌鸦先选路，玩家可以重输，选对格式后才计分。最后两行把消息显示在屏幕上。 |

### 跟踪一个测试

在第 49 行找 `(("L", "M"), 1)`。`for args, expected in cases` 取出这组数据时，`args` 是 `("L", "M")`，`expected` 是 `1`。

这里的 `function` 指向你写的 `score_round`。`function(*args)` 把两个参数拆开传进去，相当于调用 `score_round("L", "M")`。它返回整数 `1`，与预期一致，通过数就加一。

原题里的 `raise NotImplementedError` 也和这段代码有关。遇到尚未完成的函数时，`except NotImplementedError` 会接住这个异常，打印练习提示。

### 跟踪一次输错路线的投递

假设乌鸦守在 `M`，先输入 `LM`，再输入 `" l "`。在终端里只输入字母和空格，双引号用来标出空格的位置。

| 玩家输入 | `normalize_route` 返回 | 接下来执行什么 |
| --- | --- | --- |
| `"LM"` | `""` | 空字符串在 `if route` 中视为假，继续 `while` 循环。 |
| `" l "` | `"L"` | 非空字符串视为真，执行 `break` 跳出循环。 |

`random.choice` 位于 `while` **上方**，所以两次输入共用同一次猜测。跳出循环后，`score_round("L", "M")` 把 `1` 交给 `points`。`print` 显示分数，而 `play_once` 执行到末尾没有显式返回值，调用它的代码拿到的是 `None`。

动手前再想两个例子。`" m "` 和 `"L R"` 哪一个会让程序重新询问路线？可以在 Day 1 的游戏里试一试，无需修改旧文件。

## 今天只改 Day 2 的两个地方

### TODO 1 · 把一封信的得分交出来

在 [练习副本](solution/ten_letters.py) 里找到 `play_once` 的最后一行注释。保留屏幕上的提示，让调用它的程序也能拿到整数 `0` 或 `1`。保存后再运行。看到两次单轮测试通过，就可以做下一题。

### TODO 2 · 数一数送达了几封

在 `play_mailbag(count)` 里替换占位语句。先想象邮袋里只有三封信，每次调用 `play_once()` 都能得到一个分数。

| 投递 | 开始前 | 第一封 | 第二封 | 第三封 |
| --- | ---: | ---: | ---: | ---: |
| 本轮得分 | — | 1 | 0 | 1 |
| 累计得分 | 0 | 1 | 1 | 2 |

<details>
<summary>卡住时再展开，看看循环怎么写</summary>

先跑一个无关的小例子，观察每次循环后 `total` 的变化。

```python
total = 0
for i in range(3):
    total += 2
    print(total)
```

`range(3)` 依次提供 `0`、`1`、`2`，循环执行三次。`total += 2` 相当于 `total = total + 2`。换成投信游戏，循环次数由谁决定？每次增加的分数从哪里来？如果第一轮就执行 `return`，剩下的信会怎样？

</details>

## 怎样算完成

- [ ] 单轮送达返回整数 `1`，被截获返回整数 `0`。
- [ ] 三封信得分依次为 `1、0、1` 时，总分为 `2`。中途输错一次仍然只消耗三封信。
- [ ] 空邮袋直接得到 `0`。十封信的固定测试通过后，程序进入正式游戏。
- [ ] 自己玩一局，确认送达数与截获数相加为 `10`。

自动试投用的路线写在 [delivery_checks.py](solution/delivery_checks.py) 里，每次运行都一样，方便比较修改前后的结果。正式游戏中乌鸦才随机选路。今天只需读懂测试在检查什么，先把两个练习函数写好。
