> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建约束LoRA（仅模型）（CreateHookLoraModelOnly）

<div class="node-meta"><code>CreateHookLoraModelOnly</code><span>advanced/hooks/create</span><span>角色：钩子</span></div>

此节点创建一个仅应用于模型组件的 LoRA（低秩适配）钩子，完全保持 CLIP 组件不变。它加载一个 LoRA 文件，并以指定的强度应用于模型，同时将 CLIP 强度设置为零。该节点可与之前的钩子链接，构建复杂的修改流程。

## 参数

| 参数               | 类型         | 默认 / 范围               | 说明                         |
| ---------------- | ---------- | --------------------- | -------------------------- |
| `lora_name`      | COMBO      | 文件/选项（运行时列出）          | 放 models/loras；文件名即风格/角色名。 |
| `strength_model` | FLOAT      | -20.0 \~ 20.0，步长 0.01 | 作用在扩散模型上的权重。               |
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

从 `lora_name`（文件/选项（运行时列出））、`strength_model`（1.0） 开始填就能跑起来。典型接法：`MODEL` → 本节点 → `SetClipHooks`。注意：多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 端口与连线示意

![CreateHookLoraModelOnly 端口与连线示意](/svg/CreateHookLoraModelOnly.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[创建约束LoRA](/nodes/12/CreateHookLora.md) · [创建约束模型为LoRA](/nodes/12/CreateHookModelAsLora.md) · [创建约束模型为LoRA（仅模型）](/nodes/12/CreateHookModelAsLoraModelOnly.md)
