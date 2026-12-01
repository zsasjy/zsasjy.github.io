> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 设置CLIP约束（SetClipHooks）

<div class="node-meta"><code>SetClipHooks</code><span>advanced/hooks/clip</span><span>角色：CLIP 处理</span></div>

SetClipHooks 节点允许您对 CLIP 模型应用自定义钩子，从而对其行为进行高级修改。该节点可将钩子应用于条件化输出，并可选择启用 CLIP 调度功能。此节点会创建输入 CLIP 模型的克隆副本，并应用指定的钩子配置。

## 参数

| 参数               | 类型           | 默认 / 范围      | 说明                   |
| ---------------- | ------------ | ------------ | -------------------- |
| `clip`           | CLIP · 文本编码器 | —（连线输入）      | 已应用指定钩子的 CLIP 模型克隆副本 |
| `apply_to_conds` | BOOLEAN · 布尔 | true / false | —                    |
| `schedule_clip`  | BOOLEAN · 布尔 | true / false | —                    |
| `hooks`（选填）      | HOOKS · 钩子   | —（连线输入）      | —                    |

## 输出

| 输出    | 类型   | 说明    |
| ----- | ---- | ----- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip`、`apply_to_conds`（True）、`schedule_clip`（False） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SetClipHooks 端口与连线示意](/svg/SetClipHooks.svg)
