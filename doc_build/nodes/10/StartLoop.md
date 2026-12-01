> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# StartLoop（StartLoop）

<div class="node-meta"><code>StartLoop</code><span>utilities/looping</span><span>角色：数值读取</span></div>

Start Loop 节点在工作流内启动一个循环结构。它每次迭代运行一次连接的循环体，并可以通过三种方式计算迭代次数：固定重复次数（simple）、数值索引范围（For）或对列表中的每个项目执行一次（List）。每次迭代都会暴露当前索引、首/末标志，以及一个可选携带值，该值可以从一次迭代传递到下一次迭代。 ### 通用输入

## 参数

| 参数                            | 类型                    | 默认 / 范围      | 说明                                                          |
| ----------------------------- | --------------------- | ------------ | ----------------------------------------------------------- |
| `mode`                        | COMFY_DYNAMICCOMBO_V3 | —（连线输入）      | 循环迭代模式（默认："simple"）。所选模式决定显示哪些额外参数。                         |
| `cache_iterations`            | BOOLEAN · 布尔          | true / false | 重用之前执行中未更改的迭代结果。禁用以重新执行每次迭代。默认：false。                       |
| `parent_iteration`（选填）        | INT                   | 整数           | 连接外部 Start Loop 的 `iteration_index` 以嵌套此循环。此输入仅为强制输入（需要链接）。 |
| `initial_iteration_value`（选填） | COMFY_MATCHTYPE_V3    | —（连线输入）      | 在第一次迭代时作为 `current_iteration_value` 暴露的值。                   |

## 输出

| 输出                      | 类型                 | 说明                 |
| ----------------------- | ------------------ | ------------------ |
| iteration_index         | INT                | 整数                 |
| is_first                | BOOLEAN            | 布尔                 |
| is_last                 | BOOLEAN            | 布尔                 |
| list_item               | COMFY_MATCHTYPE_V3 | COMFY_MATCHTYPE_V3 |
| current_iteration_value | COMFY_MATCHTYPE_V3 | COMFY_MATCHTYPE_V3 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `mode`、`cache_iterations`（False） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StartLoop 端口与连线示意](/svg/StartLoop.svg)

## 同类节点

[EndLoop](/nodes/10/EndLoop.md)
