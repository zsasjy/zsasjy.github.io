> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 05 图像处理

像素空间的操作：缩放、裁切、拼接、滤镜、检测、合成。图像节点最大的特点是**可以任意串联**——一串处理不会额外消耗显存，但每次插值都会损失细节，所以顺序很重要：先裁切后缩放，先合成后锐化。

## 关联工作流

### 图生图 + 高清修复

![图生图 + 高清修复](/svg/wf-img2img.svg)

<p class="figcap">图生图的关键是把原图 VAEEncode 后接进采样器，并把 denoise 降到 0.4-0.7。高清修复则是「超分模型放大 → 低降噪二次采样」的两段式，比单次大图直出细节更稳。</p>

## 本章节点分布

| 分类                          | 中文名        | 节点数 |
| --------------------------- | ---------- | --- |
| `image`                     | 图像         | 21  |
| `image/detection`           | 图像 · 检测与分割 | 17  |
| `image/transform`           | 图像 · 几何变换  | 14  |
| `image/batch`               | 图像 · 批次    | 12  |
| `image/geometry estimation` | 图像 · 几何估计  | 9   |
| `image/filters`             | 图像 · 滤镜    | 8   |
| `image/color`               | 图像 · 色彩空间  | 6   |
| `image/upscaling`           | 图像 · 缩放    | 5   |
| `image/adjustments`         | 图像 · 色彩调整  | 2   |
| `image/background removal`  | 图像 · 去背景   | 1   |
| `image/post-processors`     | 图像 · 后处理   | 1   |
| `image/pre-processors`      | 图像 · 预处理   | 1   |
| `image/shader`              | 图像 · 着色器   | 1   |

## 节点清单

### 图像

<span class="catpath">`image` · 21 个</span>

| 节点                                                                                                        | 角色   | 参数 | 输出              |
| --------------------------------------------------------------------------------------------------------- | ---- | -- | --------------- |
| [AddLayer](/nodes/05/AddLayer.md)<br/><code>AddLayer</code>                                               | 图层组  | 14 | LAYERS          |
| [空图像](/nodes/05/EmptyImage.md)<br/><code>EmptyImage</code>                                                | 图像处理 | 4  | IMAGE           |
| [获取图像尺寸](/nodes/05/GetImageSize.md) ★<br/><code>GetImageSize</code>                                       | 数值读取 | 1  | INT / INT / INT |
| [图像对比](/nodes/05/ImageCompare.md)<br/><code>ImageCompare</code>                                           | 输出落盘 | 3  | —               |
| [创建分层图像](/nodes/05/ImageCompositor.md)<br/><code>ImageCompositor</code>                                   | 输出落盘 | 2  | IMAGE / MASK    |
| [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md)<br/><code>LayersFromBoundingBoxes</code>  | 图层组  | 7  | LAYERS          |
| [加载图像](/nodes/05/LoadImage.md) ★<br/><code>LoadImage</code>                                               | 图像处理 | 1  | IMAGE / MASK    |
| [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md)<br/><code>LoadImageDataSetFromFolder</code>            | 图像处理 | 1  | IMAGE           |
| [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) ★<br/><code>LoadImageMask</code>                                 | 遮罩处理 | 2  | MASK            |
| [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)<br/><code>LoadImageOutput</code>                               | 图像处理 | 1  | IMAGE / MASK    |
| [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)<br/><code>LoadImageTextDataSetFromFolder</code> | 图像处理 | 1  | IMAGE / STRING  |
| [Painter](/nodes/05/Painter.md)<br/><code>Painter</code>                                                  | 图像处理 | 5  | IMAGE / MASK    |
| [预览图像](/nodes/05/PreviewImage.md) ★<br/><code>PreviewImage</code>                                         | 输出落盘 | 1  | IMAGE           |
| [保存动画（APNG）](/nodes/05/SaveAnimatedPNG.md)<br/><code>SaveAnimatedPNG</code>                               | 输出落盘 | 4  | IMAGE           |
| [保存动画（WEBP）](/nodes/05/SaveAnimatedWEBP.md)<br/><code>SaveAnimatedWEBP</code>                             | 输出落盘 | 6  | IMAGE           |
| [保存图像](/nodes/05/SaveImage.md) ★<br/><code>SaveImage</code>                                               | 输出落盘 | 2  | IMAGE           |
| [保存图像（高级）](/nodes/05/SaveImageAdvanced.md)<br/><code>SaveImageAdvanced</code>                             | 输出落盘 | 3  | IMAGE           |
| [保存图像数据集](/nodes/05/SaveImageDataSetToFolder.md)<br/><code>SaveImageDataSetToFolder</code>                | 输出落盘 | 4  | —               |
| [保存图像文本数据集](/nodes/05/SaveImageTextDataSetToFolder.md)<br/><code>SaveImageTextDataSetToFolder</code>      | 输出落盘 | 5  | —               |
| [保存SVG](/nodes/05/SaveSVGNode.md)<br/><code>SaveSVGNode</code>                                            | 输出落盘 | 2  | SVG             |
| [网络摄像头捕获](/nodes/05/WebcamCapture.md)<br/><code>WebcamCapture</code>                                      | 图像处理 | 4  | IMAGE           |

