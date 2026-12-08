# 第 3 课：Python 十天

目标：能读懂 `basics/` 里的代码，能自己写一百行以内的脚本处理数据和画图。
用时：十天，每天 2 到 3 小时。
前提：做完了第 1、2 课；学过 C 语言。

怎么学：

- 每天的例子都自己敲一遍并运行，不要复制粘贴。
- 运行之前先猜会输出什么，再看结果。猜错的地方就是要学的地方。
- 每天的练习先自己做，做完再展开答案对照。
- 每天做完，把当天的代码提交到仓库的 `notes/python/day01/` 这样的文件夹里。

## 开始之前

```
$ python3 --version
Python 3.10.12
$ sudo apt install python3-pip
$ mkdir -p ~/campus-patrol-robots/notes/python
$ cd ~/campus-patrol-robots/notes/python
$ code .
```

在 VS Code 里装一个叫 `Python` 的扩展（微软出的）。

运行 Python 有两种方式：

1. 交互式：终端里敲 `python3`，出现 `>>>`，敲一行执行一行。适合试东西。敲 `exit()` 退出。
2. 写成文件再运行：把代码存成 `hello.py`，终端里敲 `python3 hello.py`。平时都用这种。

## C 和 Python 的主要区别

| C | Python |
|---|---|
| `int a = 3;` | `a = 3`（不写类型，不写分号） |
| 用 `{ }` 分块 | 用冒号加缩进分块，缩进统一用 4 个空格 |
| `printf("%d\n", a);` | `print(a)` |
| `// 注释` | `# 注释` |
| 先 `gcc` 编译再运行 | 直接 `python3 文件.py` |
| `&&` `\|\|` `!` | `and` `or` `not` |
| 数组长度固定 | 列表长度可变 |
| 必须有 `main` 函数 | 从文件第一行开始往下执行 |

最容易出错的是缩进。C 里缩进只是为了好看，Python 里缩进就是语法，缩进不对程序就是错的。

---

## 第 1 天：变量、数字、字符串、输入输出

```python
# day01/basic.py
name = "小车一号"
speed = 0.5          # 米每秒
seconds = 10
distance = speed * seconds

print(name)
print("走了", distance, "米")
print(f"{name} 以 {speed} 米每秒走了 {seconds} 秒，共 {distance} 米")
```

- 变量直接赋值就能用，类型由值决定。`0.5` 是小数（`float`），`10` 是整数（`int`），带引号的是字符串（`str`）。
- `f"..."` 叫格式化字符串，花括号里可以直接写变量或算式，以后最常用。
- 控制小数位数：`f"{distance:.2f}"` 表示保留两位小数。

数字运算：

```python
print(7 / 2)     # 3.5   除法总是得到小数
print(7 // 2)    # 3     整除
print(7 % 2)     # 1     取余
print(2 ** 10)   # 1024  乘方
```

注意：C 里 `7 / 2` 是 3，Python 里是 3.5。

类型转换和输入：

```python
text = input("请输入速度：")    # input 得到的永远是字符串
speed = float(text)             # 转成小数
print(type(text), type(speed))
print(int("42") + 1)            # 43
print(str(42) + "号")           # 42号
```

字符串的常用操作：

```python
s = "hello robot"
print(len(s))            # 11
print(s.upper())         # HELLO ROBOT
print(s[0], s[-1])       # h t     下标从 0 开始，-1 是最后一个
print(s[0:5])            # hello   切片：从 0 到 5，不含 5
print(s.split(" "))      # ['hello', 'robot']
print("robot" in s)      # True
```

### 练习

1. 写一个程序：输入摄氏度，输出华氏度（华氏度 = 摄氏度 × 1.8 + 32），保留一位小数。
2. 写一个程序：输入机器人的速度（米每秒）和要走的距离（米），输出需要多少秒，以及是几分几秒。

<details>
<summary>答案</summary>

```python
# 练习 1
c = float(input("摄氏度："))
f = c * 1.8 + 32
print(f"{c} 摄氏度是 {f:.1f} 华氏度")

# 练习 2
speed = float(input("速度（米每秒）："))
dist = float(input("距离（米）："))
t = dist / speed
minutes = int(t // 60)
secs = t % 60
print(f"需要 {t:.1f} 秒，也就是 {minutes} 分 {secs:.1f} 秒")
```

