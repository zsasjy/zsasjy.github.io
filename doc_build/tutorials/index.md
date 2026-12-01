> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 基础教程

这个栏目解决「第一次打开 ComfyUI 该干什么」的问题：怎么装、界面哪块是干什么的、第一张图怎么出、模型该丢哪个文件夹、提示词怎么写、键位怎么改。

节点细节不在这一栏，那部分去 [章节目录](/chapters/01-model-loading.md) 和 [全部节点索引](/nodes/index.md) 查，每篇都有参数表和端口连线图。

## 推荐顺序

| 顺序 | 教程                                  | 解决什么                      | 大概用时  |
| -- | ----------------------------------- | ------------------------- | ----- |
| 1  | [安装与启动](/tutorials/install.md)      | 把 ComfyUI 跑起来，能打开 8188 端口 | 20 分钟 |
| 2  | [界面导览](/tutorials/interface.md)     | 认清侧栏、画布、队列、设置都在哪          | 10 分钟 |
| 3  | [第一个文生图](/tutorials/first-image.md) | 用默认工作流出第一张图，看懂六个数         | 15 分钟 |
| 4  | [模型体系与存放](/tutorials/models.md)     | 模型放哪儿、怎么和别的前端共用           | 15 分钟 |
| 5  | [提示词写法](/tutorials/prompt.md)       | 让提示词真的生效                  | 20 分钟 |
| —  | [快捷键大全](/tutorials/shortcuts.md)    | 把高频操作从鼠标换成键盘              | 随时翻   |

## 只记五件事

如果只想先跑起来，记住这五条就够用一整天：

1. **模型放 `models/checkpoints`**，放完按 `R` 刷新节点定义，或者重启。
2. **`Ctrl + Enter` 执行**，`Ctrl + Alt + Enter` 中断，这两个键占你 80% 的操作。
3. **工作流是一张图**，`Ctrl + S` 存成 `.json`，别人发你的工作流直接拖进画布就能打开。
4. **画布缩放漂了就按 `.`**，一下回到全部节点。
5. **报错了先看底部日志面板**（`Ctrl` + 反引号），红字第一行通常就是原因。

## 和节点手册怎么配合

教程负责「流程」，节点页负责「细节」。典型用法是：在教程里学会 KSampler 该填什么，遇到某个参数不确定，直接搜节点名进 [KSampler](/nodes/02/KSampler.md) 页，那里有每个参数的类型、默认值、取值范围和上下游连线示意。

右上角搜索框支持中文关键词，输入「采样」「潜空间」「遮罩」都能命中对应节点和章节。
