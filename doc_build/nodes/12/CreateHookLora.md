> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建约束LoRA（CreateHookLora）

<div class="node-meta"><code>CreateHookLora</code><span>advanced/hooks/create</span><span>角色：钩子</span></div>

此节点用于生成钩子对象，以便对模型应用 LoRA（低秩适配）修改。它加载指定的 LoRA 文件，创建可调整模型和 CLIP 强度的钩子，然后将这些钩子与传入的任何现有钩子合并。该节点通过缓存先前加载的 LoRA 文件来避免冗余操作，从而高效管理 LoRA 加载。

## 参数

| 参数               | 类型         | 默认 / 范围               | 说明                         |
| ---------------- | ---------- | --------------------- | -------------------------- |
| `lora_name`      | COMBO      | 文件/选项（运行时列出）          | 放 models/loras；文件名即风格/角色名。 |
| `strength_model` | FLOAT      | -20.0 \~ 20.0，步长 0.01 | 作用在扩散模型上的权重。               |
| `strength_clip`  | FLOAT      | -20.0 \~ 20.0，步长 0.01 | 作用在文本编码器上的权重。              |
| `prev_hooks`（选填） | HOOKS · 钩子 | —（连线输入）               | —                          |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 钩子 | HOOKS | 钩子 |

## 怎么接

- **上游**：MODEL / CLIP / LORA
- **下游**：SetClipHooks / CombineHooks2 / 模型钩入口
- **接线**：输出 HOOKS 挂到模型的钩子入口（如 SetClipHooks、模型输入的 hooks 口），可再用 CombineHooks 合并多组。

## 使用案例

从 `lora_name`（文件/选项（运行时列出））、`strength_model`（1.0）、`strength_clip`（1.0） 开始填就能跑起来。典型接法：`MODEL` → 本节点 → `SetClipHooks`。注意：多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 端口与连线示意

![CreateHookLora 端口与连线示意](/svg/CreateHookLora.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[创建约束LoRA（仅模型）](/nodes/12/CreateHookLoraModelOnly.md) · [创建约束模型为LoRA](/nodes/12/CreateHookModelAsLora.md) · [创建约束模型为LoRA（仅模型）](/nodes/12/CreateHookModelAsLoraModelOnly.md)