### 图像 · 检测与分割

<span class="catpath">`image/detection` · 17 个</span>

| 节点                                                                                                       | 角色   | 参数 | 输出                            |
| -------------------------------------------------------------------------------------------------------- | ---- | -- | ----------------------------- |
| [绘制边界框](/nodes/05/DrawBBoxes.md)<br/><code>DrawBBoxes</code>                                             | 图像处理 | 2  | IMAGE                         |
| [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md)<br/><code>MediaPipeFaceLandmarker</code>         | 包围盒  | 6  | FACE_LANDMARKS / BOUNDING_BOX |
| [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md)<br/><code>MediaPipeFaceMask</code>                      | 遮罩处理 | 2  | MASK                          |
| [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md)<br/><code>MediaPipeFaceMeshVisualize</code> | 图像处理 | 6  | IMAGE                         |
| [RT-DETR 检测](/nodes/05/RTDETR_detect.md)<br/><code>RTDETR_detect</code>                                  | 包围盒  | 5  | BOUNDING_BOX                  |
| [SAM3 检测](/nodes/05/SAM3_Detect.md)<br/><code>SAM3_Detect</code>                                         | 遮罩处理 | 9  | MASK / BOUNDING_BOX           |
| [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)<br/><code>SAM3_TrackPreview</code>                           | 输出落盘 | 4  | —                             |
| [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)<br/><code>SAM3_TrackToMask</code>                         | 遮罩处理 | 2  | MASK                          |
| [SAM3 视频跟踪](/nodes/05/SAM3_VideoTrack.md)<br/><code>SAM3_VideoTrack</code>                               | 功能节点 | 7  | SAM3_TRACK_DATA               |
| [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md)<br/><code>SAM3DBody_FaceExpression</code>   | 功能节点 | 9  | MHR_POSE_DATA                 |
| [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md)<br/><code>SAM3DBody_Loader</code>                      | 功能节点 | 1  | SAM3D_BODY_MODEL              |
| [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md)<br/><code>SAM3DBody_Predict</code>                    | 功能节点 | 7  | MHR_POSE_DATA                 |
| [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md)<br/><code>SAM3DBody_Render</code>                            | 图像处理 | 6  | IMAGE                         |
| [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md)<br/><code>SAM3DBody_Smooth</code>                  | 功能节点 | 5  | MHR_POSE_DATA                 |
| [SDPoseDrawKeypoints](/nodes/05/SDPoseDrawKeypoints.md)<br/><code>SDPoseDrawKeypoints</code>             | 图像处理 | 9  | IMAGE                         |
| [SDPoseFaceBBoxes](/nodes/05/SDPoseFaceBBoxes.md)<br/><code>SDPoseFaceBBoxes</code>                      | 包围盒  | 3  | BOUNDING_BOX                  |
| [SDPoseKeypointExtractor](/nodes/05/SDPoseKeypointExtractor.md)<br/><code>SDPoseKeypointExtractor</code> | 功能节点 | 5  | POSE_KEYPOINT                 |

