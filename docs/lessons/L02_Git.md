# 第 2 课：Git 和 GitHub

目标：能独立完成"改文件、提交、推送"，出了常见问题知道怎么处理。
用时：6 小时左右，分三次，每次 2 小时。
前提：做完了第 1 课，有 GitHub 账号，已接受项目仓库的邀请。

## 先搞清楚两个词

- **Git**：装在你电脑上的工具，给文件夹"拍快照"。每拍一次，就记下当时所有文件的样子。以后可以看任何一次快照，也可以退回去。
- **GitHub**：一个网站，用来存放这些快照，让几个人能同步同一个项目。

打个比方：Git 像游戏的存档功能，GitHub 像云存档。

几个以后天天见的词：

| 词 | 意思 |
|---|---|
| 仓库（repository，repo） | 一个被 Git 管着的文件夹 |
| 提交（commit） | 一次快照 |
| 推送（push） | 把本地的快照传到 GitHub |
| 拉取（pull） | 把 GitHub 上别人新传的快照拿到本地 |
| 克隆（clone） | 第一次把 GitHub 上的仓库整个下载到本地 |

---

## 第一次：在自己电脑上用 Git

### 准备

```
$ git --version
git version 2.34.1
```

Ubuntu 自带 Git。如果提示没有，用 `sudo apt install git` 装。

告诉 Git 你是谁（只用做一次）。名字和邮箱换成你自己的，邮箱用注册 GitHub 的那个：

```
$ git config --global user.name "你的GitHub用户名"
$ git config --global user.email "你的邮箱"
$ git config --global init.defaultBranch main
$ git config --global core.editor nano
$ git config --global core.quotepath false
```

后三行的作用：新仓库的主线叫 `main`；需要编辑文字时用 `nano`；中文文件名正常显示。

### 建一个练习仓库

```
$ cd ~
$ mkdir git-practice
$ cd git-practice
$ git init
Initialized empty Git repository in /home/lili/git-practice/.git/
```

`git init` 把当前文件夹变成一个仓库。它建了一个隐藏文件夹 `.git`，所有快照都存在里面，不要动它。

### 第一次提交

```
$ echo "第一行" > note.txt
$ git status
```

你会看到 `note.txt` 列在 `Untracked files` 下面，是红色的。意思是：Git 看到了这个新文件，但还没管它。

```
$ git add note.txt
$ git status
```

现在 `note.txt` 变成绿色，列在 `Changes to be committed` 下面。意思是：已经放进"准备拍照的区域"。

```
$ git commit -m "加第一条笔记"
[main (root-commit) 3f2a1b7] 加第一条笔记
 1 file changed, 1 insertion(+)
```

拍照完成。`-m` 后面引号里的是这次快照的说明。

为什么要分 `add` 和 `commit` 两步：你可能同时改了五个文件，但只想把其中两个算作这一次快照。`add` 是挑选，`commit` 是按下快门。

想把所有改动一次全选上：`git add .`（点代表当前文件夹里的全部）。

### 再改，再提交

```
$ echo "第二行" >> note.txt
$ git status
$ git diff
```

`git diff` 显示你改了什么：绿色带 `+` 的是新加的行，红色带 `-` 的是删掉的行。按 `q` 退出。

```
$ git add .
$ git commit -m "加第二行"
$ git log
```

`git log` 列出所有快照，最新的在最上面。每个快照有一长串字母数字，是它的编号。按 `q` 退出。看简洁版用 `git log --oneline`。

### 后悔了怎么办

情况一：改乱了文件，还没 `add`，想恢复成上次快照的样子。

```
$ echo "乱写的" >> note.txt
$ git restore note.txt
$ cat note.txt
```

"乱写的"那行没了。注意这个操作会丢掉你的修改，找不回来。

情况二：已经 `add` 了，想撤回来。

```
$ git restore --staged note.txt
```

文件内容不变，只是从"准备拍照的区域"拿出来了。

### 练习

1. 在 `git-practice` 里新建 `a.txt` 和 `b.txt`，各写一行，**分两次提交**，每次只提交一个文件。
2. 用 `git log --oneline` 确认现在一共有 4 次提交。
3. 把 `a.txt` 改乱，用 `git diff` 看改动，再恢复。

---

