# 第 1 课：Linux 命令行

目标：不碰鼠标，在终端里完成日常的文件操作、装软件、运行程序。
用时：8 小时左右，分四次，每次 2 小时。
前提：做完了第 0 课。

为什么要学这个：机器人上跑的是 Linux，没有桌面和鼠标，所有操作都是敲命令。后面的 ROS 2 也全是在终端里用的。

怎么学：每条命令都自己敲一遍，不要复制粘贴。敲之前先猜它会输出什么，再看结果。敲错了没关系，终端不会坏。

---

## 第一次：认识终端，学会走动

### 终端里那一行字是什么意思

打开 Ubuntu 终端，你会看到：

```
lili@DESKTOP-ABC:~$
```

| 部分 | 意思 |
|---|---|
| `lili` | 你的用户名 |
| `DESKTOP-ABC` | 电脑名 |
| `~` | 你现在所在的文件夹。`~` 代表主目录 |
| `$` | 提示符，意思是"等你输入" |

下面的例子里，`$` 后面的才是你要敲的，`$` 本身不用敲。

### 我在哪，这里有什么

```
$ pwd
/home/lili
```

`pwd` 打印你现在所在的文件夹的完整路径。

```
$ ls
```

`ls` 列出当前文件夹里有什么。新装的系统主目录是空的，所以什么都不显示。

```
$ ls -a
.  ..  .bash_history  .bashrc  .profile
```

加了 `-a` 会把隐藏的文件也列出来。Linux 里名字以点开头的就是隐藏文件。`-a` 这种写在命令后面的东西叫"选项"。

```
$ ls -l /
```

`-l` 是用详细格式显示。后面的 `/` 是告诉它看哪个文件夹，`/` 是整个系统最顶层的文件夹，叫"根目录"。

### 路径

