> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 提示词写法

ComfyUI 的提示词是「纯文本 → CLIP 编码」的直通管道：你在 `CLIPTextEncode` 里写的每一个字，都会原样进到文本编码器。它不像某些前端会自动帮你补触发词、自动加权，写什么就是什么。

## 正向与反向

默认工作流有两个 `CLIPTextEncode`，一个接 `positive`，一个接 `negative`：

- **正向**：你想看到的东西 —— 主体、动作、环境、光线、镜头、风格
- **反向**：你不想要的东西 —— 模糊、畸形、水印、多余的手指

反向提示词不是万能的。它的作用是「把结果往远离这些概念的方向推」，写多了反而会削弱正向描述。控制在 5\~15 个词，专治高频问题即可，不要堆一屏。

## 结构比词表重要

按这个顺序组织，模型理解得最稳：

```
主体 + 主体细节 + 动作姿态 + 环境场景 + 光线 + 镜头视角 + 画质/风格词
```

一个能直接用的例子：

```
a young woman in a linen shirt, sitting by a cafe window, holding a ceramic cup,
afternoon sunlight through the glass, shallow depth of field, 50mm lens, film grain
```

**越靠前的词权重越高**，这是 CLIP 的注意力分布决定的，不是玄学。所以主体永远放最前面，风格词放最后。

## 权重语法

| 写法           | 效果                    |
| ------------ | --------------------- |
| `(word)`     | 加权，约等于 `word` 的 1.1 倍 |
| `(word:1.3)` | 精确加权，1.3 倍            |
| `((word))`   | 嵌套加权，约 1.21 倍         |
| `[word]`     | 降权，约 0.9 倍            |
| `[word:0.6]` | 精确降权                  |

数值建议控制在 `0.5 ~ 1.5` 之间。超过 1.6 容易出现画面崩坏、色块、重复结构，因为文本嵌入被推得太远，超出了模型训练时的分布范围。

括号在 ComfyUI 里是语法，如果描述里天然含括号（比如 `(smiling)` 只是想说在笑) 要么转义成 `\(smiling\)`，要么干脆改写成 `smiling`。

## BREAK：分段编码

```
a red sports car parked on a wet street, night city lights
BREAK
cinematic lighting, neon reflections, 35mm film
```

`BREAK` 会把文本切成两段**分别编码再拼接**，效果是两段的权重互不稀释。长提示词里，前面描述主体的部分容易被后面的风格词冲淡，用 `BREAK` 隔开能保住主体。

它和直接换行的区别：换行只是排版，`BREAK` 才改变编码方式。

## 调用 Embedding

放在 `models/embeddings` 里的 embedding，在提示词里这样引用：

```
a portrait photo, embedding:easynegative
```

带权重：

```
a portrait photo, (embedding:myStyle:0.8)
```

有些 embedding 有触发词（作者会说明），不加触发词可能完全无效果，这一点务必看作者说明。

## 中文提示词能用吗

能输入，但效果取决于底模。CLIP 文本编码器是在英文语料上训练的，中文基本是「字面 token 化」，理解和英文差一个量级。

结论：**提示词写英文，界面语言用中文**。这两件事互不影响，别为了界面好看牺牲出图质量。

如果非要用中文，找专门做了中文对齐的模型，或者用翻译节点在链路里转换，但那属于额外工程。

## 让提示词更可控的几个习惯

**一次只改一个变量。** 改 `seed` 看构图，改提示词看内容，改 `cfg` 看贴合度。三个一起动，你永远不知道是谁的功劳。

**固定 seed 迭代。** 找到喜欢的构图后锁住 seed，再微调提示词，能精确看到每个词带来的变化。

**用反向提示词治具体问题。** 手画坏了就别写 `bad hands`，写具体的 `extra fingers, fused fingers, missing fingers`，越具体越有效。

**少用「杰作」「最佳画质」这类空词。** 这些词在很多底模里已被过度训练成噪声，加了不加几乎没区别，不如写具体的光线和镜头。

**cfg 和提示词要一起看。** 提示词没效果，先看 `cfg` 是不是低于 5；cfg 拉高到 10 以上画面发硬发灰，那是过拟合，该降回来。

## 参数联动速查

| 现象         | 优先调                                    |
| ---------- | -------------------------------------- |
| 完全不理提示词    | 提高 `cfg` 到 7\~8，检查连线是否接反               |
| 画面发灰、对比度过高 | 降 `cfg` 到 5\~6                         |
| 细节糊        | 加 `steps` 到 30，换 `dpmpp_2m` + `karras` |
| 构图单调、都是一个样 | 换 `seed`，或在提示词里加镜头/景别变化                |
| 主体被风格词盖住   | 用 `BREAK` 分隔，或给主体加权重                   |

## 下一步

到这里基础链路就通了。想看具体某个编码节点的参数范围和上下游，去 [CLIPTextEncode](/nodes/03/CLIPTextEncode.md)；想系统补节点知识，从 [章节目录](/chapters/01-model-loading.md) 开始。