</details>

---

## 第 2 天：判断和循环

```python
# day02/control.py
distance = 0.4

if distance < 0.3:
    print("太近了，停车")
elif distance < 1.0:
    print("有点近，减速")
else:
    print("安全，正常走")
```

- 条件后面有冒号，下面的代码缩进 4 个空格。
- `elif` 相当于 C 的 `else if`。
- 比较用 `==` `!=` `<` `>` `<=` `>=`，组合用 `and` `or` `not`。

`for` 循环：

```python
for i in range(5):          # 0 1 2 3 4
    print(i)

for i in range(2, 10, 3):   # 从 2 开始，到 10 之前，每次加 3：2 5 8
    print(i)
```

`range(5)` 相当于 C 的 `for (i = 0; i < 5; i++)`。

`while` 循环：

```python
battery = 100
minutes = 0
while battery > 20:
    battery = battery - 7
    minutes = minutes + 1
print(f"{minutes} 分钟后电量降到 {battery}")
```

`break` 跳出循环，`continue` 跳过这一轮，和 C 一样。

### 练习

1. 打印九九乘法表。提示：`print(..., end=" ")` 可以不换行。
2. 求 1 到 100 里所有 3 的倍数的和。
3. 机器人从 0 米出发，每秒走 0.5 米，目标在 7.3 米处。用循环模拟，打印每一秒的位置，到达或超过目标时停下，输出用了几秒。

<details>
<summary>答案</summary>

```python
# 练习 1
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}x{i}={i*j}", end=" ")
    print()

# 练习 2
total = 0
for i in range(1, 101):
    if i % 3 == 0:
        total += i
print(total)      # 1683

# 练习 3
pos = 0.0
t = 0
while pos < 7.3:
    pos += 0.5
    t += 1
    print(f"第 {t} 秒：{pos} 米")
print(f"用了 {t} 秒")
```

</details>

---

## 第 3 天：列表

列表是 Python 里最常用的容器，相当于长度可以变的数组。

```python
# day03/lists.py
scores = [85, 92, 78]
print(scores[0])        # 85
print(scores[-1])       # 78
print(len(scores))      # 3

scores.append(88)       # 末尾加一个
scores.insert(0, 60)    # 在下标 0 处插入
scores.remove(78)       # 删掉值为 78 的那个
last = scores.pop()     # 弹出最后一个并返回
print(scores, last)     # [60, 85, 92] 88
```

切片：

```python
a = [10, 20, 30, 40, 50]
print(a[1:3])     # [20, 30]      从下标 1 到 3，不含 3
print(a[:2])      # [10, 20]      从头到 2
print(a[2:])      # [30, 40, 50]  从 2 到尾
print(a[::2])     # [10, 30, 50]  每隔一个取一个
```

遍历：

```python
points = ["大门", "实验楼", "操场"]

for p in points:                  # 直接拿每个元素
    print(p)

for i, p in enumerate(points):    # 同时拿下标和元素
    print(i, p)
```

常用函数：

```python
a = [3, 1, 4, 1, 5]
print(sum(a), max(a), min(a))    # 14 5 1
print(sorted(a))                 # [1, 1, 3, 4, 5]  返回新列表，a 不变
a.sort()                         # 直接把 a 排好
print(4 in a)                    # True
```

列表推导式，一行生成一个新列表：

```python
squares = [x * x for x in range(5)]            # [0, 1, 4, 9, 16]
big = [x for x in a if x > 2]                  # 只留大于 2 的
```

列表里可以放列表，表示一组坐标点：

```python
waypoints = [[0.0, 0.0], [2.0, 0.0], [2.0, 3.0]]
print(waypoints[1])       # [2.0, 0.0]
print(waypoints[1][0])    # 2.0
```

### 练习

1. 给定一串成绩 `[72, 85, 90, 66, 95, 58]`，输出最高分、最低分、平均分（保留一位小数），以及及格（60 分以上）的人数。
2. 给定巡检点 `[[0, 0], [3, 0], [3, 4], [0, 4]]`，计算按顺序走完的总路程。两点距离是 `((x2-x1)**2 + (y2-y1)**2) ** 0.5`。