Linux 里文件夹之间用 `/` 分隔（Windows 用的是 `\`）。

| 写法 | 意思 |
|---|---|
| `/` | 根目录 |
| `~` | 主目录，也就是 `/home/你的用户名` |
| `.` | 当前文件夹 |
| `..` | 上一层文件夹 |
| `/home/lili/ws` | 绝对路径：从根目录一路写下来 |
| `ws/notes` | 相对路径：从当前文件夹开始算 |

### 走动

```
$ cd /
$ pwd
/
$ ls
bin  boot  dev  etc  home  lib  ...
$ cd home
$ pwd
/home
$ cd ..
$ pwd
/
$ cd ~
$ pwd
/home/lili
```

`cd` 是进入文件夹。只敲 `cd` 不带任何东西，也是回主目录。`cd -` 是回到上一次所在的文件夹。

### 四个省事的习惯

1. **Tab 补全。** 敲 `cd /ho` 然后按 Tab，它会自动补成 `cd /home/`。有多个可能时按两下 Tab 会列出来。以后任何路径和命令都不要敲完整，敲前几个字母就按 Tab，既快又不会敲错。
2. **上下方向键。** 按上键可以调出之前敲过的命令。
3. **`Ctrl + C`。** 停掉正在运行的程序。程序卡住不动时就按它。
4. **`clear`。** 清空屏幕。

### 练习

1. 进入 `/usr/bin`，用 `ls` 看看里面有多少东西。这里放的是系统里的各种命令。
2. 不用 `cd ~`，只用 `cd ..` 一层一层回到根目录，每走一步用 `pwd` 确认。
3. 用一条命令从根目录直接回到主目录。
4. 敲 `cd /u` 按 Tab，再敲 `sh` 按 Tab，看看它带你到了哪。

---

## 第二次：建、看、改、删

先建一个练习用的文件夹：

```
$ cd ~
$ mkdir practice
$ cd practice
```

### 建

```
$ mkdir a
$ mkdir -p b/c/d
$ touch hello.txt
$ ls
a  b  hello.txt
```

- `mkdir` 建文件夹。`-p` 可以一次建好多层。
- `touch` 建一个空文件。

### 往文件里写东西

```
$ echo "第一行" > hello.txt
$ echo "第二行" >> hello.txt
$ cat hello.txt
第一行
第二行
```

- `echo` 是把后面的字打印出来。
- `>` 把打印的内容写进文件，**会覆盖原来的内容**。
- `>>` 是接在文件末尾，不覆盖。
- `cat` 把文件内容显示出来。

### 用编辑器改文件

```
$ nano hello.txt
```

`nano` 是终端里的简单编辑器。用方向键移动，直接打字。

- 保存：按 `Ctrl + O`，再按回车。
- 退出：按 `Ctrl + X`。

屏幕最下面两行有提示，`^` 就是 Ctrl 键。

文件长的话，用 VS Code 改更舒服：`code hello.txt`。

### 看

| 命令 | 用处 |
|---|---|
| `cat 文件` | 全部显示，适合短文件 |
| `less 文件` | 一页一页看，空格翻页，按 `q` 退出 |
| `head -n 5 文件` | 只看前 5 行 |
| `tail -n 5 文件` | 只看最后 5 行 |

`less` 进去之后退不出来？按 `q`。

### 复制、移动、改名

```
$ cp hello.txt copy.txt
$ cp -r b b_copy
$ mv copy.txt a/
$ mv hello.txt hi.txt
$ ls
a  b  b_copy  hi.txt
$ ls a
copy.txt
```

- `cp 原文件 新文件` 是复制。复制文件夹要加 `-r`。
- `mv` 有两个用处：移动到别的文件夹，或者改名。

### 删

```
$ rm hi.txt
$ rm -r b_copy
```

- `rm` 删文件。删文件夹要加 `-r`。
- **Linux 没有回收站，删了就没了。** 敲 `rm` 之前看清楚路径。特别是 `rm -r`，敲完先别回车，再看一遍。

### 通配符

`*` 代表任意多个字符。

```
$ touch a1.txt a2.txt b1.c
$ ls *.txt
a1.txt  a2.txt
$ ls a*
a1.txt  a2.txt
```

### 练习

1. 在 `practice` 里建出这个结构：

   ```
   practice/
   ├── src/
   │   └── main.c
   ├── doc/
   │   └── readme.txt
   └── data/
   ```

2. 往 `readme.txt` 里写三行字，用 `cat` 确认。
3. 把 `readme.txt` 复制到 `data/` 里，并改名叫 `backup.txt`。
4. 删掉 `doc` 整个文件夹。
5. 装一个工具看结构（下一次会讲 `apt`，这里先照敲）：`sudo apt install tree`，然后敲 `tree`。

---

## 第三次：装软件、找东西、权限

### 装软件

```
$ sudo apt update
$ sudo apt install tree htop
```

- `sudo apt update` 刷新软件清单。隔了几天没装过东西，装之前先跑一次。
- `sudo apt install 名字` 装软件，可以一次写多个。
- `sudo apt remove 名字` 卸载。

试试刚装的：`tree ~/practice` 画出文件夹结构；`htop` 看电脑现在在跑什么，按 `q` 退出。

### 不知道命令怎么用

```
$ ls --help
$ man ls
```

`--help` 打印简短说明。`man` 是完整手册，按 `q` 退出。看不懂英文就把命令名拿去搜。

### 在文件里找字

```
$ cd ~/practice
$ echo "int main() { return 0; }" > src/main.c
$ grep "main" src/main.c
int main() { return 0; }
$ grep -n "main" src/main.c
1:int main() { return 0; }
$ grep -rn "main" .
./src/main.c:1:int main() { return 0; }
```

- `grep "要找的字" 文件` 把含有这些字的行打印出来。
- `-n` 显示行号。`-r` 在整个文件夹里找。

### 按名字找文件

```
$ find . -name "*.c"
./src/main.c
$ find ~ -name "backup.txt"
```

`find 从哪开始找 -name "名字"`。

### 管道

`|` 把前一条命令的输出交给后一条命令处理。

```
$ ls /usr/bin | grep python
$ ls /usr/bin | wc -l
```

第一条：列出 `/usr/bin` 里的东西，只留下名字里有 python 的。第二条：数一数有多少个（`wc -l` 是数行数）。

### 权限和运行脚本

把几条命令写进一个文件，就是脚本。

```
$ cd ~/practice
$ nano hello.sh
```

写入下面三行，保存退出：

```
#!/bin/bash
echo "今天是 $(date)"
echo "我在 $(pwd)"
```

运行它：

```
$ ./hello.sh
bash: ./hello.sh: Permission denied
```

报错了，因为它还没有"可以执行"的权限。

```
$ ls -l hello.sh
-rw-r--r-- 1 lili lili 62 Dec 10 20:00 hello.sh
$ chmod +x hello.sh
$ ls -l hello.sh
-rwxr-xr-x 1 lili lili 62 Dec 10 20:00 hello.sh
$ ./hello.sh
今天是 ...
我在 /home/lili/practice
```

- 最前面那串 `rwx` 是权限：`r` 可读，`w` 可写，`x` 可执行。
- `chmod +x` 加上可执行权限。
- 运行当前文件夹里的程序要写 `./名字`，前面的 `./` 不能省。

### 练习

1. 用一条带管道的命令，数一数 `/etc` 里有多少个名字以 `.conf` 结尾的文件。
2. 写一个脚本 `mk.sh`：运行后在当前文件夹建 `out` 文件夹，并在里面建一个 `log.txt`，写入当前日期。
3. 用 `grep` 在 `~/.bashrc` 里找出所有含有 `alias` 的行，带行号。

---

## 第四次：环境变量，编译 C 程序

### 环境变量

环境变量是终端里的一些"全局设置"，名字是大写的，用 `$名字` 取值。

```
$ echo $HOME
/home/lili
$ echo $USER
lili
$ echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:...
```

`PATH` 最重要：你敲一个命令时，系统就是按 `PATH` 里列的这些文件夹，一个一个去找这个命令的。

```
$ which ls
/usr/bin/ls
```

`which` 告诉你某个命令到底在哪。以后遇到 `command not found`，多半是没装，或者它所在的文件夹不在 `PATH` 里。

### `~/.bashrc` 和 `source`

`~/.bashrc` 是一个脚本，每次打开新终端时自动执行。想让某个设置每次都生效，就写进这个文件。

```
$ nano ~/.bashrc
```

翻到最后，加一行：

```
alias ll='ls -l'
```

保存退出。这时候敲 `ll` 还不行，因为当前终端是之前打开的。

```
$ source ~/.bashrc
$ ll
```

`source` 是让文件里的设置在当前终端立刻生效。或者关掉终端重开也行。

这一段后面学 ROS 2 时天天要用：ROS 2 装好后要 `source` 一个文件才能用，通常会把那一行写进 `~/.bashrc`。

### 编译运行 C 程序

```
$ sudo apt install build-essential
$ gcc --version
```

`build-essential` 是编译 C 和 C++ 要用的一套工具。

```
$ cd ~/practice/src
$ nano main.c
```

写入：

```c
#include <stdio.h>

