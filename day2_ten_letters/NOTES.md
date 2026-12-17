# Day 2 · 乌鸦邮局 · 十封信

[游戏说明](README.md) · [原始练习](starter/ten_letters.py) · [我的代码](solution/ten_letters.py)

## 1. 用 `range()` 控制循环次数

`range()` 默认每次加 1，取值时**包含起点，不包含终点**。

- `range(x)` 从 `0` 开始，在 `x` 之前停止。
- `range(x, y)` 从 `x` 开始，在 `y` 之前停止。

| 写法 | 依次取出的数 | 循环次数 |
| --- | --- | ---: |
| `range(5)` | `0, 1, 2, 3, 4` | 5 次 |
| `range(1, 5)` | `1, 2, 3, 4` | 4 次 |
| `range(1)` | `0` | 1 次 |
| `range(0)` | 没有可取的数 | 0 次 |

最容易混淆的是最后两行。`range(1)` 能取到一个数 `0`，所以循环体会执行一次。`range(0)` 取不到任何数，循环体就一次也不执行。

### 用列表和 `range()` 打印相同的数字

可以把要遍历的数字逐个写进列表。

```python
for number in [0, 1, 2, 3, 4]:
    print(number)
```

也可以用 `range(5)`。两段代码都会依次打印 `0` 到 `4`，每个数字占一行。

```python
for number in range(5):
    print(number)
```

## 2. `break` 和 `return` 的区别

| 关键字 | 作用 | 在乌鸦邮局里的例子 |
| --- | --- | --- |
| `break` | 跳出当前循环，继续执行循环后面的代码 | 输入有效路线后，`play_once()` 结束重试，接着计算这一轮的得分。 |
| `return` | 结束当前函数，把结果交给调用它的代码 | `return points` 交回一封信的得分，`return total_score` 交回整袋信的总分。 |

### `return` 的缩进位置

在 `play_mailbag(count)` 里，我把每封信的得分加到 `total_score` 上。

```python
def play_mailbag(count: int) -> int:
    total_score = 0
    for i in range(count):
        total_score += play_once()
    return total_score
```

假设邮袋里有 3 封信，每次调用 `play_once()` 得到的分数依次是 `1`、`0`、`1`。`total_score` 从 `0` 开始，三次累加后依次变成 `1`、`1`、`2`。

`return total_score` 和 `for` 对齐，等三封信都投完，函数才返回 `2`。如果把它缩进到循环里，函数投完第一封信就会返回 `1`，剩下两封信还在邮袋里。

### 空邮袋与 `range(0)`

调用 `play_mailbag(0)` 时，`total_score` 已经初始化为 `0`。`range(0)` 让程序跳过循环体，`play_once()` 一次也不会被调用。循环外的 `return total_score` 仍会执行，所以最后得到的是整数 `0`。