## 第二次：连上 GitHub

### 配置 SSH 密钥

GitHub 要确认"推送的人真的是你"。办法是在你电脑上生成一对钥匙：私钥留在电脑上，公钥交给 GitHub。只用做一次。

```
$ ssh-keygen -t ed25519 -C "你的邮箱"
```

它会问三个问题（存在哪、密码、再输一次密码），**都直接按回车**。

```
$ cat ~/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3Nza...很长一串... 你的邮箱
```

这一整行就是公钥，从 `ssh-ed25519` 开始到邮箱结束，全部选中复制。

注意：带 `.pub` 的是公钥，可以给别人。不带 `.pub` 的 `id_ed25519` 是私钥，**任何时候都不要发给任何人**。

然后到 GitHub 网页上：

1. 点右上角头像，选 Settings。
2. 左边栏点 SSH and GPG keys。
3. 点 New SSH key，Title 随便写（比如"我的笔记本"），把公钥粘贴到 Key 框里，点 Add SSH key。

回到终端测试：

```
$ ssh -T git@github.com
```

第一次会问 `Are you sure you want to continue connecting (yes/no/[fingerprint])?`，输入 `yes` 回车。

你会看到：

```
Hi 你的用户名! You've successfully authenticated, but GitHub does not provide shell access.
```

看到 `Hi 你的用户名` 就成功了。

### 克隆项目仓库

```
$ cd ~
$ git clone git@github.com:chasen2041maker/campus-patrol-robots.git
$ cd campus-patrol-robots
$ ls
README.md  basics  data  docker  docs  notes  reports  ros2_ws
```

现在你电脑上有了完整的项目。用 VS Code 打开看看：`code .`

### 第一次推送

把第 1 课写的笔记放进来：

```
$ cp ~/practice/week01.md notes/
$ git status
$ git add notes/week01.md
$ git commit -m "加第 1 周笔记"
$ git push
```

打开浏览器，进仓库页面的 `notes` 文件夹，能看到你的 `week01.md`，旁边是你的提交说明。

### 拉取别人的更新

合作者往仓库里加了新东西之后，你要拿到本地：

```
$ git pull
```

养成习惯：**每次开始干活之前，先 `git pull`。**

### 每天的固定流程

```
$ cd ~/campus-patrol-robots
$ git pull                    # 1. 先拿最新的
  ...干活，改文件...
$ git status                  # 2. 看改了什么
$ git add .                   # 3. 选上
$ git commit -m "说明"        # 4. 拍快照
$ git push                    # 5. 传上去
```

### 练习

1. 在 `notes/` 里建 `about_me.md`，写上你电脑的系统版本、内存、显卡（第 0 课记下的），提交并推送。
2. 在 GitHub 网页上找到你的这次提交，点进去看它显示的改动。
3. 在 GitHub 网页上直接编辑 `about_me.md`（点文件，再点铅笔图标），加一行字，提交。然后回到终端 `git pull`，用 `cat` 确认本地也有了这一行。

---

## 第三次：出了问题怎么办

### 提交说明写错了

刚提交完，还没推送：

```
$ git commit --amend -m "新的说明"
```

已经推送了就不要改了，下次写好就行。

### 推送被拒绝

```
$ git push
 ! [rejected]        main -> main (fetch first)
```

意思是：GitHub 上有你本地没有的新提交（合作者推了东西，或者你在网页上改过）。先拉再推：

```
$ git pull
$ git push
```

`git pull` 时如果弹出一个编辑器让你写说明，直接保存退出就行（`nano` 里是 `Ctrl + O`、回车、`Ctrl + X`）。

### 冲突

你和合作者改了同一个文件的同一个地方，`git pull` 时 Git 不知道该听谁的，会提示：

```
CONFLICT (content): Merge conflict in notes/about_me.md
```

打开那个文件，会看到这样的标记：

```
<<<<<<< HEAD
你写的内容
=======
对方写的内容
>>>>>>> a1b2c3d
```

处理办法：

1. 把这一段改成你想要的最终样子（留你的、留对方的，或者两个都留）。
2. 把 `<<<<<<<`、`=======`、`>>>>>>>` 这三行标记删掉。
3. 保存，然后：

```
$ git add notes/about_me.md
$ git commit -m "解决冲突"
$ git push
```

