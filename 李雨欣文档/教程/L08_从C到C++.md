# 第 8 课：从 C 到 C++

目标：能读懂项目里的 C++ 跟踪器，能写一个简单的 ROS 2 C++ 节点。
用时：八次，每次 1 小时。从课表第 10 周开始，每周一次，和主线并行。
前提：学过 C；做完第 1 课（会用 `gcc` 编译）。

为什么要学：机器人上对速度要求高的程序（驱动、建图、点云处理）都是 C++ 写的；招聘要求里 C++ 出现的次数比 Python 还多。你有 C 的底子，只要补上 C++ 多出来的那部分。

不用学的：模板的高级用法、多重继承、手动内存管理的各种技巧。用到再说。

## 准备

```
$ sudo apt install build-essential cmake
$ mkdir -p ~/cpp-practice && cd ~/cpp-practice
```

编译运行（和 `gcc` 几乎一样，换成 `g++`）：

```
$ g++ -std=c++17 -Wall hello.cpp -o hello
$ ./hello
```

`-std=c++17` 是用 2017 年版的 C++ 标准，`-Wall` 是打开警告。源文件后缀用 `.cpp`，头文件用 `.hpp`。

---

## 第一次：输入输出、字符串、`vector`

```cpp
// hello.cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::string name = "robot";
    double speed = 0.5;
    std::cout << name << " speed " << speed << std::endl;

    std::vector<double> ranges = {1.2, 0.8, 2.5};
    ranges.push_back(0.3);                 // 末尾加一个
    std::cout << "size " << ranges.size() << std::endl;

    for (size_t i = 0; i < ranges.size(); i++) {
        std::cout << ranges[i] << " ";
    }
    std::cout << std::endl;

    for (double r : ranges) {              // 直接遍历每个元素
        std::cout << r << " ";
    }
    std::cout << std::endl;
    return 0;
}
```

和 C 对照：

| C | C++ |
|---|---|
| `#include <stdio.h>` | `#include <iostream>` |
| `printf("%s %f\n", name, speed);` | `std::cout << name << " " << speed << std::endl;` |
| `char name[20];` | `std::string name;` 长度自动管理，可以用 `+` 拼接，用 `==` 比较 |
| `double a[100];` 长度固定 | `std::vector<double> a;` 长度可变 |
| 数组不知道自己多长 | `a.size()` |

`std::` 是什么：C++ 标准库里的东西都放在一个叫 `std` 的"命名空间"里，用的时候要写全名 `std::cout`。这和 ROS 2 里的命名空间是同一个思路：防止重名。

`std::vector` 就是 Python 的列表。尖括号里写元素的类型。以后你几乎不会再用 C 的原始数组。

`auto`：让编译器自己推断类型。

```cpp
auto n = ranges.size();     // 编译器知道这是 size_t
for (auto r : ranges) { }   // r 是 double
```

### 练习

读入 5 个距离值存进 `vector`，输出最小值、最大值和平均值。输入用 `std::cin >> x;`。

---

## 第二次：引用和 `const`

这是 C++ 和 C 差别最大、也最容易写错的地方。

C 里想让函数修改外面的变量，要传指针：

```c
void add_one(int *x) { *x = *x + 1; }
add_one(&a);
```

C++ 多了一种办法，叫引用：

```cpp
void add_one(int& x) { x = x + 1; }
add_one(a);
```

`int& x` 的意思是：`x` 是外面那个变量的另一个名字。函数里改 `x` 就是改外面的 `a`。用起来和普通变量一样，不用写 `*` 和 `&`。

引用更常见的用处是**避免复制**：

```cpp
double sum_copy(std::vector<double> v) {          // 传进来时把整个 vector 复制一份
    double s = 0;
    for (double x : v) s += x;
    return s;
}

double sum_ref(const std::vector<double>& v) {    // 不复制，直接用外面那个
    double s = 0;
    for (double x : v) s += x;
    return s;
}
```

激光雷达一帧几万个点，每次调用函数都复制一遍会很慢。所以 C++ 代码里到处是 `const 类型& 名字` 这种参数。

`const` 的意思是"我保证不改它"。`const std::vector<double>& v` 读作：`v` 是一个引用，指向一个 `vector`，我只读不改。