### 图像 · 几何变换

<span class="catpath">`image/transform` · 14 个</span>

| 节点                                                                                                                 | 角色   | 参数 | 输出                 |
| ------------------------------------------------------------------------------------------------------------------ | ---- | -- | ------------------ |
| [裁剪图像（中心）](/nodes/05/CenterCropImages.md)<br/><code>CenterCropImages</code>                                        | 图像处理 | 3  | IMAGE              |
| [CropByBBoxes](/nodes/05/CropByBBoxes.md)<br/><code>CropByBBoxes</code>                                            | 图像处理 | 6  | IMAGE              |
| [裁剪图像](/nodes/05/ImageCrop.md) ★<br/><code>ImageCrop</code>                                                        | 图像处理 | 5  | IMAGE              |
| [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) ★<br/><code>ImageCropToMask</code>                                         | 图像处理 | 7  | IMAGE              |
| [图像裁剪](/nodes/05/ImageCropV2.md)<br/><code>ImageCropV2</code>                                                      | 图像处理 | 2  | IMAGE              |
| [图像翻转](/nodes/05/ImageFlip.md) ★<br/><code>ImageFlip</code>                                                        | 图像处理 | 2  | IMAGE              |
| [外补画板](/nodes/05/ImagePadForOutpaint.md) ★<br/><code>ImagePadForOutpaint</code>                                    | 图像处理 | 6  | IMAGE / MASK       |
| [图像旋转](/nodes/05/ImageRotate.md) ★<br/><code>ImageRotate</code>                                                    | 图像处理 | 2  | IMAGE              |
| [图像拼接](/nodes/05/ImageStitch.md) ★<br/><code>ImageStitch</code>                                                    | 图像处理 | 6  | IMAGE              |
| [裁剪图像（随机）](/nodes/05/RandomCropImages.md)<br/><code>RandomCropImages</code>                                        | 图像处理 | 4  | IMAGE              |
| [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md)<br/><code>ResizeAndPadImage</code>                                     | 图像处理 | 5  | IMAGE              |
| [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md)<br/><code>ResizeImageMaskNode</code>                                 | 功能节点 | 3  | COMFY_MATCHTYPE_V3 |
| [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)<br/><code>ResizeImagesByLongerEdge</code>                        | 图像处理 | 2  | IMAGE              |
| [Resize Images by Shorter Edge](/nodes/05/ResizeImagesByShorterEdge.md)<br/><code>ResizeImagesByShorterEdge</code> | 图像处理 | 2  | IMAGE              |

### 图像 · 批次

<span class="catpath">`image/batch` · 12 个</span>

| 节点                                                                                         | 角色   | 参数 | 输出             |
| ------------------------------------------------------------------------------------------ | ---- | -- | -------------- |
| [批量图像](/nodes/05/BatchImagesNode.md)<br/><code>BatchImagesNode</code>                      | 图像处理 | 1  | IMAGE          |
| [组合图像批次](/nodes/05/ImageBatch.md) ★<br/><code>ImageBatch</code>                            | 图像处理 | 2  | IMAGE          |
| [图像去重](/nodes/05/ImageDeduplication.md)<br/><code>ImageDeduplication</code>                | 图像处理 | 2  | IMAGE          |
| [从批次获取图像](/nodes/05/ImageFromBatch.md) ★<br/><code>ImageFromBatch</code>                   | 图像处理 | 3  | IMAGE          |
| [图像表格](/nodes/05/ImageGrid.md)<br/><code>ImageGrid</code>                                  | 图像处理 | 5  | IMAGE          |
| [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md)<br/><code>ImageMergeTileList</code>          | 图像处理 | 4  | IMAGE          |
| [融合图像序列](/nodes/05/MergeImageLists.md)<br/><code>MergeImageLists</code>                    | 图像处理 | 1  | IMAGE          |
| [重设图像批次](/nodes/05/RebatchImages.md)<br/><code>RebatchImages</code>                        | 图像处理 | 2  | IMAGE          |
| [复制图像批次](/nodes/05/RepeatImageBatch.md) ★<br/><code>RepeatImageBatch</code>                | 图像处理 | 2  | IMAGE          |
| [打乱图像数据集](/nodes/05/ShuffleDataset.md)<br/><code>ShuffleDataset</code>                     | 图像处理 | 2  | IMAGE          |
| [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md)<br/><code>ShuffleImageTextDataset</code> | 图像处理 | 3  | IMAGE / STRING |
| [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)<br/><code>SplitImageToTileList</code>      | 图像处理 | 4  | IMAGE          |

