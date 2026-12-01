> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 怎么读这本手册

这本手册覆盖 ComfyUI v0.42.1 的 **679 个官方内置节点**，按 12 章、150 个分类组织。它不是 API 参考的翻译，而是按"接线的人"的视角写的：一个节点吃进什么、吐出什么、该插在哪一段链路里。

## 三种进入方式

1. **知道节点名**：用顶部搜索框，输内部名（`KSampler`）或中文名（采样）都能命中；也可以按 `⌘/Ctrl + K` 唤起。
2. **知道要做什么**：从[章节目录](/chapters/01-model-loading.md)进入，每章开头有导语、关联工作流全景图、以及该章全部节点按分类排好的清单。
3. **只想找高频节点**：清单里带 ★ 的是 173 个高频节点，章节页表格里也标了星。

## 一个节点页包含什么

- **顶部信息条**：内部名、分类路径、角色（加载器 / 采样器 / 条件编码 / 遮罩处理…），高频节点会标 ★。
- **定位**：一段说明，讲这个节点解决什么问题、什么时候该用它。
- **参数表**：参数名、类型、默认值与取值范围、说明。连线输入的参数会标"选填"或显示为连线口。
- **输出**：每个输出口的类型，以及它在链路里代表什么。
- **怎么接**：推荐上游、推荐下游，以及一段接线逻辑——该把哪个口接到哪里、参数该怎么配。
- **端口与连线示意**：一张按真实端口生成的图，左边上游、中间节点、右边下游，端口圆点颜色对应数据类型。
- **实战提示**：几条真实可用的经验值，比如采样步数区间、ControlNet 强度、遮罩羽化像素。

## 数据类型速查

ComfyUI 的连线是强类型的，两根线颜色一样才连得上。下面 12 种是出现频率最高的。

| 类型                   | 含义            | 常见产出节点                                  | 常见消费节点                                  |
| -------------------- | ------------- | --------------------------------------- | --------------------------------------- |
| `MODEL`              | 扩散模型权重        | CheckpointLoaderSimple、UNETLoader       | KSampler、ModelSamplingFlux              |
| `CLIP`               | 文本编码器         | CheckpointLoaderSimple、CLIPLoader       | CLIPTextEncode                          |
| `VAE`                | 自编码器          | CheckpointLoaderSimple、VAELoader        | VAEDecode、VAEEncode                     |
| `CONDITIONING`       | 条件张量（编码后的提示词） | CLIPTextEncode、ControlNetApplyAdvanced  | KSampler 的 positive / negative          |
| `LATENT`             | 潜空间图像         | EmptyLatentImage、VAEEncode、KSampler     | KSampler、VAEDecode                      |
| `IMAGE`              | 像素图像          | VAEDecode、LoadImage、ImageScale          | SaveImage、VAEEncode                     |
| `MASK`               | 单通道遮罩         | LoadImage（alpha）、MaskEditor、ImageToMask | SetLatentNoiseMask、ImageCompositeMasked |
| `AUDIO`              | 音频波形          | LoadAudio、VAEDecodeAudio                | SaveAudio、CreateVideo                   |
| `VIDEO`              | 视频帧序列         | CreateVideo、视频模型解码节点                    | SaveVideo、SaveWEBM                      |
| `CONTROL_NET`        | ControlNet 权重 | ControlNetLoader                        | ControlNetApplyAdvanced                 |
| `SIGMAS`             | 噪声调度表         | BasicScheduler、KSamplerSelect           | SamplerCustom                           |
| `SAMPLER` / `GUIDER` | 采样器对象 / 引导器   | KSamplerSelect、CFGGuider                | SamplerCustom                           |

## 最小链路

任何文生图工作流都绕不开这四段：**加载模型 → 编码提示词 + 建空白潜空间 → 采样 → 解码落盘**。

![文生图最小链路](/svg/wf-txt2img.svg)

把它跑通，再往上叠 LoRA、ControlNet、高清修复。其余九张全景图在各自章节开头。

## 节点角色

每个节点页顶部标了"角色"，它决定了这个节点在链路里的位置。39 种角色中，最常打交道的 10 种：

| 角色    | 干什么                          | 典型节点                                    |
| ----- | ---------------------------- | --------------------------------------- |
| 加载器   | 从磁盘读权重，产出 MODEL / CLIP / VAE | CheckpointLoaderSimple、UNETLoader       |
| 模型补丁  | 改模型行为，不换权重                   | LoraLoader、ModelSamplingAuraFlow        |
| 采样器   | 执行去噪，LATENT 进 LATENT 出       | KSampler、KSamplerAdvanced               |
| 条件编码  | 文本 → CONDITIONING            | CLIPTextEncode、CLIPTextEncodeFlux       |
| 条件修饰  | 改已有条件，不新建                    | ConditioningCombine、ConditioningSetArea |
| 图像处理  | 像素进出，缩放裁切调色                  | ImageScale、ImageBlur                    |
| 遮罩处理  | 遮罩进出，膨胀羽化合成                  | GrowMask、FeatherMask                    |
| 潜空间处理 | LATENT 进出，切块拼接               | LatentUpscale、LatentComposite           |
| 输出落盘  | 保存或预览结果                      | SaveImage、PreviewImage                  |
| 工具节点  | 数值、开关、逻辑、批处理                 | PrimitiveNode、ImpactSwitch              |

## 版本与范围

- **版本**：节点清单与参数取自 ComfyUI **v0.42.1** 的 `NODE_CLASS_MAPPINGS`，参数的范围与默认值来自各节点的 `INPUT_TYPES`。
- **范围**：只含官方内置节点（`nodes.py` 与 `comfy_extras/`）。第三方插件（Impact Pack、WAS Node Suite、Comfyroll 等）不在内。
- **更新**：升级 ComfyUI 后重跑生成脚本即可刷新（见仓库 README）。