<details>
<summary>答案</summary>

```python
# 练习 1
scores = [72, 85, 90, 66, 95, 58]
print(max(scores), min(scores))
print(f"{sum(scores) / len(scores):.1f}")
print(len([s for s in scores if s >= 60]))

# 练习 2
pts = [[0, 0], [3, 0], [3, 4], [0, 4]]
total = 0.0
for i in range(len(pts) - 1):
    x1, y1 = pts[i]
    x2, y2 = pts[i + 1]
    total += ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(total)     # 10.0
```

注意 `x1, y1 = pts[i]` 这种写法：一次把列表里的两个值分别赋给两个变量，叫"解包"，后面会经常见到。

</details>

---

## 第 4 天：字典和元组

字典是"带名字的数据"，用名字（键）来取值，类似 C 的结构体，但可以随时加减成员。

```python
# day04/dicts.py
robot = {"name": "履带车", "speed": 0.3, "can_climb": True}

print(robot["name"])          # 履带车
robot["speed"] = 0.4          # 改
robot["battery"] = 87         # 加一个新的键
print(robot.get("color"))     # None  键不存在时不报错
print("speed" in robot)       # True

for key, value in robot.items():
    print(key, value)
```

用 `robot["color"]` 取一个不存在的键会报 `KeyError`，用 `.get()` 则返回 `None`。

列表套字典，是表示"一批记录"最常见的方式：

```python
points = [
    {"name": "大门", "x": 0.0, "y": 0.0, "rough": False},
    {"name": "后山", "x": 8.0, "y": 5.0, "rough": True},
]
for p in points:
    if p["rough"]:
        print(p["name"], "只能派履带车去")
```

元组和列表类似，但创建后不能改，用圆括号：

```python
pos = (1.5, 2.0)
x, y = pos
```

函数想返回多个值时，返回的就是元组。

### 练习

1. 统计字符串 `"the robot moves and the robot stops"` 里每个单词出现了几次，结果存在字典里并打印。
2. 有两台机器人：四轮车速度 1.0，不能走难走的路；履带车速度 0.3，哪都能走。用字典表示它们。再给三个巡检点（含是否难走），打印每个点可以派哪些机器人去。

<details>
<summary>答案</summary>

```python
# 练习 1
text = "the robot moves and the robot stops"
count = {}
for w in text.split(" "):
    count[w] = count.get(w, 0) + 1
print(count)

# 练习 2
robots = [
    {"name": "四轮车", "speed": 1.0, "can_rough": False},
    {"name": "履带车", "speed": 0.3, "can_rough": True},
]
points = [
    {"name": "大门", "rough": False},
    {"name": "后山", "rough": True},
    {"name": "操场", "rough": False},
]
for p in points:
    ok = [r["name"] for r in robots if r["can_rough"] or not p["rough"]]
    print(p["name"], ok)
```

</details>

---

## 第 5 天：函数

```python
# day05/funcs.py
def distance(x1, y1, x2, y2):
    """算两点之间的距离。"""
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

print(distance(0, 0, 3, 4))    # 5.0
```

- `def` 定义函数，不用写参数类型和返回类型。
- 三引号里的文字是函数说明，养成写的习惯。

默认参数和按名字传参：

```python
def travel_time(dist, speed=0.5):
    return dist / speed

print(travel_time(10))             # 20.0  speed 用默认值
print(travel_time(10, 1.0))        # 10.0
print(travel_time(dist=10, speed=2.0))
```

返回多个值：

```python
def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, avg = stats([3, 7, 5])
```

变量的作用范围：函数里面定义的变量，外面看不到。

可以给参数和返回值标上类型，Python 不强制检查，但别人更容易读懂。`basics/` 里的代码都是这样写的：

```python
def travel_time(dist: float, speed: float = 0.5) -> float:
    return dist / speed
```

### 练习

1. 写函数 `path_length(points)`：输入一串坐标点，返回按顺序走完的总路程。用上面的 `distance` 函数。
2. 写函数 `nearest(robot_xy, points)`：输入机器人位置和一串巡检点，返回离机器人最近的那个点的下标和距离。

