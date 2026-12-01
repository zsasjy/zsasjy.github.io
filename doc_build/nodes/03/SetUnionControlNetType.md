> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 设置UnionControlNet类型（SetUnionControlNetType）

<div class="node-meta"><code>SetUnionControlNetType</code><span>model/conditioning/controlnet</span><span>角色：ControlNet 加载</span><span class="star">★ 常用节点</span></div>

SetUnionControlNetType 节点让你选择控制网络使用哪种控制类型。它接受一个已有的控制网络，并创建一个带有所选控制类型的修改副本，原始控制网络保持不变。当选择 "auto" 时，存储的控制类型会被清除，以便自动检测类型。

## 参数

| 参数            | 类型                       | 默认 / 范围                                          | 说明                                                      |
| ------------- | ------------------------ | ------------------------------------------------ | ------------------------------------------------------- |
| `control_net` | CONTROL_NET · ControlNet | —（连线输入）                                          | 应用了指定类型设置的修改后控制网络                                       |
| `type`        | COMBO                    | auto、openpose、depth、hed/pidi/scribble/ted …共 9 项 | 告诉节点用哪种模型结构解析权重（flux / sd3 / stable_diffusion 等），选错会报错。 |

## 输出

| 输出          | 类型          | 说明         |
| ----------- | ----------- | ---------- |
| CONTROL_NET | CONTROL_NET | ControlNet |

## 怎么接

- **上游**：ControlNetLoader
- **下游**：ControlNetApplyAdvanced
- **接线**：输出 CONTROL_NET 接 ControlNetApplyAdvanced 的 `control_net`，同时要把预处理图接到 `image`。

## 使用案例

属于「ControlNet 加载」类节点，向下游提供控制模型。从 `control_net`、`type`（auto、openpose、depth、hed/pidi/scribble/ted …共 9 项） 开始填就能跑起来。典型接法：`ControlNetLoader` → 本节点 → `ControlNetApplyAdvanced`。输出类型是 CONTROL_NET，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SetUnionControlNetType 端口与连线示意](/svg/SetUnionControlNetType.svg)

## 同类节点

[应用ControlNet（旧版）](/nodes/03/ControlNetApply.md) · [应用ControlNet（旧版高级）](/nodes/03/ControlNetApplyAdvanced.md) · [应用ControlNet](/nodes/03/ControlNetApplySD3.md) · [应用ControlNet（阿里妈妈局部重绘）](/nodes/03/ControlNetInpaintingAliMamaApply.md)
