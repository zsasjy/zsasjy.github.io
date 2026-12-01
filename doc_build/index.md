> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ComfyUI 节点完全手册

679 个内置节点，逐个说清怎么用

> 每个节点都给出用途、真实参数（类型 / 默认值 / 取值范围）、上下游接线方式，以及一张按端口画出的连线示意图。

[开始阅读](/guide/reading) | [按章节浏览](/chapters/01-model-loading)

## Features

- 📦 **覆盖 679 个内置节点**: 从本机 ComfyUI v0.42.1 的节点注册表直接导出，150 个分类、45 个输出节点全部在内，不含第三方插件。
- 🎛 **参数来自注册表**: 类型、默认值、min / max / step、下拉选项都是节点自己声明的，不是凭记忆写的近似值。
- 🧩 **五段式节点页**: 定位、参数表、输出、怎么接、端口示意图，再加几条实战提示，读完就能接线。
- 🔌 **端口示意图**: 每张图按真实端口生成：左边上游、中间节点、右边下游，端口颜色对应数据类型，一眼看出该连哪根线。
- 🗂 **12 章分区索引**: 模型加载、采样、条件编码、潜空间、图像、遮罩、视频、音频、文本、流程控制、3D、高级实验。
- 🔍 **全文搜索**: 支持 Algolia 检索，输内部名（KSampler）或中文名（采样）都能定位到节点页。