<details>
<summary>答案</summary>

```python
def distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def path_length(points):
    total = 0.0
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        total += distance(x1, y1, x2, y2)
    return total

def nearest(robot_xy, points):
    best_i = -1
    best_d = float("inf")        # 无穷大
    for i, (x, y) in enumerate(points):
        d = distance(robot_xy[0], robot_xy[1], x, y)
        if d < best_d:
            best_d = d
            best_i = i
    return best_i, best_d

print(path_length([[0, 0], [3, 0], [3, 4]]))      # 7.0
print(nearest([0, 0], [[5, 5], [1, 1], [3, 0]]))  # (1, 1.414...)
```

`nearest` 就是后面"就近分配巡检点"的核心。

</details>

---

## 第 6 天：类

类是把"数据"和"操作这些数据的函数"放在一起。相当于 C 的结构体加上一组专门处理它的函数。

```python
# day06/robot.py
class Robot:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
        self.x = 0.0
        self.y = 0.0

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def report(self):
        print(f"{self.name} 在 ({self.x:.1f}, {self.y:.1f})")


car = Robot("四轮车", 1.0)
tank = Robot("履带车", 0.3)
car.move(2.0, 0.0)
car.report()       # 四轮车 在 (2.0, 0.0)
tank.report()      # 履带车 在 (0.0, 0.0)
```

- `__init__` 是创建对象时自动调用的函数，用来设初始值。前后各两个下划线。
- `self` 代表"这个对象自己"。类里每个函数的第一个参数都是 `self`，调用时不用传。
- `self.x` 是这个对象自己的数据。`car` 和 `tank` 各有各的 `x`。

为什么要学这个：ROS 2 里每个节点都是一个类；`basics/` 里的卡尔曼滤波、跟踪器也都是类。

继承：在已有的类上加东西。

```python
class TrackedRobot(Robot):
    def climb(self):
        print(f"{self.name} 正在爬坡")

t = TrackedRobot("履带车", 0.3)
t.move(1, 1)       # 从 Robot 继承来的
t.climb()          # 自己新加的
```

ROS 2 里写节点就是 `class MyNode(Node):`，从 `Node` 继承。

### 练习

写一个 `Robot` 类：

- 属性：名字、速度、当前位置、已经走的总路程。
- 方法 `go_to(x, y)`：走到指定点，更新位置和总路程，返回这一段用了多少秒。
- 方法 `patrol(points)`：依次走完一串点，返回总用时。

然后让一台速度 0.5 的机器人巡检 `[[2, 0], [2, 3], [0, 3], [0, 0]]`，打印总用时和总路程。

<details>
<summary>答案</summary>

```python
class Robot:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
        self.x = 0.0
        self.y = 0.0
        self.total = 0.0

    def go_to(self, x, y):
        d = ((x - self.x) ** 2 + (y - self.y) ** 2) ** 0.5
        self.x, self.y = x, y
        self.total += d
        return d / self.speed

    def patrol(self, points):
        t = 0.0
        for x, y in points:
            t += self.go_to(x, y)
        return t


r = Robot("四轮车", 0.5)
t = r.patrol([[2, 0], [2, 3], [0, 3], [0, 0]])
print(f"用时 {t:.1f} 秒，路程 {r.total:.1f} 米")    # 用时 20.0 秒，路程 10.0 米
```

</details>

---

## 第 7 天：文件、模块、报错

### 读写文件

```python
# 写
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

# 读
with open("log.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())      # strip 去掉行尾的换行
```

`with` 的好处是用完自动关文件。`"w"` 是写（覆盖），`"a"` 是追加，`"r"` 是读。

读 CSV 表格（逗号分隔的文本）：

```python
import csv

with open("points.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], float(row["x"]), float(row["y"]))
```

### 模块

别人写好的功能用 `import` 拿来用：

```python
import math
print(math.sqrt(16), math.pi)
print(math.hypot(3, 4))              # 5.0   直接算斜边
print(math.degrees(math.pi))         # 180.0 弧度转角度
print(math.atan2(1, 1))              # 0.785... 算方向角

import random
print(random.random())               # 0 到 1 之间的随机数
print(random.choice(["A", "B"]))

import time
start = time.time()
time.sleep(0.5)
print(f"过了 {time.time() - start:.2f} 秒")
```

