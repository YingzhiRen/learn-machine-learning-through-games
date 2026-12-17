# Day 3 · 乌鸦邮局 · 投递记录

[游戏说明](README.md) · [原始练习](starter/delivery_log.py) · [我的代码](solution/delivery_log.py)

前一天的程序能算出一共送达了几封信。今天我把每一轮的路线、乌鸦的猜测和得分都记下来，这样就能回看哪封信被截走了。

## 1. 用字典保存一条记录

字典（dictionary，`dict`）用花括号 `{}` 表示。每个**键**（key）对应一个**值**（value）。冒号 `:` 连接键和值，逗号 `,` 分隔不同的键值对。

假设我走左路 `L`，乌鸦守在中路 `M`，这一轮得 1 分。

```python
route = "L"
guess = "M"
points = 1

record = {
    "route": route,
    "guess": guess,
    "points": points
}

print(record["points"])  # 1
```

在 `"points": points` 里，左边的 `"points"` 是键，右边的 `points` 是变量。下一轮得分变了，仍然可以用同一个键读取新记录里的分数。

### 函数和变量的命名

| 名称 | 含义 | 命名思路 |
| --- | --- | --- |
| `make_record()` | 创建一条投递记录 | 用动词短语说明函数做什么 |
| `record` | 一封信的记录 | 用单数名词表示一个字典 |
| `records` | 整袋信的记录 | 用复数名词表示由多条记录组成的列表 |

## 2. 用列表依次添加元素

列表（list）可以按顺序保存多个元素。`[]` 表示空列表，就像一个空篮子。每调用一次 `append()`，就往列表末尾添加一个元素。

```python
fruits = []
fruits.append("苹果")
fruits.append("香蕉")
fruits.append("西瓜")

print(fruits)
```

```text
['苹果', '香蕉', '西瓜']
```

`append()` 会直接修改原列表，方法本身返回 `None`。游戏中写 `records.append(record)` 就能保存这一轮的记录，不需要再把返回值赋给 `records`。

## 3. 遍历由字典组成的列表

上面的列表只保存了水果名称。现在要同时记录名称和价格，可以把每种水果的信息放进一个字典，再把两个字典放进同一个列表。

```python
fruits = [
    {"name": "苹果", "price": 5},
    {"name": "香蕉", "price": 8}
]

print(fruits)
```

直接打印列表，会看到完整的结构。

```text
[{'name': '苹果', 'price': 5}, {'name': '香蕉', 'price': 8}]
```

要让每种水果单独占一行，可以用 `for` 循环依次取出字典，再按键读取名称和价格。

```python
for fruit in fruits:
    print(fruit["name"], fruit["price"])
```

```text
苹果 5
香蕉 8
```

### 从投递记录中累计得分

同样的写法也能用在游戏里。每次循环取出一条 `record`，读取其中的 `"points"`，再把分数加到 `total` 上。

```python
def total_score(records: list) -> int:
    total = 0
    for record in records:
        total += record["points"]
    return total
```

如果三封信依次得了 `1`、`0`、`1` 分，`len(records)` 是 `3`，`total_score(records)` 是 `2`。前者统计投了几封信，后者统计送达了几封。

## 4. 从投递顺序中观察规律

游戏测试中，玩家的十次选择按顺序排成了这样一串路线。

```text
L → M → R → L → M → R → L → M → R → L
```

### 条件概率（Conditional Probability）

条件概率描述在给定条件下，某件事发生的可能性。这里的条件是「这一轮走了 `L`」，关心的事件是「下一轮走 `M`」。

| 观察方式 | 这组记录中的结果 |
| --- | --- |
| 看全部十轮，统计 `M` 出现的比例 | 10 轮中有 3 轮走 `M`，占 `3/10` |
| 只看走了 `L` 且已有下一轮记录的情况 | 3 次都是 `L → M`，占 `3/3` |

`L` 出现了 4 次，但最后一次在第 10 轮，还不知道下一轮会走哪条路，所以只能统计前 3 次。**`3/3` 是这组记录里的观察结果，不能保证第 11 轮一定走 `M`。**

### 一阶马尔可夫链（Markov Chain）

可以把玩家当前走的路线当作一个状态。使用一阶马尔可夫链时，我们假设，一旦知道当前路线，再看更早的路线也不会改变下一步选择各条路线的概率。

按这个思路，乌鸦可以先看玩家刚走了哪条路，再查过去走完这条路后通常会选哪条路。第 10 轮走的是 `L`，根据前面的三次记录，我会猜第 11 轮走 `M`。只看当前路线是否足够，还需要更多对局来检验。