| 写法 | 意思 | 什么时候用 |
|---|---|---|
| `void f(int x)` | 复制一份 | 小东西：整数、小数 |
| `void f(const Big& x)` | 不复制，只读 | 大东西，只看不改。最常见 |
| `void f(Big& x)` | 不复制，可以改 | 要把结果写回去 |

一个常见的坑：

```cpp
std::vector<double> v = {1, 2, 3};
for (auto x : v) { x = 0; }       // 没用。x 是复制出来的
for (auto& x : v) { x = 0; }      // 有用。x 是引用
```

### 练习

1. 写函数 `void scale(std::vector<double>& v, double k)`，把每个元素乘以 `k`。
2. 写函数 `double nearest(const std::vector<double>& ranges)`，返回最小值。
3. 把练习 1 里的 `&` 去掉，看看结果有什么不同，说出原因。

---

## 第三次：结构体和类

C++ 的结构体可以带函数：

```cpp
#include <cmath>
#include <iostream>

struct Point {
    double x;
    double y;

    double dist_to(const Point& other) const {
        return std::hypot(x - other.x, y - other.y);
    }
};

int main() {
    Point a{0.0, 0.0};
    Point b{3.0, 4.0};
    std::cout << a.dist_to(b) << std::endl;     // 5
}
```

函数后面那个 `const` 的意思是：这个函数不会修改对象自己的数据。

类和结构体几乎一样，区别是类的成员默认是私有的（外面不能直接访问）：

```cpp
class Robot {
public:                                    // 下面的东西外面可以用
    Robot(const std::string& name, double speed)
        : name_(name), speed_(speed), x_(0.0), y_(0.0) {}

    void move(double dx, double dy) {
        x_ += dx;
        y_ += dy;
    }

    double x() const { return x_; }
    double y() const { return y_; }

private:                                   // 下面的东西只有类自己能用
    std::string name_;
    double speed_;
    double x_;
    double y_;
};
```

和 Python 的类对照：

| Python | C++ |
|---|---|
| `def __init__(self, name, speed):` | `Robot(const std::string& name, double speed)` 叫构造函数，和类同名 |
| `self.name = name` | `: name_(name)` 写在冒号后面，叫初始化列表 |
| `self.x` | `x_`。不用写 `self`。成员变量名字后面加下划线是一种常见习惯 |
| 所有成员都能从外面访问 | 分 `public` 和 `private` |
| `r = Robot("a", 0.5)` | `Robot r("a", 0.5);` |

为什么要分公开和私有：把内部数据藏起来，外面只能通过你提供的函数来操作。这样以后改内部实现，不会影响用它的代码。

### 练习

把 Python 课第 6 天的 `Robot` 类（有 `go_to` 和 `patrol`）用 C++ 重写一遍。巡检点用 `std::vector<Point>` 表示。

---

## 第四次：多个文件和 CMake

实际的项目里，一个类分成两个文件：头文件写"有什么"，源文件写"怎么做"。

`robot.hpp`：

```cpp
#pragma once              // 防止这个文件被重复包含
#include <string>

class Robot {
public:
    Robot(const std::string& name, double speed);
    double go_to(double x, double y);     // 返回用时
    double total() const { return total_; }

private:
    std::string name_;
    double speed_;
    double x_ = 0.0;
    double y_ = 0.0;
    double total_ = 0.0;
};
```

`robot.cpp`：

```cpp
#include "robot.hpp"
#include <cmath>

Robot::Robot(const std::string& name, double speed)
    : name_(name), speed_(speed) {}

double Robot::go_to(double x, double y) {
    double d = std::hypot(x - x_, y - y_);
    x_ = x;
    y_ = y;
    total_ += d;
    return d / speed_;
}
```

`Robot::go_to` 的意思是"`Robot` 类里的 `go_to` 函数"。

`main.cpp`：

```cpp
#include <iostream>
#include "robot.hpp"

int main() {
    Robot r("wheel", 0.5);
    double t = r.go_to(3.0, 4.0);
    std::cout << t << " s, " << r.total() << " m" << std::endl;
}
```

手动编译：

```
$ g++ -std=c++17 main.cpp robot.cpp -o main
```

文件一多，手敲就不行了。CMake 是管理编译的工具。新建 `CMakeLists.txt`：