自己写的文件也是模块。同一个文件夹里有 `geometry.py`，里面定义了 `distance`，另一个文件里就可以 `from geometry import distance`。

文件里常见的这一段：

```python
if __name__ == "__main__":
    main()
```

意思是：这个文件被直接运行时才执行 `main()`，被别人 `import` 时不执行。

### 装第三方库

```
$ pip3 install numpy matplotlib pytest
```

### 看懂报错

```
Traceback (most recent call last):
  File "test.py", line 5, in <module>
    print(a[10])
IndexError: list index out of range
```

**从最后一行读起。** 最后一行是错误类型和原因，往上一行是出错的那行代码，再往上是文件名和行号。

| 错误类型 | 通常的原因 |
|---|---|
| `SyntaxError` | 语法错：少了冒号、括号没配对 |
| `IndentationError` | 缩进不对 |
| `NameError` | 用了没定义的名字，多半是拼错了 |
| `TypeError` | 类型不对，比如字符串加数字 |
| `IndexError` | 列表下标越界 |
| `KeyError` | 字典里没有这个键 |
| `ModuleNotFoundError` | 库没装，或者文件名写错了 |
| `FileNotFoundError` | 文件路径不对 |

处理可能出错的地方：

```python
try:
    speed = float(input("速度："))
except ValueError:
    print("输入的不是数字")
```

### 练习

1. 新建 `points.csv`，内容如下。写程序读它，算出总路程，并打印所有难走的点的名字。

   ```
   name,x,y,rough
   大门,0,0,0
   实验楼,5,0,0
   后山,5,6,1
   操场,0,6,0
   ```

2. 故意制造上面表格里的五种报错各一次，把报错信息和你的理解记到笔记里。

<details>
<summary>答案</summary>

```python
import csv
import math

points = []
with open("points.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        points.append({
            "name": row["name"],
            "x": float(row["x"]),
            "y": float(row["y"]),
            "rough": row["rough"] == "1",
        })

total = 0.0
for i in range(len(points) - 1):
    a, b = points[i], points[i + 1]
    total += math.hypot(b["x"] - a["x"], b["y"] - a["y"])

print(f"总路程 {total:.1f} 米")                          # 16.0
print([p["name"] for p in points if p["rough"]])         # ['后山']
```

</details>

---

## 第 8 天：NumPy

NumPy 是处理一大堆数字的库。激光雷达一帧有几万个点，用列表一个一个算太慢，用 NumPy 可以整批算。

```python
# day08/np_basic.py
import numpy as np

a = np.array([1.0, 2.0, 3.0])
print(a * 2)          # [2. 4. 6.]    每个元素都乘 2
print(a + a)          # [2. 4. 6.]    对应元素相加
print(a.sum(), a.mean(), a.max())
```

注意和列表的区别：列表 `[1, 2] * 2` 得到 `[1, 2, 1, 2]`，NumPy 数组乘 2 是每个数乘 2。

### 二维数组和形状

```python
pts = np.array([
    [1.0, 2.0, 0.1],
    [3.0, 1.0, -1.7],
    [0.5, 4.0, 0.3],
    [2.0, 2.0, -1.8],
])
print(pts.shape)      # (4, 3)   4 行 3 列
```

**这是整个项目里最重要的一种数据：点云。** 每一行是一个点，三列分别是 x、y、z。"形状是 (N, 3)" 的意思就是 N 个三维点。

### 取行、取列

```python
print(pts[0])         # 第 0 行：[1.  2.  0.1]        一个点
print(pts[0, 2])      # 第 0 行第 2 列：0.1           这个点的 z
print(pts[:, 0])      # 所有行的第 0 列：[1.  3.  0.5 2.]   所有点的 x
print(pts[:, 2])      # 所有点的 z
print(pts[:, :2])     # 所有点的前两列（x 和 y），形状 (4, 2)
print(pts[1:3])       # 第 1、2 行
```

逗号前面管行，后面管列。单独一个冒号表示"全部"。

### 按条件筛选

