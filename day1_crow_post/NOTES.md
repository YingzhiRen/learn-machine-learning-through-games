# Day 1 · 乌鸦邮局的计分与输入检查

[游戏说明](README.md) · [原始练习](starter/first_delivery.py) · [我的代码](solution/first_delivery.py)

## 1. 送信路线与计分规则

我是送信的邮递员，面前有三条路。乌鸦会提前选一条路，等着截走我的信。

- 🌲 `L` 走左边的松林
- 🏠 `M` 穿过中间的小镇
- 🗼 `R` 去右边的灯塔

| 我选的路 | 乌鸦猜的路 | 结果     | 我的得分 |
| -------- | ---------- | -------- | -------: |
| `L`    | `L`      | 信被截获 |        0 |
| `L`    | `M`      | 成功送达 |        1 |
| `R`    | `L`      | 成功送达 |        1 |
| `M`    | `M`      | 信被截获 |        0 |

看表格的前两行，我两次都走松林，得分却不同。要算出这一轮的分数，只需要判断**我和乌鸦选的路线是否相同**。

## 2. 用 `score_round` 计算这一轮的得分

### 读懂函数的第一行

```python
def score_round(route: str, guess: str) -> int:
```

| 写法            | 在这个函数里的含义                          |
| --------------- | ------------------------------------------- |
| `def`         | 定义一个函数                                |
| `score_round` | 函数名，意思是计算本轮得分                  |
| `route`       | 第一个参数，我选的路线                      |
| `guess`       | 第二个参数，乌鸦猜的路线                    |
| `: str`       | 标注参数的预期类型为字符串，例如 `"L"`    |
| `-> int`      | 标注函数预期返回整数，这里是 `0` 或 `1` |

### 用 `if / else` 分两种情况

我用下面的判断替换了占位代码。`if` 后面写条件，条件成立就执行它下面缩进的代码，否则执行 `else` 下面的代码。

```python
def score_round(route: str, guess: str) -> int:
    if route == guess:
        return 0
    else:
        return 1
```

- `==` 判断两个值是否相等。`route == guess` 成立时，乌鸦猜中了。
- `!=` 判断两个值是否不相等。`route != guess` 成立时，信就送到了。
- `return` 把结果交给调用函数的代码，并结束这次调用。

可以简写：

```python
return 0 if route == guess else 1
```

叫作**条件表达式**，也叫三元表达式。读可以先看中间的条件 `route == guess`。条件成立就返回左边的 `0`，否则返回右边的 `1`。

## 3. 用 `normalize_route` 处理玩家的输入

```python
def normalize_route(text: str) -> str:
```

玩家想走左路，可能输入 `"L"`、`"l"`，也可能输入带空格的 `" l "`。这三种写法都应该被认作左路。遇到空白或无关内容时，函数返回空字符串 `""`，让玩家重新输入。

### 用 `strip()` 去掉首尾空白

```python
text = "  hello  "
print(text.strip())  # 输出 hello
```

### 用 `upper()` 把字母转成大写

```python
text = "hello"
print(text.upper())  # 输出 HELLO
```

### 用 `in` 检查输入是否在允许的选项里

先用水果举例。只要 `fruit` 的值是列表中的一个元素，条件就成立。

```python
fruit = "apple"

if fruit in ["apple", "banana", "orange"]:
    print("合法水果")
```

回到游戏里，允许的选项换成了 `("L", "M", "R")`。输入 `"LM"` 时 不能通过检查。

## 4. 先打印游戏名

读 [first_delivery.py](solution/first_delivery.py) 时，可以先从文件最下面找到游戏的入口。下面摘出测试通过时会执行的几行。

```python
if __name__ == "__main__":
    print("乌鸦邮局 / 第一封信")
    if run_checks():
        print("全部通过。现在试投一封信！")
        play_once()
```

Python 从上往下执行文件。遇到 `def score_round(...)` 时，它先定义函数。等到代码调用 `score_round("L", "M")` 时，函数体里的计分逻辑才会执行。

- 直接运行这个文件时，`__name__` 的值是 `"__main__"`，程序会打印游戏名，接着运行自测。
- 在另一个文件中写 `import first_delivery` 时，`__name__` 的值是 `"first_delivery"`，可以复用里面的函数，游戏不会自动开始。

`run_checks()` 最后执行 `return scoring and parsing`。`scoring` 代表计分测试的结果，`parsing` 代表输入测试的结果。`and` 要求两者都为 `True` 才能进入 `play_once()`。只要有一组返回 `False`，程序就会执行原文件里的 `else` 分支，显示练习提示。

## 5. 用 `check()` 验证函数的返回值

从 9 个计分测试中取出两个，看看 `check(label, function, cases)` 收到了什么。

```python
cases = [
    (("L", "L"), 0),
    (("L", "M"), 1),
]
scoring = check("计分", score_round, cases)
```

