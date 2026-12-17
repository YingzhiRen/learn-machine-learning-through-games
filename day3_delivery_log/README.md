# Day 3 · 乌鸦邮局 · 投递记录

[学习目录](../README.md) · [Day 2 的代码](../day2_ten_letters/solution/ten_letters.py) · [原题](starter/delivery_log.py) · [我的练习](solution/delivery_log.py) · [笔记](NOTES.md)

三封信送到了两封。邮局想知道，被截走的那封信走的是哪条路？

昨天的程序只留下总分 `2`。今天要在游戏结束时打印一张投递表，让每封信都有迹可查。

| 轮次 | 玩家路线 | 乌鸦猜测 | 得分 |
| ---: | :---: | :---: | ---: |
| 1 | L | M | 1 |
| 2 | L | L | 0 |
| 3 | M | R | 1 |

看第二行，乌鸦在左路截走了信。第一封也走左路，却成功送达了。所以两次走同一条路，也要分开记录。

## 开始练习

1. 在 VS Code 打开 [solution/delivery_log.py](solution/delivery_log.py)，点右上角的 ▶。第一次看到 `待完成 · TODO 1` 就可以开始了。
2. 每次只替换一个 `raise NotImplementedError`，保留原来的缩进。保存并运行，自测会提示下一步。
3. 三组自测通过后，自己投递十封信。最后会打印本局的记录和总分。记录只保留到程序结束。

也可以在仓库根目录运行下面的命令。只需要 Python 标准库。

```sh
py -3.14 day3_delivery_log/solution/delivery_log.py
```

想从原题开始练习，可以复制整个 [starter 文件夹](starter/)。保留两个 Python 文件，只改 `delivery_log.py`。旁边的 `log_checks.py` 负责自测。

## 1. 用字典记录一封信

在 `make_record` 里，`points` 已经算好了。把下面三个变量放进同一个字典，作为函数的返回值。

| 键 | 对应的变量 | 第一封信的值 |
| --- | --- | --- |
| `"route"` | `route`，玩家选择的路线 | `"L"` |
| `"guess"` | `guess`，乌鸦猜的路线 | `"M"` |
| `"points"` | `points`，本轮得分 | `1` |

<details>
<summary>提示 · 先用一枚邮票认识字典</summary>

```python
name = "灯塔"
price = 3
stamp = {"name": name, "price": price}
print(stamp["price"])  # 3
```

花括号 `{}` 里，每对键和值用冒号连接。`"price"` 带引号，是查找价格时使用的键。右边的 `price` 是变量，它现在保存整数 `3`。留意 `"points"` 和 `points` 也有同样的区别。

</details>

## 2. 用列表收集整袋信

在 `play_mailbag` 里，`records = []` 创建了一个空列表。每轮的 `record = play_once()` 都会拿到一封信的字典。把它追加到列表末尾，保留之前的记录。

<details>
<summary>提示 · 用 append 往列表末尾添加元素</summary>

```python
stamps = []
stamps.append("灯塔")
stamps.append("松林")
print(stamps)  # ['灯塔', '松林']
```

`append` 会直接修改列表，返回值是 `None`。不用把它的返回值再赋给原列表。

</details>

第一组邮袋测试中，程序依次输入 `" l "`、`"X"`、`"LM"`、`"L"`、`"m"`。中间两次无效输入由 `play_once()` 负责重试，最后只留下开头表格里的三条记录。

## 3. 遍历记录核对总分

在 `total_score` 里，`for record in records` 每次取出一条记录。先找到这一条的得分，再用昨天的 `+=` 把它加到 `total` 上。

<details>
<summary>提示 · 按键读取每一项的值</summary>

```python
stamps = [{"price": 3}, {"price": 2}]
for stamp in stamps:
    print(stamp["price"])
```

这段代码依次打印 `3` 和 `2`。投递已经结束，统计时只需要读取已有数据。再调用一次 `play_once()` 就会多投一封信。

</details>

## 完成标准

- [ ] 一封信能记录玩家路线、乌鸦猜测和整数得分。
- [ ] 输入错误不会多记一封，连续两次相同的投递都能保留。
- [ ] 空邮袋返回空列表，总分为 `0`。开头的三封信共得 `2` 分。
- [ ] 完成一局后表里有十行数据，得分列相加等于送达数。

**下一步观察**　从表中选一行，用手遮住这一行和后面的所有行。如果乌鸦只能看之前的投递记录，你会让它猜哪条路？