```python
z = pts[:, 2]
keep = z > -1.5           # [ True False  True False]   每个点是否满足
print(keep)
high = pts[keep]          # 只留下 True 对应的行
print(high.shape)         # (2, 3)
print(keep.sum())         # 2   True 的个数
```

这三行就是"去地面"的全部思路：取出所有点的高度，比门槛高的留下。

### 常用操作

```python
np.zeros((3, 2))                    # 3 行 2 列的全 0
np.arange(0, 1, 0.25)               # [0.   0.25 0.5  0.75]
np.linspace(0, 1, 5)                # 0 到 1 均匀取 5 个
np.random.uniform(-1, 1, (5, 3))    # 5 行 3 列的随机数，范围 -1 到 1
np.hypot(3, 4)                      # 5.0，也可以对整个数组算
pts.mean(axis=0)                    # 每一列的平均：这堆点的中心
pts.min(axis=0), pts.max(axis=0)    # 每一列的最小、最大：包住这堆点的框
```

`axis=0` 是沿着行的方向压扁，得到每一列的结果。

### 练习

1. 生成 100 个随机的二维点（100 行 2 列），x 和 y 都在 -5 到 5 之间。算出每个点到原点的距离，打印最近和最远的距离。
2. 从这 100 个点里筛出 x 大于 0 而且 y 大于 0 的点，打印个数。提示：两个条件用 `&` 连接，每个条件加括号。
3. 算出筛出来的这些点的中心（x 的平均和 y 的平均）。

<details>
<summary>答案</summary>

```python
import numpy as np

pts = np.random.uniform(-5, 5, (100, 2))

# 1
d = np.hypot(pts[:, 0], pts[:, 1])
print(d.min(), d.max())

# 2
keep = (pts[:, 0] > 0) & (pts[:, 1] > 0)
sel = pts[keep]
print(len(sel))

# 3
print(sel.mean(axis=0))
```

</details>

---

## 第 9 天：Matplotlib 画图

```python
# day09/plot_basic.py
import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 10, 0.1)
v = 0.5 + 0.1 * np.sin(t)

plt.figure(figsize=(6, 4))
plt.plot(t, v, label="speed")
plt.xlabel("time (s)")
plt.ylabel("speed (m/s)")
plt.title("Robot speed")
plt.legend()
plt.grid(True)
plt.savefig("speed.png", dpi=150)
print("已保存 speed.png")
```

在 WSL 里一般用 `plt.savefig` 存成图片，然后在 VS Code 左边的文件列表里点开看。

图里的文字先用英文。用中文会显示成方块，需要另外配字体，现在不用管。

散点图，画点云的俯视图就用它：

```python
pts = np.random.uniform(-5, 5, (200, 2))
keep = pts[:, 0] > 0

plt.figure(figsize=(5, 5))
plt.scatter(pts[~keep, 0], pts[~keep, 1], s=5, c="gray", label="x <= 0")
plt.scatter(pts[keep, 0], pts[keep, 1], s=5, c="red", label="x > 0")
plt.axis("equal")          # 两个轴比例一致，不然形状会变形
plt.legend()
plt.savefig("scatter.png", dpi=150)
```

`~keep` 是把 True 和 False 反过来。`s` 是点的大小，`c` 是颜色。

一张图里画几个小图：

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(t, v)
axes[0].set_title("speed")
axes[1].hist(v, bins=20)
axes[1].set_title("histogram")
fig.savefig("two.png", dpi=150)
```

柱状图，对比实验结果时用：

```python
names = ["single", "random", "terrain"]
times = [212.0, 151.0, 118.0]
plt.figure()
plt.bar(names, times)
plt.ylabel("total time (s)")
plt.savefig("compare.png", dpi=150)
```

### 练习

1. 画出第 6 天练习里机器人巡检的路线：把巡检点按顺序连成折线，起点用绿色大点、终点用红色大点标出来。
2. 把第 8 天练习里的 100 个点画成散点图，筛出来的点用另一种颜色，并把它们的中心用一个大号的叉标出来（`marker="x"`）。

<details>
<summary>答案</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

# 练习 1
route = np.array([[0, 0], [2, 0], [2, 3], [0, 3], [0, 0]])
plt.figure(figsize=(5, 5))
plt.plot(route[:, 0], route[:, 1], "-o")
plt.scatter(route[0, 0], route[0, 1], s=200, c="green", zorder=3)
plt.scatter(route[-2, 0], route[-2, 1], s=200, c="red", zorder=3)
plt.axis("equal")
plt.savefig("route.png", dpi=150)

# 练习 2
pts = np.random.uniform(-5, 5, (100, 2))
keep = (pts[:, 0] > 0) & (pts[:, 1] > 0)
center = pts[keep].mean(axis=0)
plt.figure(figsize=(5, 5))
plt.scatter(pts[~keep, 0], pts[~keep, 1], s=8, c="gray")
plt.scatter(pts[keep, 0], pts[keep, 1], s=8, c="red")
plt.scatter(center[0], center[1], s=200, c="blue", marker="x")
plt.axis("equal")
plt.savefig("select.png", dpi=150)
```