```cmake
cmake_minimum_required(VERSION 3.16)
project(practice CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(main main.cpp robot.cpp)
```

编译：

```
$ mkdir build && cd build
$ cmake ..
$ make
$ ./main
```

`cmake ..` 生成编译用的文件，`make` 真正编译。以后改了代码只要再 `make` 一次。ROS 2 的 `colcon build` 背后调用的就是 CMake。

### 练习

把第三次练习的代码拆成 `robot.hpp`、`robot.cpp`、`main.cpp` 三个文件，用 CMake 编译通过。

---

## 第五次：读跟踪器（一）卡尔曼部分

打开 `basics/cpp/` 里的卡尔曼滤波代码，先看头文件，再看源文件。

读之前先看 `知识点/K02_感知与跟踪.md` 里卡尔曼那一节，知道它在算什么。

读代码时找这几样东西：

| 找什么 | 对应的含义 |
|---|---|
| 类里存了哪些成员变量 | 滤波器记住的东西：当前估计的位置和速度，以及对这个估计有多大把握 |
| `predict` 函数 | 根据上一刻的位置和速度，猜这一刻在哪 |
| `update` 函数 | 拿到新的测量值后，把猜测和测量按一定比例合起来 |

任务：

1. 给 `predict` 和 `update` 的每一行写中文注释。
2. 对照 Python 版（`basics/tracking.py`），找出两个版本里一一对应的行。
3. 跑一遍 C++ 的测试，看到全部通过。

代码里可能出现的新写法：

| 写法 | 意思 |
|---|---|
| `std::array<double, 2>` | 长度固定为 2 的数组，比原始数组安全 |
| `double P[2][2];` | 2 乘 2 的矩阵，和 C 一样 |
| `namespace xxx { ... }` | 自己定义的命名空间 |
| `explicit` | 加在构造函数前，防止意外的类型转换。读代码时可以忽略 |

---

## 第六次：读跟踪器（二）匹配和编号管理

继续读匹配和多目标跟踪的部分。

要回答的问题：

1. 一条"轨迹"里存了什么？（编号、卡尔曼滤波器、连续几帧没配上）
2. 每来一帧新的检测结果，跟踪器按什么顺序做了哪几件事？
3. 新出现的东西怎么得到编号？
4. 一个东西消失后，过多久会被删掉？这个数字在哪里设？

把答案写进笔记。然后改一个参数（比如"最多允许丢几帧"），重新编译，跑测试，看哪些测试的结果变了，想想为什么。

可能出现的新写法：

| 写法 | 意思 |
|---|---|
| `std::pair<int, int>` | 一对值，用 `.first` 和 `.second` 取 |
| `for (const auto& [i, j] : pairs)` | 遍历一组对，同时把每一对拆成 `i` 和 `j` |
| `tracks_.erase(...)` | 从 `vector` 里删元素 |
| `std::sort`、`std::min_element` | 标准库里的排序和找最小值 |

---

## 第七次：第一个 ROS 2 C++ 节点

把第 4 课的 `front_distance` 用 C++ 重写。

```
$ cd ~/campus-patrol-robots/ros2_ws/src
$ ros2 pkg create --build-type ament_cmake patrol_cpp --dependencies rclcpp sensor_msgs
```

新建 `patrol_cpp/src/front_distance.cpp`：

```cpp
#include <algorithm>
#include <cmath>
#include <limits>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/laser_scan.hpp"

class FrontDistance : public rclcpp::Node {
public:
    FrontDistance() : Node("front_distance_cpp") {
        sub_ = create_subscription<sensor_msgs::msg::LaserScan>(
            "/scan", rclcpp::SensorDataQoS(),
            [this](sensor_msgs::msg::LaserScan::SharedPtr msg) { on_scan(*msg); });
    }

private:
    void on_scan(const sensor_msgs::msg::LaserScan& msg) {
        double nearest = std::numeric_limits<double>::infinity();
        const int n = static_cast<int>(msg.ranges.size());
        for (int i = 0; i < n; i++) {
            if (i >= 15 && i < n - 15) continue;          // 只看正前方左右各 15 度
            const double r = msg.ranges[i];
            if (std::isfinite(r) && r > msg.range_min) {
                nearest = std::min(nearest, r);
            }
        }
        count_++;
        if (count_ % 5 == 0) {
            RCLCPP_INFO(get_logger(), "front nearest: %.2f m", nearest);
        }
    }

    rclcpp::Subscription<sensor_msgs::msg::LaserScan>::SharedPtr sub_;
    int count_ = 0;
};

int main(int argc, char** argv) {
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<FrontDistance>());
    rclcpp::shutdown();
    return 0;
}
```