### 图像 · 几何估计

<span class="catpath">`image/geometry estimation` · 9 个</span>

| 节点                                                                                           | 角色    | 参数 | 输出            |
| -------------------------------------------------------------------------------------------- | ----- | -- | ------------- |
| [将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md)<br/><code>DA3GeometryToMesh</code>            | 3D 网格 | 7  | MESH          |
| [运行 Depth Anything 3](/nodes/05/DA3Inference.md)<br/><code>DA3Inference</code>               | 功能节点  | 5  | DA3_GEOMETRY  |
| [渲染 Depth Anything 3](/nodes/05/DA3Render.md)<br/><code>DA3Render</code>                     | 图像处理  | 2  | IMAGE         |
| [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md)<br/><code>MarigoldV2PostProcess</code> | 图像处理  | 2  | IMAGE         |
| [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md)<br/><code>MoGeGeometryToFOV</code>         | 数值读取  | 3  | FLOAT / FLOAT |
| [MoGe 推理](/nodes/05/MoGeInference.md)<br/><code>MoGeInference</code>                         | 功能节点  | 8  | MOGE_GEOMETRY |
| [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md)<br/><code>MoGePanoramaInference</code>       | 功能节点  | 7  | MOGE_GEOMETRY |
| [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md)<br/><code>MoGePointMapToMesh</code>          | 3D 网格 | 5  | MESH          |
| [MoGe 渲染](/nodes/05/MoGeRender.md)<br/><code>MoGeRender</code>                               | 图像处理  | 2  | IMAGE         |

### 图像 · 滤镜

<span class="catpath">`image/filters` · 8 个</span>

| 节点                                                                           | 角色   | 参数 | 输出    |
| ---------------------------------------------------------------------------- | ---- | -- | ----- |
| [Canny边缘检测](/nodes/05/Canny.md) ★<br/><code>Canny</code>                     | 图像处理 | 3  | IMAGE |
| [ColorTransfer](/nodes/05/ColorTransfer.md) ★<br/><code>ColorTransfer</code> | 图像处理 | 5  | IMAGE |
| [图像添加噪声](/nodes/05/ImageAddNoise.md) ★<br/><code>ImageAddNoise</code>        | 图像处理 | 3  | IMAGE |
| [混合图像](/nodes/05/ImageBlend.md) ★<br/><code>ImageBlend</code>                | 图像处理 | 4  | IMAGE |
| [模糊图像](/nodes/05/ImageBlur.md) ★<br/><code>ImageBlur</code>                  | 图像处理 | 3  | IMAGE |
| [量化图像](/nodes/05/ImageQuantize.md) ★<br/><code>ImageQuantize</code>          | 图像处理 | 3  | IMAGE |
| [锐化图像](/nodes/05/ImageSharpen.md) ★<br/><code>ImageSharpen</code>            | 图像处理 | 4  | IMAGE |
| [图像形态学](/nodes/05/Morphology.md) ★<br/><code>Morphology</code>               | 图像处理 | 3  | IMAGE |

### 图像 · 色彩空间

<span class="catpath">`image/color` · 6 个</span>