`"计分"` 是测试名称。`score_round` 后面没有括号，表示把函数本身交给 `check`，由它来调用。`cases` 是一个列表，里面每个元组都存着一组输入和预期结果。

在 `check` 函数里，先看取出数据和调用函数这两行。

```python
for args, expected in cases:
    actual = function(*args)
```

第二次循环取到 `(("L", "M"), 1)` 时，发生了两次**解包**。

1. `args, expected` 把这条测试拆成两部分。`args` 得到元组 `("L", "M")`，`expected` 得到整数 `1`。
2. `function(*args)` 将元组里的两个元素分别传给函数，相当于 `score_round("L", "M")`。实际返回值 `actual` 是 `1`。

`a * b` 中的 `*` 表示乘法，`function(*args)` 中的 `*` 用来展开参数。去掉它，`score_round(args)` 就只收到了一个元组，还缺少第二个参数 `guess`。

### 同时比较数据类型和值

```python
if type(actual) is type(expected) and actual == expected:
    passed += 1
```

`type()` 取出数据类型。这里用 `is` 检查两个类型是否为同一个类型，再用 `==` 比较两个值。假设计分题要求返回整数 `1`，只比较值就会漏掉一些错误。

| 实际返回值 | 类型             | 与 `1` 的值相等吗？ | 计分测试通过吗？ |
| ---------- | ---------------- | --------------------- | ---------------- |
| `1`      | `int` 整数     | 是                    | 通过             |
| `"1"`    | `str` 字符串   | 否                    | 不通过           |
| `1.0`    | `float` 浮点数 | 是                    | 不通过           |
| `True`   | `bool` 布尔值  | 是                    | 不通过           |

`"1"` 和 `1` 看起来很像。用 `int("1")` 可以把字符串转成整数。类似地，`"10" + "20"` 得到 `"1020"`，而 `int("10") + int("20")` 得到 `30`。

### 循环次数、通过数和总题数

`passed` 从 `0` 开始。每通过一题就执行一次 `passed += 1`，相当于 `passed = passed + 1`。

回到原文件里的全部 9 个计分测试。假设 9 个测试都跑完了，其中 2 个分数算错了。

| 代码                            | 数的是什么             | 结果 |
| ------------------------------- | ---------------------- | ---- |
| `for args, expected in cases` | 遍历了多少条测试数据   | 9 次 |
| `passed += 1`                 | 有多少次通过了检查     | 7 次 |
| `len(cases)`                  | 测试列表里有多少条数据 | 9 条 |

测试失败不会改变列表长度。最后一句 `return passed == len(cases)` 比较的是 `7 == 9`，返回 `False`。

## 6. 用 `while` 循环处理无效输入

```python
guess = random.choice(["L", "M", "R"])
while True:
    route = normalize_route(input("请输入路线 > "))
    if route:
        break
    print("路线无效，请重试。")
points = score_round(route, guess)
```

`for` 适合逐条检查已有的测试数据。玩家可能输错多少次没法提前知道，所以这里用 `while True` 反复询问，直到输入有效路线。

假设乌鸦选了 `M`，玩家连续输入三次。

| 第几次循环 | 玩家输入  | `normalize_route` 返回 | `if route` 的判断 | 接下来做什么             |
| ---------- | --------- | ------------------------ | ------------------- | ------------------------ |
| 1          | `"X"`   | `""`                   | 假                  | 打印提示，重新输入       |
| 2          | `"LM"`  | `""`                   | 假                  | 打印提示，重新输入       |
| 3          | `" l "` | `"L"`                  | 真                  | 执行 `break`，跳出循环 |

`if route` 判断的是**处理后的字符串**。空字符串在这里视为假，非空字符串视为真。`break` 只退出当前循环，后面的计分代码仍会执行。

这封信投递时，**乌鸦选路 1 次，玩家输入 3 次，错误提示出现 2 次，最后计分 1 次**。`random.choice` 写在循环外，所以乌鸦一直守在 `M`。如果把它移进循环，每次重输都会重新抽一次路线。

## 7. `print` 和 `return` 的区别

沿用上面这局，玩家走 `L`，乌鸦守在 `M`。

```python
points = score_round("L", "M")
print(points)
```

`score_round` 用 `return` 把整数 `1` 交给调用它的代码，`points` 接住了这个值。`print(points)` 再把它显示到屏幕上。

如果这样调用第一天的游戏，会看到什么？

```python
result = play_once()
print(result)
```

`play_once()` 会显示本轮得分和下一关提示。它自己执行到末尾时没有写 `return`，所以 `result` 得到的是 `None`，最后一行打印的也是 `None`。

**看见分数和拿到分数是两件事。** 想知道屏幕上会出现什么，就找 `print`。想知道调用函数后变量里存了什么，就看这个函数执行到了哪条 `return` 语句。
