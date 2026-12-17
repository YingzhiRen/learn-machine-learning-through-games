# Day 4 · 乌鸦邮局 · 路线日报

[学习目录](../README.md) · [Day 3 的投递记录](../day3_delivery_log/NOTES.md) · [原始练习](starter/route_report.py) · [动手练习](solution/route_report.py) · [我的笔记](NOTES.md)

今天，乌鸦拿到了一份路线日报。它知道每条路走过多少次，却看不到投递顺序。你的挑战是**换一种顺序投十封信，让三条路的次数和占比都保持不变**。

## 第一步 · 先用三封信试算

打开 [solution/route_report.py](solution/route_report.py)，点击 VS Code 右上角的 ▶。第一次会看到 `待完成 · 在 route_report.py 找到 TODO 1`。每次替换一处 `raise NotImplementedError`，保存后重新运行。

| 轮次 | 玩家 `route` | 乌鸦 `guess` | 得分 `points` |
| ---: | :---: | :---: | ---: |
| 1 | L | M | 1 |
| 2 | L | L | 0 |
| 3 | M | R | 1 |

第二封信虽然被截获，玩家也确实走了一次左路。因此这三封信一共走了 **2 次 L、1 次 M、0 次 R**，送达了 2 封。

## TODO 1 · 为三条路分别计数

在 `count_routes` 里，`counts` 是一个字典，三个键各有一个计数。每读一条记录，就给玩家选的那条路线加一次。

| 读到的记录 | `counts["L"]` | `counts["M"]` | `counts["R"]` |
| --- | ---: | ---: | ---: |
| 开始前 | 0 | 0 | 0 |
| 第一封走 L | 1 | 0 | 0 |
| 第二封走 L | 2 | 0 | 0 |
| 第三封走 M | 2 | 1 | 0 |

试着只写一行。检查时，把三个次数加起来，应该等于投递记录的条数。

<details>
<summary>提示 · 用变量指定要更新的键</summary>

```python
stock = {"苹果": 2, "香蕉": 0}
fruit = "香蕉"
stock[fruit] += 1
print(stock)  # {'苹果': 2, '香蕉': 1}
```

`stock[fruit]` 会先取出 `fruit` 中的值，再查找键 `"香蕉"`。回到游戏里，`route = record["route"]` 已经帮你取出了本轮路线。

</details>

## TODO 2 · 计算每条路线的占比

在 `route_share(times, total)` 里，`times` 表示这条路线出现的次数，`total` 表示全部投递次数。十封信中四封走左路，函数应返回 `0.4`，日报会把它显示为 `40.0%`。

<details>
<summary>提示 · 除法和空邮袋</summary>

用 `/` 做除法，例如 `2 / 5` 得到 `0.4`。保留计算结果的完整精度。空邮袋里没有投递，程序已经单独处理这种情况，约定返回 `0.0`。

</details>

## TODO 3 · 保留所有并列第一的路线

在 `busiest_routes` 里，`counts.values()` 取出字典中的次数，`max(...)` 从中找出最大值。循环会按 `L`、`M`、`R` 的顺序逐条检查。用 `if` 做判断，符合条件时再用 `append()` 把路线字母加入列表。

| 玩家路线 | 预期返回 | 理由 |
| --- | --- | --- |
| `RRM` | `["R"]` | 右路出现两次 |
| `LLMM` | `["L", "M"]` | 左路和中路各出现两次 |
| 空邮袋 | `[]` | 还没有人走过任何路线 |

<details>
<summary>提示 · 分清路线和次数</summary>

假设 `route` 是 `"M"`，`counts[route]` 是 `2`。需要和 `highest` 比较的是次数，加入列表的是路线字母。等三条路都检查过再返回，才能保留所有并列结果。

</details>

## 实战 · 相同的次数，不同的顺序

三组自测通过后，程序会先回放 Day 3 的示例。输入 `Y` 开始挑战，按提示每次输入一条路线。输入错误时可以重试。

```text
投递顺序  L → M → R → L → M → R → L → M → R → L
L  ****         4 次   40.0%
M  ***          3 次   30.0%
R  ***          3 次   30.0%
```

试着用另一种顺序得到同样的三行统计。挑战只比较选路次数和顺序，乌鸦猜中几次都可以。

<details>
<summary>完成后再看 · 两局对照</summary>

```text
第一局  L M R L M R L M R L
第二局  L R M L R M L R M L
```

两局中三条路的次数完全相同，最后一轮也都走了 `L`。如果各自的规律继续，第一局的下一步是 `M`，第二局是 `R`。只看次数无法区分这两局，所以分析选路习惯时，保留 Day 3 的投递顺序也很有用。

</details>

## 运行方式

只用 Python 标准库。也可以在学习仓库根目录运行下面的命令。

```sh
py -3.14 day4_route_report/solution/route_report.py
```

想重新练习，可以把整个 `starter/` 复制到仓库外。保留同目录的 `report_checks.py`，只需编辑 `route_report.py`。