和 Python 版对照着读：

| Python | C++ |
|---|---|
| `class FrontDistance(Node):` | `class FrontDistance : public rclcpp::Node` |
| `super().__init__('front_distance')` | `: Node("front_distance_cpp")` |
| `self.create_subscription(LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)` | `create_subscription<...>("/scan", rclcpp::SensorDataQoS(), 回调)` |
| `self.get_logger().info(...)` | `RCLCPP_INFO(get_logger(), ...)` |
| `rclpy.spin(node)` | `rclcpp::spin(...)` |

两处新东西：

- `[this](...) { on_scan(*msg); }` 是一个临时的小函数，作用是"收到消息时调用我的 `on_scan`"。先照着写。
- `SharedPtr`、`std::make_shared` 是智能指针：一种会自动释放内存的指针。在 ROS 2 里节点和消息都用它，你只需要知道用 `->` 或 `*` 来访问它指向的东西。

打开 `patrol_cpp/CMakeLists.txt`，在 `find_package` 那几行后面、`ament_package()` 前面加：

```cmake
add_executable(front_distance src/front_distance.cpp)
ament_target_dependencies(front_distance rclcpp sensor_msgs)

install(TARGETS front_distance
  DESTINATION lib/${PROJECT_NAME})
```

编译运行：

```
$ cd ~/campus-patrol-robots/ros2_ws
$ colcon build --packages-select patrol_cpp
$ source install/setup.bash
$ ros2 run patrol_cpp front_distance
```

C++ 的包每次改完代码都要重新 `colcon build`。

---

## 第八次：看懂跟踪器是怎么包成节点的

打开合作者写的 `patrol_tracker` 包。

要看懂的：

1. `package.xml` 和 `CMakeLists.txt` 里依赖了哪些包。
2. 节点订阅了什么话题，发布了什么话题。
3. 回调函数里的流程：收到点云，转换格式，去地面，聚类，交给跟踪器，把结果发出去。
4. 哪些数字做成了参数。

任务：

1. 画一张图：输入话题，节点内部的几步，输出话题。
2. 回放一个录包，运行这个节点，在 RViz2 里看结果。
3. 用 `ros2 param set` 改一个参数（比如聚类半径），观察框的变化，记下来。

到这里，你能读懂项目里所有的 C++ 代码了。

---

## 常见编译报错

C++ 的报错又长又吓人。**只看第一条**，后面的多半是它引起的。

| 报错里的关键词 | 意思 | 常见原因 |
|---|---|---|
| `was not declared in this scope` | 不认识这个名字 | 拼错了；忘了 `#include`；忘了写 `std::` |
| `expected ';'` | 少了分号 | 上一行末尾，或者类定义的 `}` 后面（类定义最后要有分号） |
| `no matching function for call to` | 找不到参数对得上的函数 | 参数个数或类型不对 |
| `undefined reference to` | 声明了但找不到实现 | 忘了把某个 `.cpp` 加进编译；ROS 2 里忘了 `ament_target_dependencies` |
| `cannot bind non-const lvalue reference` | 把临时的值传给了非 `const` 的引用 | 把参数改成 `const 类型&` |
| `No such file or directory`（在 `#include` 那行） | 找不到头文件 | 路径不对；ROS 2 里是 `package.xml` 或 `find_package` 少写了依赖 |

## 学完之后应该能回答

- `std::vector` 和 C 的数组有什么区别？
- `void f(std::vector<double> v)` 和 `void f(const std::vector<double>& v)` 有什么区别？该用哪个？
- 类里的 `public` 和 `private` 分别是什么意思？
- 头文件和源文件各放什么？
- `for (auto x : v)` 和 `for (auto& x : v)` 有什么区别？
- C++ 报了一屏幕的错，应该先看哪里？