在 VS Code 里打开冲突的文件，上面会有"采用当前更改 / 采用传入的更改 / 保留双方更改"的按钮，点一下就行。

少遇到冲突的办法：干活前先 `git pull`；每个人主要改自己的文件（你的笔记放 `notes/`，实验报告放 `reports/`）。

### 不该进仓库的文件

有些文件不应该提交：录包（太大）、编译生成的文件、密码和密钥。

仓库根目录有一个 `.gitignore` 文件，里面列的文件和文件夹 Git 会自动忽略。看看它：

```
$ cat .gitignore
```

本项目里 `data/` 下的东西都不进 Git。单个文件超过 50 MB 的不要提交。

### 几条规矩

1. 提交说明写清楚做了什么："加第 2 周笔记""修正巡检点坐标"。不要写"更新""改了一下"。
2. 小步提交：做完一件事就提交一次，不要攒一个星期。
3. 不要用 `git push -f`（强制推送）。它会覆盖掉 GitHub 上别人的东西。
4. 不要提交密码、密钥、个人信息。这个仓库是公开的，所有人都能看到。
5. 弄不明白状态时，先 `git status`，它会告诉你现在是什么情况、下一步可以做什么。

### 练习

故意制造一次冲突并解决它：

1. 在 GitHub 网页上编辑 `notes/about_me.md`，把第一行改成"网页版"，提交。
2. **不要 pull**，在本地把同一行改成"本地版"，`add`、`commit`。
3. `git push`，看到被拒绝。
4. `git pull`，看到冲突。
5. 打开文件解决冲突，提交，推送。

---

## 常见报错

| 报错 | 意思 | 怎么办 |
|---|---|---|
| `fatal: not a git repository` | 当前文件夹不是仓库 | 用 `pwd` 看自己在哪，`cd` 进仓库文件夹再试 |
| `Please tell me who you are` | 没配置名字和邮箱 | 做"第一次"里的 `git config` 那几行 |
| `Permission denied (publickey)` | GitHub 不认你的钥匙 | 重新检查公钥有没有完整粘贴到 GitHub；用 `ssh -T git@github.com` 测试 |
| `ssh: connect to host github.com port 22: Connection timed out` | 网络把这个通道挡住了 | 见下面"连不上 GitHub" |
| `remote: Permission to ... denied` | 你没有这个仓库的写权限 | 确认已接受仓库邀请 |
| `rejected ... (fetch first)` | GitHub 上有新东西 | 先 `git pull` 再 `git push` |
| `nothing to commit, working tree clean` | 没有改动可提交 | 不是错误。确认文件保存了没有 |
| `Changes not staged for commit` | 改了但还没 `add` | `git add .` 之后再 `commit` |
| 进了一个奇怪的界面退不出来 | 进了 vim 编辑器 | 按 `Esc`，输入 `:wq`，回车。做过 `core.editor nano` 的设置后就不会再遇到 |

### 连不上 GitHub

校园网有时会挡住 SSH 用的 22 端口。可以让它改走 443 端口：

```
$ nano ~/.ssh/config
```

写入：

```
Host github.com
    Hostname ssh.github.com
    Port 443
    User git
```

保存后再试 `ssh -T git@github.com`。还不行就换手机热点。

---

## 过关自测

不看资料：

1. 在 `notes/` 里新建 `test.md`，写三句话，提交并推送。
2. 在 GitHub 网页上找到这次提交。
3. 把 `test.md` 改乱，不提交，用一条命令恢复原样。
4. 说出 `git add`、`git commit`、`git push` 各自做了什么。

做得出来，这一课就过了。前置清单里的第 3 项可以打勾。

## 一页速查

| 想做什么 | 命令 |
|---|---|
| 看现在的状态 | `git status` |
| 看改了什么 | `git diff` |
| 选上所有改动 | `git add .` |
| 拍快照 | `git commit -m "说明"` |
| 传到 GitHub | `git push` |
| 拿最新的 | `git pull` |
| 看历史 | `git log --oneline` |
| 放弃没提交的修改 | `git restore 文件名` |
| 取消 add | `git restore --staged 文件名` |
| 改上一次的说明（没推送时） | `git commit --amend -m "新说明"` |