int main() {
    printf("hello from Linux\n");
    return 0;
}
```

编译并运行：

```
$ gcc main.c -o main
$ ls
main  main.c
$ ./main
hello from Linux
```

- `gcc 源文件 -o 输出的名字`。
- 和在 Windows 上用 Dev-C++ 或 VS 点"运行"按钮是一回事，只是这里每一步都看得见。

### 练习

1. 把你以前写过的一个 C 程序（比如冒泡排序）拿到 Linux 里编译运行。
2. 故意把代码里的一个分号删掉再编译，读一读报错信息：它说的是哪一行？
3. 给 `~/.bashrc` 加一个别名 `cdp`，敲它就能直接进入 `~/practice`。

---

## 常见报错

| 报错 | 意思 | 怎么办 |
|---|---|---|
| `command not found` | 没有这个命令 | 检查有没有敲错；没敲错就是没装，用 `sudo apt install` 装 |
| `No such file or directory` | 找不到这个文件或文件夹 | 用 `pwd` 看自己在哪，用 `ls` 看文件名到底是什么，注意大小写 |
| `Permission denied` | 没有权限 | 运行脚本就 `chmod +x`；装软件或改系统文件就在前面加 `sudo` |
| `Is a directory` | 你对文件夹用了只能对文件用的命令 | 比如 `cat` 了一个文件夹，或 `rm` 文件夹没加 `-r` |
| `Unable to locate package` | `apt` 找不到这个软件 | 先 `sudo apt update`，再检查名字有没有拼错 |
| 终端卡住没反应 | 程序在运行，或者在等你输入 | 按 `Ctrl + C`。在 `less` 或 `man` 里按 `q` |

Linux 里大小写是不同的：`Hello.txt` 和 `hello.txt` 是两个文件。

文件名和文件夹名不要用空格和中文，用英文、数字、下划线、短横线。

---

## 过关自测

限时 10 分钟，不看资料：

1. 在主目录下建 `test/a/b` 三层文件夹。
2. 在 `b` 里建 `hello.c`，写一个打印 hello 的程序，编译运行。
3. 把 `hello.c` 复制到 `test/` 下并改名为 `hi.c`。
4. 用一条命令找出 `test/` 下所有 `.c` 文件。
5. 删掉整个 `test/`。

做得出来，这一课就过了。做不出来的那一步，回到对应的部分再练一遍。

## 这周的笔记

在 `~/practice` 里建一个 `week01.md`，写下：

1. 这一课里你觉得最有用的 10 个命令，每个用自己的话写一句它是干什么的。
2. 你遇到的一个报错，是怎么解决的。

这个文件下一课会用 Git 提交到项目仓库。
