> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 移除背景（RemoveBackground）

<div class="node-meta"><code>RemoveBackground</code><span>image/background removal</span><span>角色：遮罩处理</span></div>

Remove Background 节点会生成一个前景遮罩，将主体与输入图像的背景分离开来。它使用背景去除模型分析图像，并生成一个突出显示前景元素的遮罩。

## 参数

| 参数                 | 类型                 | 默认 / 范围 | 说明                     |
| ------------------ | ------------------ | ------- | ---------------------- |
| `bg_removal_model` | BACKGROUND_REMOVAL | —（连线输入） | —                      |
| `image`            | IMAGE · 图像         | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mask | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / SAM3_Detect
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `bg_removal_model`、`image` 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RemoveBackground 端口与连线示意](/svg/RemoveBackground.svg)
