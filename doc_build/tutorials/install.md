> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 安装与启动

装 ComfyUI 有三种主流形态，先按你的情况选一种，别三种混着装 —— 混装最容易出现「明明装了模型却读不到」。

| 形态           | 适合谁                | 优点                  | 代价                 |
| ------------ | ------------------ | ------------------- | ------------------ |
| 桌面版（Desktop） | 只想画画、不折腾环境         | 图形化装、自动更新、自带 Python | 目录结构被包在应用内，改起来绕    |
| 便携版 / 整合包    | Windows 用户、显卡驱动已就绪 | 解压即用，不用碰 Python     | 体积大，更新要下新包或跑更新脚本   |
| 源码安装         | 要开发、要装自定义节点、要接 API | 最灵活，和代码零距离          | 需要自己管 Python 环境和依赖 |

下面按源码安装写，因为它能把你后面可能踩的坑提前暴露出来；桌面版和整合包本质上也是同一套东西，只是帮你把这些步骤做完了。

## 源码安装（Windows / macOS / Linux 通用）

前提：装好 Git，Python 3.10 以上（3.12 / 3.13 都可以），NVIDIA 显卡建议装好驱动和 CUDA 版 PyTorch。

```bash
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

如果你用的是 NVIDIA 显卡，`requirements.txt` 里装到的 torch 可能不是 CUDA 版，验证一下：

```bash
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

输出里 `cuda.is_available()` 是 `False` 就说明装成 CPU 版了，去 PyTorch 官网复制对应 CUDA 版本的安装命令重装一次。

## 启动

```bash
python main.py
```

看到 `To see the GUI go to: http://127.0.0.1:8188` 就成功了，浏览器打开这个地址。

常用启动参数：

| 参数                         | 用途                    |
| -------------------------- | --------------------- |
| `--listen 0.0.0.0`         | 允许局域网其他设备访问（手机、另一台电脑） |
| `--port 8189`              | 换端口，8188 被占用时用        |
| `--lowvram`                | 显存很紧（6G 以下）时启用        |
| `--preview-method auto`    | 生成过程中实时预览潜空间画面        |
| `--output-directory /path` | 自定义输出目录               |

正式用时建议写成启动脚本，省得每次敲路径。

## 第一次打开检查清单

1. 页面能正常渲染，左侧有「工作流」，画布中央有默认文生图工作流。
2. 底部队列面板能看到 `Queue` 和 `History`。
3. 点一下「运行」，如果提示找不到模型，说明 `models/checkpoints` 里还没有 checkpoint，去 [模型体系与存放](/tutorials/models.md) 放一个再回来。
4. 浏览器控制台（F12）没有大量红色报错，有的话多半是 `static` 目录资源没加载，检查启动日志。

## 打不开页面怎么查

按这个顺序排，基本能定位：

1. **终端有没有报错就退出了** —— 通常是 Python 版本太低、依赖没装全、或者 `torch` 装错平台。
2. **端口被占用** —— 启动日志里会有 `Address already in use`，换 `--port` 或杀掉占用进程。
3. **`127.0.0.1:8188` 打得开但白屏** —— 大概率是浏览器缓存，强制刷新；还不行看启动日志里前端静态文件的加载路径。
4. **别的设备连不上** —— 默认只监听本机，必须加 `--listen 0.0.0.0`，同时确认防火墙放行。
5. **能打开但生成就崩** —— 显存不足，先降分辨率或加 `--lowvram`，看日志里的 `CUDA out of memory`。

这些错误的更多细节整理在 [常见报错排查](/guide/errors.md)。

## 更新

源码安装的更新就三步，顺序别反：

```bash
git pull
pip install -r requirements.txt
```

更新完如果节点列表有变化，按 `R` 刷新节点定义，或者重启进程。自定义节点报错的话，先看它自己的 `requirements.txt` 是不是也要重装 —— 主仓库更新后和旧依赖不匹配是最常见的升级翻车原因。

桌面版直接在应用内点更新；整合包一般有单独的更新脚本，别用 `git pull` 去更新整合包，容易把环境搞坏。

## 下一步

环境跑起来了就去 [界面导览](/tutorials/interface.md)，先把界面认全，再出第一张图。