| 节点                                                                        | 角色   | 参数 | 输出                    |
| ------------------------------------------------------------------------- | ---- | -- | --------------------- |
| [转换图像色彩空间](/nodes/05/ImageColorSpace.md)<br/><code>ImageColorSpace</code> | 图像处理 | 3  | IMAGE                 |
| [反转图像](/nodes/05/ImageInvert.md) ★<br/><code>ImageInvert</code>           | 图像处理 | 1  | IMAGE                 |
| [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md)<br/><code>ImageRGBToYUV</code>    | 图像处理 | 1  | IMAGE / IMAGE / IMAGE |
| [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md)<br/><code>ImageSDRToHDR</code> | 图像处理 | 2  | IMAGE                 |
| [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md)<br/><code>ImageYUVToRGB</code>    | 图像处理 | 3  | IMAGE                 |
| [规格化图像](/nodes/05/NormalizeImages.md)<br/><code>NormalizeImages</code>    | 图像处理 | 3  | IMAGE                 |

### 图像 · 缩放

<span class="catpath">`image/upscaling` · 5 个</span>

| 节点                                                                                           | 角色   | 参数 | 输出    |
| -------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [缩放图像](/nodes/05/ImageScale.md) ★<br/><code>ImageScale</code>                                | 图像处理 | 5  | IMAGE |
| [缩放图像（比例）](/nodes/05/ImageScaleBy.md) ★<br/><code>ImageScaleBy</code>                        | 图像处理 | 3  | IMAGE |
| [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)<br/><code>ImageScaleToMaxDimension</code> | 图像处理 | 3  | IMAGE |
| [缩放图像（像素）](/nodes/05/ImageScaleToTotalPixels.md) ★<br/><code>ImageScaleToTotalPixels</code>  | 图像处理 | 4  | IMAGE |
| [使用模型放大图像](/nodes/05/ImageUpscaleWithModel.md) ★<br/><code>ImageUpscaleWithModel</code>      | 图像处理 | 2  | IMAGE |

### 图像 · 色彩调整

<span class="catpath">`image/adjustments` · 2 个</span>

| 节点                                                                      | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------------- | ---- | -- | ----- |
| [调整亮度](/nodes/05/AdjustBrightness.md)<br/><code>AdjustBrightness</code> | 图像处理 | 2  | IMAGE |
| [调整对比度](/nodes/05/AdjustContrast.md)<br/><code>AdjustContrast</code>    | 图像处理 | 2  | IMAGE |

### 图像 · 去背景

<span class="catpath">`image/background removal` · 1 个</span>

| 节点                                                                      | 角色   | 参数 | 输出   |
| ----------------------------------------------------------------------- | ---- | -- | ---- |
| [移除背景](/nodes/05/RemoveBackground.md)<br/><code>RemoveBackground</code> | 遮罩处理 | 2  | MASK |

### 图像 · 后处理

<span class="catpath">`image/post-processors` · 1 个</span>

| 节点                                                                                          | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [后处理 SeedVR2 输出](/nodes/05/SeedVR2PostProcessing.md)<br/><code>SeedVR2PostProcessing</code> | 图像处理 | 3  | IMAGE |

### 图像 · 预处理

<span class="catpath">`image/pre-processors` · 1 个</span>

| 节点                                                                                  | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------------------------- | ---- | -- | ----- |
| [预处理 SeedVR2 输入](/nodes/05/SeedVR2Preprocess.md)<br/><code>SeedVR2Preprocess</code> | 图像处理 | 1  | IMAGE |

### 图像 · 着色器

<span class="catpath">`image/shader` · 1 个</span>

| 节点                                                              | 角色   | 参数 | 输出                            |
| --------------------------------------------------------------- | ---- | -- | ----------------------------- |
| [GLSL 着色器](/nodes/05/GLSLShader.md)<br/><code>GLSLShader</code> | 图像处理 | 7  | IMAGE / IMAGE / IMAGE / IMAGE |