</details>

---

## 第 10 天：读别人的代码，跑测试

前九天是自己写，今天练读。以后大部分时间是在读别人的代码和改别人的代码。

### 跑测试

测试是"检查代码对不对的代码"。`basics/` 里每个算法都配了测试。

```
$ cd ~/campus-patrol-robots/basics
$ python3 -m pytest -q
```

你会看到一串点和最后一行 `XX passed`。每个点是一个通过的测试。出现 `F` 就是有测试没过，下面会写是哪一个、期望什么、实际得到什么。

自己写一个测试试试。新建 `test_my.py`：

```python
def path_length(points):
    total = 0.0
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        total += ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return total


def test_two_points():
    assert path_length([[0, 0], [3, 4]]) == 5.0


def test_single_point_is_zero():
    assert path_length([[1, 1]]) == 0.0
```

运行 `python3 -m pytest -q test_my.py`。`assert` 后面的条件成立就通过，不成立就失败。测试函数的名字要以 `test_` 开头。

### 读代码的顺序

打开 `basics/perception.py`，找到去地面的函数。按这个顺序读：

1. 先看函数名和参数：它叫什么，要什么输入。
2. 再看函数说明（三引号里的字）：它说自己是干什么的。
3. 看 `return`：它返回什么。
4. 最后才看中间的过程。
5. 再去看它的测试：测试里给了什么输入，期望什么输出。测试是最好的使用说明。

### 今天的任务

1. 给去地面函数的每一行写中文注释，说明这一行在干什么。
2. 运行仓库里的假激光雷达，把点云画成俯视图（只画 x 和 y）。
3. 用三个不同的高度门槛各去一次地面，画成一行三个小图，每个图的标题写上门槛值和剩下多少个点。
4. 在笔记里写一句话：门槛太高会怎样，太低会怎样。

---

## 过关自测

限时 40 分钟，可以查语法，不能问人：

写一个脚本：生成 200 个随机的三维点（x、y 在 -10 到 10 之间，z 在 -2 到 1 之间），去掉 z 小于 -1.5 的点，把剩下的点画成俯视图（只画 x 和 y），保存成图片，并打印去掉了多少个点。

<details>
<summary>参考答案（做完再看）</summary>

```python
import numpy as np
import matplotlib.pyplot as plt

n = 200
pts = np.zeros((n, 3))
pts[:, 0] = np.random.uniform(-10, 10, n)
pts[:, 1] = np.random.uniform(-10, 10, n)
pts[:, 2] = np.random.uniform(-2, 1, n)

keep = pts[:, 2] >= -1.5
left = pts[keep]
print(f"去掉了 {n - len(left)} 个点，剩下 {len(left)} 个")

plt.figure(figsize=(5, 5))
plt.scatter(left[:, 0], left[:, 1], s=8)
plt.axis("equal")
plt.title(f"{len(left)} points left")
plt.savefig("result.png", dpi=150)
```

</details>

做得出来，Python 这一项就过了，可以进入 ROS 2。

## 学完之后应该能回答

- 列表和字典有什么区别？各举一个用处。
- "一个形状是 (N, 3) 的数组"是什么意思？怎么取出所有点的 z？
- `pts[keep]` 里的 `keep` 是什么？
- 类里的 `self` 是什么？
- 报错信息应该从哪一行读起？
