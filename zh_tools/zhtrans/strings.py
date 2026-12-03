"""Chrome strings: navbar labels, page titles, footnote tooltips.

Prose units cover the body text.  Everything else that is visible English
lives here:

* page chrome (nav bar, footer, "next"/"previous" labels, jeri captions)
* footnote tooltips, which are HTML attributes rather than text nodes

Both are extracted by `extract` as `@@S<k>@@` placeholders whose payload is
the English string; this module supplies the Chinese for each key. Footnote
lookup tolerates source line wrapping while still matching the text and markup.
"""

from . import marking

CHROME = {
    # site chrome
    "Search": "搜索",
    "Search the book": "搜索本书",
    "Physically Based Rendering:": "Physically Based Rendering：",
    "Physically Based Rendering: From Theory To Implementation":
        "Physically Based Rendering: From Theory To Implementation",
    "Matt Pharr, Wenzel Jakob, and Greg Humphreys.":
        "Matt Pharr、Wenzel Jakob、Greg Humphreys 著。",
    "Purchase a printed copy:": "购买纸质版：",
    "Next:": "下一页：",

    # chapter and section titles, as they appear in nav links
    "Preface": "前言",
    "Introduction": "1 引言",
    "Monte Carlo Integration": "蒙特卡洛积分",
    "Monte Carlo: Basics": "蒙特卡洛：基础",
    "Improving Efficiency": "提高效率",
    "Sampling Using the Inversion Method": "使用逆变换法采样",
    "Transforming between Distributions": "分布之间的变换",
    "Further Reading": "延伸阅读",
    "Exercises": "习题",
    "Literate Programming": "文学式编程",
    "Photorealistic Rendering and the Ray-Tracing Algorithm":
        "照片级真实感渲染与光线追踪算法",
    "pbrt: System Overview": "pbrt：系统概述",
    "How to Proceed through This Book": "如何阅读本书",
    "Using and Understanding the Code": "使用与理解代码",
    "A Brief History of Physically Based Rendering": "基于物理的渲染简史",

    # breadcrumbs ("Monte Carlo Integration / Exercises") and prev/next labels
    "Preface / Further Reading": "前言 / 延伸阅读",
    "Introduction / Literate Programming": "引言 / 文学式编程",
    "Introduction / Photorealistic Rendering and the Ray-Tracing Algorithm":
        "引言 / 照片级真实感渲染与光线追踪算法",
    "Introduction / pbrt: System Overview": "引言 / pbrt：系统概述",
    "Introduction / How to Proceed through This Book": "引言 / 如何阅读本书",
    "Introduction / Using and Understanding the Code": "引言 / 使用与理解代码",
    "Introduction / A Brief History of Physically Based Rendering":
        "引言 / 基于物理的渲染简史",
    "Introduction / Further Reading": "引言 / 延伸阅读",
    "Introduction / Exercises": "引言 / 习题",
    "Monte Carlo Integration / Monte Carlo: Basics": "蒙特卡洛积分 / 蒙特卡洛：基础",
    "Monte Carlo Integration / Improving Efficiency": "蒙特卡洛积分 / 提高效率",
    "Monte Carlo Integration / Sampling Using the Inversion Method":
        "蒙特卡洛积分 / 使用逆变换法采样",
    "Monte Carlo Integration / Transforming between Distributions":
        "蒙特卡洛积分 / 分布之间的变换",
    "Monte Carlo Integration / Further Reading": "蒙特卡洛积分 / 延伸阅读",
    "Monte Carlo Integration / Exercises": "蒙特卡洛积分 / 习题",

    "(Previous: Preface)": "（上一页：前言）",
    "(Previous: Introduction)": "（上一页：引言）",
    "(Previous: Literate Programming)": "（上一页：文学式编程）",
    "(Previous: Photorealistic Rendering and the Ray-Tracing Algorithm)":
        "（上一页：照片级真实感渲染与光线追踪算法）",
    "(Previous: pbrt: System Overview)": "（上一页：pbrt：系统概述）",
    "(Previous: How to Proceed through This Book)": "（上一页：如何阅读本书）",
    "(Previous: Using and Understanding the Code)": "（上一页：使用与理解代码）",
    "(Previous: A Brief History of Physically Based Rendering)":
        "（上一页：基于物理的渲染简史）",
    "(Previous: Monte Carlo Integration)": "（上一页：蒙特卡洛积分）",
    "(Previous: Monte Carlo: Basics)": "（上一页：蒙特卡洛：基础）",
    "(Previous: Improving Efficiency)": "（上一页：提高效率）",
    "(Previous: Sampling Using the Inversion Method)": "（上一页：使用逆变换法采样）",
    "(Previous: Transforming between Distributions)": "（上一页：分布之间的变换）",
    "(Previous: Further Reading)": "（上一页：延伸阅读）",
    "(Previous: Exercises)": "（上一页：习题）",

    # chapter 3
    "Geometry and Transformations": "3 几何与变换",
    "Coordinate Systems": "坐标系",
    "n-Tuple Base Classes": "n 元组基类",
    "Vectors": "向量",
    "Points": "点",
    "Normals": "法线",
    "Rays": "光线",
    "Bounding Boxes": "包围盒",
    "Spherical Geometry": "球面几何",
    "Transformations": "变换",
    "Applying Transformations": "应用变换",
    "Interactions": "交互",
    "Geometry and Transformations / Coordinate Systems": "几何与变换 / 坐标系",
    "Geometry and Transformations / n-Tuple Base Classes": "几何与变换 / n 元组基类",
    "Geometry and Transformations / Vectors": "几何与变换 / 向量",
    "Geometry and Transformations / Points": "几何与变换 / 点",
    "Geometry and Transformations / Normals": "几何与变换 / 法线",
    "Geometry and Transformations / Rays": "几何与变换 / 光线",
    "Geometry and Transformations / Bounding Boxes": "几何与变换 / 包围盒",
    "Geometry and Transformations / Spherical Geometry": "几何与变换 / 球面几何",
    "Geometry and Transformations / Transformations": "几何与变换 / 变换",
    "Geometry and Transformations / Applying Transformations": "几何与变换 / 应用变换",
    "Geometry and Transformations / Interactions": "几何与变换 / 交互",
    "Geometry and Transformations / Further Reading": "几何与变换 / 延伸阅读",
    "Geometry and Transformations / Exercises": "几何与变换 / 习题",
    "(Previous: Geometry and Transformations)": "（上一页：几何与变换）",
    "(Previous: Coordinate Systems)": "（上一页：坐标系）",
    "(Previous: n-Tuple Base Classes)": "（上一页：n 元组基类）",
    "(Previous: Vectors)": "（上一页：向量）",
    "(Previous: Points)": "（上一页：点）",
    "(Previous: Normals)": "（上一页：法线）",
    "(Previous: Rays)": "（上一页：光线）",
    "(Previous: Bounding Boxes)": "（上一页：包围盒）",
    "(Previous: Spherical Geometry)": "（上一页：球面几何）",
    "(Previous: Transformations)": "（上一页：变换）",
    "(Previous: Applying Transformations)": "（上一页：应用变换）",
    "(Previous: Interactions)": "（上一页：交互）",

    # chapter 4
    "Radiometry, Spectra, and Color": "辐射度量学、光谱与颜色",
    "Radiometry": "辐射度量学",
    "Working with Radiometric Integrals": "辐射度量积分的计算",
    "Surface Reflection": "表面反射",
    "Light Emission": "光的发射",
    "Representing Spectral Distributions": "表示光谱分布",
    "Color": "颜色",
    "Radiometry, Spectra, and Color / Radiometry": "辐射度量学、光谱与颜色 / 辐射度量学",
    "Radiometry, Spectra, and Color / Working with Radiometric Integrals":
        "辐射度量学、光谱与颜色 / 辐射度量积分的计算",
    "Radiometry, Spectra, and Color / Surface Reflection": "辐射度量学、光谱与颜色 / 表面反射",
    "Radiometry, Spectra, and Color / Light Emission": "辐射度量学、光谱与颜色 / 光的发射",
    "Radiometry, Spectra, and Color / Representing Spectral Distributions":
        "辐射度量学、光谱与颜色 / 表示光谱分布",
    "Radiometry, Spectra, and Color / Color": "辐射度量学、光谱与颜色 / 颜色",
    "Radiometry, Spectra, and Color / Further Reading": "辐射度量学、光谱与颜色 / 延伸阅读",
    "Radiometry, Spectra, and Color / Exercises": "辐射度量学、光谱与颜色 / 习题",
    "(Previous: Radiometry, Spectra, and Color)": "（上一页：辐射度量学、光谱与颜色）",
    "(Previous: Radiometry)": "（上一页：辐射度量学）",
    "(Previous: Working with Radiometric Integrals)": "（上一页：辐射度量积分的计算）",
    "(Previous: Surface Reflection)": "（上一页：表面反射）",
    "(Previous: Light Emission)": "（上一页：光的发射）",
    "(Previous: Representing Spectral Distributions)": "（上一页：表示光谱分布）",
    "(Previous: Color)": "（上一页：颜色）",

    # chapter 5
    "Cameras and Film": "相机与胶片",
    "Camera Interface": "相机接口",
    "Projective Camera Models": "投影相机模型",
    "Spherical Camera": "球面相机",
    "Film and Imaging": "胶片与成像",
    "Cameras and Film / Camera Interface": "相机与胶片 / 相机接口",
    "Cameras and Film / Projective Camera Models": "相机与胶片 / 投影相机模型",
    "Cameras and Film / Spherical Camera": "相机与胶片 / 球面相机",
    "Cameras and Film / Film and Imaging": "相机与胶片 / 胶片与成像",
    "Cameras and Film / Further Reading": "相机与胶片 / 延伸阅读",
    "Cameras and Film / Exercises": "相机与胶片 / 习题",
    "(Previous: Cameras and Film)": "（上一页：相机与胶片）",
    "(Previous: Camera Interface)": "（上一页：相机接口）",
    "(Previous: Projective Camera Models)": "（上一页：投影相机模型）",
    "(Previous: Spherical Camera)": "（上一页：球面相机）",
    "(Previous: Film and Imaging)": "（上一页：胶片与成像）",
    "(a)_Original4": "不同坐标系的图像对比",
    "(a) Original": "(a) 原始图像",
    "(b) Translated, world space": "(b) 平移后，世界空间",
    "(c) Translated, camera-world space": "(c) 平移后，相机世界空间",
    "(a)_Orthographic5": "正交与透视投影对比",
    "(a) Orthographic": "(a) 正交",
    "(b) Perspective": "(b) 透视",
    "(a)_No_defocus6": "不同光圈下的离焦效果",
    "(a) No defocus": "(a) 无离焦",
    "(b) Small lens aperture": "(b) 小光圈",
    "(c) Large lens aperture": "(c) 大光圈",
    "(a)_Equirectangular_Mapping9": "球面映射对比",
    "(a) Equirectangular Mapping": "(a) 等距圆柱映射",
    "(b) Equal Area Mapping": "(b) 等面积映射",
    "(a)_CIE_193110": "不同传感器响应对比",
    "(a) CIE 1931": "(a) CIE 1931",
    "(b) Canon EOS 5D": "(b) Canon EOS 5D",
    "(a)_Scene_With_Yellow_Illuminant11": "白平衡对比",
    "(a) Scene With Yellow Illuminant": "(a) 黄色照明下的场景",
    "(b) Whitebalanced Image": "(b) 校正白平衡后的图像",
    "(a)_Uniform_sampling12": "波长采样对比",
    "(a) Uniform sampling": "(a) 均匀采样",
    "(b) Importance sampling": "(b) 重要性采样",
    "(a)_Normal_rendering13": "样本截断对比",
    "(a) Normal rendering": "(a) 常规渲染",
    "(b) With clamping": "(b) 对样本值截断",

    # chapter 6
    "Shapes": "形状",
    "Basic Shape Interface": "基本形状接口",
    "Spheres": "球面",
    "Cylinders": "圆柱面",
    "Disks": "圆盘",
    "Triangle Meshes": "三角网格",
    "Bilinear Patches": "双线性曲面片",
    "Curves": "曲线",
    "Managing Rounding Error": "处理舍入误差",
    "Shapes / Basic Shape Interface": "形状 / 基本形状接口",
    "Shapes / Spheres": "形状 / 球面",
    "Shapes / Cylinders": "形状 / 圆柱面",
    "Shapes / Disks": "形状 / 圆盘",
    "Shapes / Triangle Meshes": "形状 / 三角网格",
    "Shapes / Bilinear Patches": "形状 / 双线性曲面片",
    "Shapes / Curves": "形状 / 曲线",
    "Shapes / Managing Rounding Error": "形状 / 处理舍入误差",
    "Shapes / Further Reading": "形状 / 延伸阅读",
    "Shapes / Exercises": "形状 / 习题",
    "(Previous: Shapes)": "（上一页：形状）",
    "(Previous: Basic Shape Interface)": "（上一页：基本形状接口）",
    "(Previous: Spheres)": "（上一页：球面）",
    "(Previous: Cylinders)": "（上一页：圆柱面）",
    "(Previous: Disks)": "（上一页：圆盘）",
    "(Previous: Triangle Meshes)": "（上一页：三角网格）",
    "(Previous: Bilinear Patches)": "（上一页：双线性曲面片）",
    "(Previous: Curves)": "（上一页：曲线）",
    "(Previous: Managing Rounding Error)": "（上一页：处理舍入误差）",
    "This section contains advanced content and may be skipped on a first reading.":
        "本节包含进阶内容，初读时可以跳过。",
    "(a)_Uniform_Sampling15": "曲面片采样方式对比",
    "(a) Uniform Sampling": "(a) 均匀采样",
    "(b) Importance Sampling": "(b) 重要性采样",
    "(a)_Traditional_discriminant17": "判别式计算方法对比",
    "(a) Traditional discriminant": "(a) 常规判别式",
    "(b) More accurate discriminant": "(b) 更精确的判别式",

    # chapter 7
    "Primitives and Intersection Acceleration": "图元与求交加速",
    "Primitive Interface and Geometric Primitives": "图元接口与几何图元",
    "Aggregates": "聚合体",
    "Bounding Volume Hierarchies": "包围体层次结构",
    "Primitives and Intersection Acceleration / Primitive Interface and Geometric Primitives":
        "图元与求交加速 / 图元接口与几何图元",
    "Primitives and Intersection Acceleration / Aggregates": "图元与求交加速 / 聚合体",
    "Primitives and Intersection Acceleration / Bounding Volume Hierarchies":
        "图元与求交加速 / 包围体层次结构",
    "Primitives and Intersection Acceleration / Further Reading": "图元与求交加速 / 延伸阅读",
    "Primitives and Intersection Acceleration / Exercises": "图元与求交加速 / 习题",
    "(Previous: Primitives and Intersection Acceleration)": "（上一页：图元与求交加速）",
    "(Previous: Primitive Interface and Geometric Primitives)": "（上一页：图元接口与几何图元）",
    "(Previous: Aggregates)": "（上一页：聚合体）",
    "(Previous: Bounding Volume Hierarchies)": "（上一页：包围体层次结构）",

    # chapter 8
    "Sampling and Reconstruction": "采样与重建",
    "Sampling Theory": "采样理论",
    "Sampling and Integration": "采样与积分",
    "Sampling Interface": "采样接口",
    "Independent Sampler": "独立采样器",
    "Stratified Sampler": "分层采样器",
    "Halton Sampler": "Halton 采样器",
    "Sobol&rsquo; Samplers": "Sobol 采样器",
    "Image Reconstruction": "图像重建",
    "(a)_Box_filter24": "重建滤波器对比",
    "(a) Box filter": "(a) 盒式滤波器",
    "(b) Gaussian": "(b) Gaussian 滤波器",
    "(c) Mitchell-Netravali": "(c) Mitchell–Netravali 滤波器",
    "(a)_Poor_sampling19": "采样方式对比",
    "(a) Poor sampling": "(a) 较差的采样",
    "(b) Better sampling": "(b) 较好的采样",
    "(a)_PaddedSobolSampler22": "两种 Sobol 采样器对比",
    "(a) PaddedSobolSampler": "(a) PaddedSobolSampler",
    "(b) ZSobolSampler": "(b) ZSobolSampler",
    "(a)_Stratified_Sampler23": "各采样器渲染结果对比",
    "(a) Stratified Sampler": "(a) 分层采样器",
    "(b) Halton Sampler": "(b) Halton 采样器",
    "(c) Padded Sobol Sampler": "(c) 填充式 Sobol 采样器",
    "(d) Sobol Sampler": "(d) Sobol 采样器",
    "(e) ZSobol Sampler": "(e) ZSobol 采样器",
    "(a)_Reference20": "独立采样与分层采样对比",
    "(a) Reference": "(a) 参考图像",
    "(b) Independent sampling": "(b) 独立采样",
    "(c) Stratified sampling": "(c) 分层采样",
    "(a)_Reference21": "均匀样本与抖动样本对比",
    "(b) 1 Uniform sample": "(b) 1 个均匀样本",
    "(c) 1 Jittered sample": "(c) 1 个抖动样本",
    "(d) 4 Jittered samples": "(d) 4 个抖动样本",

    # links into chapters that are not translated yet
    "Reflection Models": "反射模型",
    "BSDF Representation": "BSDF 表示",
    "Diffuse Reflection": "漫反射",
    "Specular Reflection and Transmission": "镜面反射与透射",
    "Conductor BRDF": "导体 BRDF",
    "Dielectric BSDF": "电介质 BSDF",
    "Roughness Using Microfacet Theory": "用微表面理论描述粗糙度",
    "Rough Dielectric BSDF": "粗糙电介质 BSDF",
    "Measured BSDFs": "实测 BSDF",
    "Scattering from Hair": "毛发散射",
    "Textures and Materials": "纹理与材质",
    "Texture Sampling and Antialiasing": "纹理采样与抗锯齿",
    "Texture Coordinate Generation": "生成纹理坐标",
    "Texture Interface and Basic Textures": "纹理接口与基本纹理",
    "Image Texture": "图像纹理",
    "Material Interface and Implementations": "材质接口与实现",
    "Volume Scattering": "体积散射",
    "Volume Scattering Processes": "体积散射过程",
    "Transmittance": "透射率",
    "Phase Functions": "相函数",
    "Media": "介质",
    "Light Sources": "光源",
    "Light Interface": "光源接口",
    "Point Lights": "点光源",
    "Distant Lights": "远距离光源",
    "Area Lights": "面光源",
    "Infinite Area Lights": "无限面光源",
    "Light Sampling": "光源采样",
    "Light Transport I: Surface Reflection": "光传输 I：表面反射",
    "The Light Transport Equation": "光传输方程",
    "Path Tracing": "路径追踪",
    "A Simple Path Tracer": "简单路径追踪器",
    "A Better Path Tracer": "改进的路径追踪器",
    "Light Transport II: Volume Rendering": "光传输 II：体积渲染",
    "The Equation of Transfer": "传输方程",
    "Volume Scattering Integrators": "体积散射积分器",
    "Scattering from Layered Materials": "分层材质的散射",
    "Wavefront Rendering on GPUs": "GPU 上的波前渲染",
    "Mapping Path Tracing to the GPU": "将路径追踪映射到 GPU",
    "Implementation Foundations": "实现基础",
    "Path Tracer Implementation": "路径追踪器的实现",
    "Retrospective and the Future": "回顾与展望",
    "pbrt over the Years": "pbrt 的演进",
    "Design Alternatives": "其他设计方案",
    "Emerging Topics": "新兴课题",
    "The Future": "未来",
    "Conclusion": "结语",
    "Sampling Algorithms": "采样算法",
    "The Alias Method": "别名法",
    "Reservoir Sampling": "蓄水池采样",
    "The Rejection Method": "拒绝采样法",
    "Sampling 1D Functions": "一维函数采样",
    "Sampling Multidimensional Functions": "多维函数采样",
    "Utilities": "实用工具",
    "System Startup, Cleanup, and Options": "系统启动、清理与选项",
    "Mathematical Infrastructure": "数学基础设施",
    "User Interaction": "用户交互",
    "Containers and Memory Management": "容器与内存管理",
    "Images": "图像",
    "Parallelism": "并行计算",
    "Statistics": "统计",
    "Processing the Scene Description": "处理场景描述",
    "Tokenizing and Parsing": "词法分析与语法解析",
    "Managing the Scene Description": "管理场景描述",
    "BasicScene and Final Object Creation": "BasicScene 与最终对象的创建",
    "Adding New Object Implementations": "添加新的对象实现",
    "References": "参考文献",
    "(a)_pbrt-v1_reference60": "pbrt-v1 与 pbrt-v4 渲染结果对比",
    "(a) pbrt-v1 reference": "（a）pbrt-v1 参考图像",
    "(b) pbrt-v1": "（b）pbrt-v1",
    "(c) pbrt-v4 reference": "（c）pbrt-v4 参考图像",
    "(d) pbrt-v4": "（d）pbrt-v4",
    "(a)_32_spp61": "带辅助缓冲的图像去噪",
    "(a) 32 spp": "（a）每像素 32 个样本",
    "(b) Surface albedo": "（b）表面反照率",
    "(c) Surface normal": "（c）表面法线",
    "(d) Denoised": "（d）去噪结果",
    "(a)_Without_spectral_MIS59": "光谱多重重要性采样对比",
    "(a) Without spectral MIS": "（a）未使用光谱 MIS",
    "(b) With spectral MIS": "（b）使用光谱 MIS",
    "(a)_8192_samples_per_pixel55": "两种采样率下的路径追踪结果",
    "(a) 8192 samples per pixel": "（a）每像素 8192 个样本",
    "(b) 8 samples per pixel": "（b）每像素 8 个样本",
    "(a)_RandomWalkIntegrator56": "随机游走积分器与简单路径追踪器对比",
    "(b) SimplePathIntegrator": "（b）SimplePathIntegrator",
    "(a)_SimplePathIntegrator57": "简单路径追踪器与改进版本对比",
    "(a) SimplePathIntegrator": "（a）SimplePathIntegrator",
    "(a)_Increasing_roughness_everywhere58": "不同路径正则化策略的效果",
    "(a) Increasing roughness everywhere": "（a）始终增加粗糙度",
    "(b) Increasing roughness after scattering": "（b）在散射后增加粗糙度",
    "(a)_Small_disk46": "圆盘光源大小对阴影的影响",
    "(a) Small disk": "（a）小圆盘",
    "(b) Large disk": "（b）大圆盘",
    "(a)_Area_lights47": "面光源与两种天光照明对比",
    "(a) Area lights": "（a）面光源",
    "(b) Midday skylight": "（b）正午天光",
    "(c) Sunset": "（c）日落",
    "(a)_Midday48": "正午与日落天光对比",
    "(a) Midday": "（a）正午",
    "(b) Sunset": "（b）日落",
    "(a)_Uniform_sampling49": "无限面光源采样方法对比",
    "(c) Compensated importance sampling": "（c）补偿式重要性采样",
    "(a)_No_portal_sampling50": "门户采样效果对比",
    "(a) No portal sampling": "（a）未使用门户采样",
    "(b) Portal sampling": "（b）使用门户采样",
    "(a)_Uniform_sampling51": "均匀采样与按功率采样对比",
    "(b) Sampling by power": "（b）按功率采样",
    "(a)_Incorrect_Bounds52": "光源包围信息的准确性对比",
    "(a) Incorrect Bounds": "（a）不正确的包围信息",
    "(b) Accurate bounds": "（b）准确的包围信息",
    "(a)_PowerLightSampler53": "功率光源采样与 BVH 光源采样对比",
    "(a)_PowerLightSampler54": "功率光源采样与 BVH 光源采样对比",
    "(a) PowerLightSampler": "（a）PowerLightSampler",
    "(b) BVHLightSampler": "（b）BVHLightSampler",
    "(a)_With_ray_differentials35": "光线微分对纹理抗锯齿的影响",
    "(a) With ray differentials": "（a）使用光线微分",
    "(b) Without ray differentials": "（b）未使用光线微分",
    "(a)_With_textures36": "有无图像纹理对比",
    "(a) With textures": "（a）有纹理",
    "(b) Without textures": "（b）无纹理",
    "(a)_1_sample_per_pixel37": "混合材质的采样数对比",
    "(a) 1 sample per pixel": "（a）每像素 1 个样本",
    "(b) 128 samples per pixel": "（b）每像素 128 个样本",
    "(a)_Without_bump_mapping38": "凹凸贴图效果对比",
    "(a) Without bump mapping": "（a）未使用凹凸贴图",
    "(b) With bump mapping": "（b）使用凹凸贴图",
    "(a)_Uniform_hemisphere25": "Lambert BSDF 半球采样方法对比",
    "(a) Uniform hemisphere": "（a）均匀半球采样",
    "(b) Cosine hemisphere": "（b）余弦加权半球采样",
    "(a)_Specular_reflection26": "镜面反射与透射对比",
    "(a) Specular reflection": "（a）镜面反射",
    "(b) Specular transmission": "（b）镜面透射",
    "(a)_Constant_IOR27": "折射率的波长依赖性对比",
    "(a) Constant IOR": "（a）恒定折射率",
    "(b) Wavelength-dependent IOR": "（b）与波长有关的折射率",
    "(a)_Equal_probability28": "电介质 BSDF 采样方法对比",
    "(a) Equal probability": "（a）等概率采样",
    "(b) Sampling using Fresnel": "（b）按 Fresnel 项采样",
    "(a)_Sampling_the_full_distribution29": "微面元法线分布采样对比",
    "(a) Sampling the full distribution": "（a）按完整分布采样",
    "(b) Sampling the visible distribution": "（b）按可见分布采样",
    "(a)_Microfacet_reflection30": "粗糙电介质的反射与透射对比",
    "(a) Microfacet reflection": "（a）微面元反射",
    "(b) Microfacet transmission": "（b）微面元透射",
    "(a)_Coated_diffuse31": "覆层漫反射与毛发 BSDF 对比",
    "(a) Coated diffuse": "（a）覆层漫反射",
    "(b) Hair BSDF": "（b）毛发 BSDF",
    "(a)_Low_roughness32": "毛发粗糙度对比",
    "(a) Low roughness": "（a）低粗糙度",
    "(b) Medium roughness": "（b）中等粗糙度",
    "(c) High roughness": "（c）高粗糙度",
    "(a)_High_absorption33": "毛发吸收强度对比",
    "(a) High absorption": "（a）高吸收",
    "(b) Moderate absorption": "（b）中等吸收",
    "(c) Low absorption": "（c）低吸收",
    "(a)_3_bounces34": "毛发渲染的反弹次数对比",
    "(a) 3 bounces": "（a）3 次反弹",
    "(b) 50 bounces": "（b）50 次反弹",

    # jeri figure captions
    "(a) Independent": "(a) 独立采样",
    "(b) Stratified": "(b) 分层采样",
    "(a)_Independent3": "(a)_独立采样3",
    "(a) Whitted ray tracing": "(a) Whitted 光线追踪",
    "(b) Stochastic progressive photon mapping": "(b) 随机渐进式光子映射",
    "(a)_Whitted_ray_tracing0": "(a)_Whitted_光线追踪0",
    "(a) RandomWalkIntegrator": "(a) RandomWalkIntegrator",
    "(b) PathIntegrator": "(b) PathIntegrator",
    "(a)_RandomWalkIntegrator2": "(a)_RandomWalkIntegrator2",
    "This image is interactive. Click and drag to pan and use the "
    "mouse-wheel to zoom. After clicking on the image to select it, type '?' "
    "to see a summary of keyboard controls.":
        "此图像可交互。按住鼠标拖动可平移，滚动滚轮可缩放。单击图像将其选中后，"
        "按 '?' 键可查看键盘操作说明。",
}

# Footnote tooltips.  Keep the markup inside these strings byte-identical to
# the source (only the prose around it is translated): the tooltip is
# rendered as HTML by Bootstrap.
FOOTNOTES = {
    "See the <em>pbrt.org</em> website for more information about the text file format "
    "used to describe <tt>pbrt</tt> scenes.":
        "关于 <tt>pbrt</tt> 场景描述所用文本文件格式的更多信息，见 <em>pbrt.org</em> 网站。",
    "Newton&rsquo;s method can exhibit oscillatory or divergent behavior and is only guaranteed to "
    "converge when started sufficiently close to the solution. In practice, it is usually hard to "
    "provide such a guarantee; hence we prefer the unconditionally safe combination with bisection search.":
        "Newton 法可能发生振荡或发散，只有初始点足够接近解时才能保证收敛。实践中通常难以保证这一点，"
        "因此这里将 Newton 法与二分搜索结合，确保求根过程始终保持在括住根的区间内。",
    "For those already familiar with Unicode, we admit that our use of the word &ldquo;character&rdquo; "
    "in this section is informal; Unicode differentiates between <em>abstract characters</em>, "
    "<em>coded characters</em>, and <em>user-perceived characters</em>, each with distinct definitions, "
    "and none of them the same as a <em>glyph</em>, which is a shape defined by a font for display. "
    "We will generally equate code points with characters here, with the caveat that this equivalence is not always so.":
        "对熟悉 Unicode 的读者而言，本节使用「字符」一词并不严谨。Unicode 区分<em>抽象字符</em>、"
        "<em>编码字符</em>与<em>用户感知字符</em>，它们各有定义，也不同于<em>字形</em>，"
        "后者是字体为显示所定义的形状。这里通常把码点当作字符，但两者并不总是等同。",
    "Thomas M&uuml;ller&rsquo;s <tt>tev</tt> image viewer, available from <em>https://github.com/Tom94/tev</em>, "
    "supports this protocol.":
        "Thomas M&uuml;ller 的 <tt>tev</tt> 图像查看器支持这一协议，"
        "可从 <em>https://github.com/Tom94/tev</em> 下载。",
    "Our <tt>TaggedPointer</tt> implementation is derived from <tt>DiscriminatedPtr</tt> in Facebook&rsquo;s "
    "open source <em>folly</em> library.":
        "我们的 <tt>TaggedPointer</tt> 实现源自 Facebook 开源库 <em>folly</em> 中的 <tt>DiscriminatedPtr</tt>。",
    "About the <tt>decltype(auto)</tt> specifying <tt>Dispatch()</tt>&rsquo;s return type: this syntax is "
    "unfortunately necessary in C++ for <em>perfect forwarding</em>, which ensures that reference types "
    "are returned as references and not converted to their underlying value type if a plain <tt>auto</tt> was used.":
        "<tt>Dispatch()</tt> 的返回类型写作 <tt>decltype(auto)</tt>，是因为 C++ 用这一语法实现<em>完美转发</em>，"
        "以保留引用类型。若仅使用 <tt>auto</tt>，引用就会按其底层值类型返回。",
    "<tt>pbrt</tt>&rsquo;s PNG support is provided by Lode Vandevenne&rsquo;s <em>lodepng</em> library, "
    "PFM support is thanks to code from Jiawen Chen, and JPG, TGA, BMP, GIF, and HDR are thanks to Sean "
    "Barrett&rsquo;s <em>stb_image.h</em> library.":
        "<tt>pbrt</tt> 通过 Lode Vandevenne 的 <em>lodepng</em> 库支持 PNG，通过 Jiawen Chen 的代码支持 PFM，"
        "并通过 Sean Barrett 的 <em>stb_image.h</em> 库支持 JPG、TGA、BMP、GIF 和 HDR。",
    "More generally, C++ defines such uncoordinated access to be &ldquo;undefined behavior,&rdquo; "
    "which in turn means that what happens in subsequent program execution is completely undefined.":
        "更一般地说，C++ 把这种未经协调的访问定义为「未定义行为」，此后程序如何运行没有任何保证。",
    "The &ldquo;weak&rdquo; in the compare/exchange instruction refers to the shared memory model required "
    "of the underlying hardware. For our purposes, the lesser requirement of &ldquo;weak&rdquo; is fine, "
    "as it can be much more efficient than a strongly ordered memory model on some architectures. In return "
    "for this choice, the compare and exchange may occasionally fail incorrectly, so it requires a retry loop "
    "as we have implemented here.":
        "「弱」比较交换允许偶发失败，即当前值恰好等于预期值时也可能报告失败。"
        "这一语义在某些硬件架构上可能有更高的效率。由于这里能接受偶发失败，因此使用弱版本，并用循环重试。",
    "Our implementation is based on the parallel <tt>for</tt> loop implementation in <em>Halide</em> "
    "written by Jonathan Ragan-Kelley, Andrew Adams, and Zalman Stern.":
        "我们的实现基于 Jonathan Ragan-Kelley、Andrew Adams 和 Zalman Stern 为 <em>Halide</em> 编写的并行 <tt>for</tt> 循环。",
    "Note that the use of &ldquo;alias&rdquo; in this context is unrelated to the aliasing in images "
    'that is discussed in Section&nbsp;<a href="../Sampling_and_Reconstruction/Sampling_Theory.html#sec:aliasing">8.1.3</a>.':
        '这里的「别名」与第&nbsp;<a href="../Sampling_and_Reconstruction/Sampling_Theory.html#sec:aliasing">8.1.3</a>&nbsp;'
        "节讨论的图像混叠无关，两者的英文拼写相近。",
    "This is a subtlety that the authors did not appreciate in the first two editions of the book.":
        "本书前两版没有注意到这个细节。",
    "This is an inexact comparison for many reasons. Among them: <tt>pbrt</tt> is now a spectral "
    "renderer, while before it used RGB for lighting calculations; materials like <tt>CoatedDiffuseMaterial</tt> "
    "now require stochastic evaluation; its sampling algorithms are much better, but more computationally "
    "intensive; and improvements to the geometric robustness of ray intersection computations have imposed "
    "some performance cost (Section&nbsp;6.8.8). Nevertheless, we believe that the results are directionally valid.":
        "这项比较很难做到完全精确。新版 <tt>pbrt</tt> 是光谱渲染器，以前则用 RGB 进行光照计算。"
        "<tt>CoatedDiffuseMaterial</tt> 等材质现在需要随机求值。采样算法改善了很多，计算量也相应增加。"
        "提高光线求交计算的几何稳健性也带来了一些性能开销（见第&nbsp;6.8.8 节）。不过，我们认为结果反映的总体趋势是可信的。",
    "For these measurements, the GPU was an NVIDIA RTX 3090. The 8-core CPU was a 3.6GHz Intel "
    "Core i9, and the 32-core CPU was a 3.7GHz AMD Ryzen Threadripper 3970X.":
        "这些数据使用 NVIDIA RTX 3090 GPU 测得。8 核 CPU 为 3.6 GHz 的 Intel Core i9，"
        "32 核 CPU 为 3.7 GHz 的 AMD Ryzen Threadripper 3970X。",
    "These correspond to <em>compute units</em> on AMD GPUs, <em>execution units</em> on Intel GPUs, "
    "and <em>streaming multiprocessors</em> on NVIDIA GPUs.":
        "它们对应 AMD GPU 的<em>计算单元</em>、Intel GPU 的<em>执行单元</em>以及 NVIDIA GPU 的<em>流式多处理器</em>。",
    "This term corresponds to a <em>subgroup</em> in OpenCL and Vulkan, a <em>warp</em> in CUDA&rsquo;s "
    "model, and a <em>wavefront</em> on AMD GPUs.":
        "这个术语对应 OpenCL 和 Vulkan 中的<em>子组</em>、CUDA 模型中的<em>线程束</em>，"
        "以及 AMD GPU 中的<em>波前</em>。",
    "This assumes that the compiler is unable to automatically restructure the code in the way that "
    "we have done manually. It might, but it might not; our experience has been that it is best not "
    "to expect too much of compilers in such ways, lest they disappoint.":
        "这里假定编译器无法自动以同样的方式重组我们手动改写的代码。编译器有时能做到，"
        "但根据我们的经验，最好别对这类优化抱太高的期望。",
    "Shared memory corresponds to local memory in OpenCL, thread group shared memory in DirectX "
    "Compute, and shared memory in CUDA.":
        "共享内存对应 OpenCL 中的局部内存、DirectX Compute 中的线程组共享内存，以及 CUDA 中的共享内存。",
    "In describing the <tt>WavefrontPathIntegrator</tt> in the remainder of this chapter, we will "
    "frequently use the terminology of &ldquo;launching kernels&rdquo; to describe its operation, "
    "even though when it is running on the CPU, &ldquo;launch&rdquo; is just a function call, "
    "and a kernel is a regular class method.":
        "本章后面描述 <tt>WavefrontPathIntegrator</tt> 时，经常用「启动内核」来描述它的操作。"
        "在 CPU 上运行时，「启动」相当于调用函数，而内核只是普通的类方法。",
    "Another alternative, <em>array of structures of arrays</em>, or <em>AOSOA</em>, offers a middle "
    "ground between AOS and SOA by repeatedly applying SOA with fixed-size (e.g., 32-element) arrays, "
    "collecting those in structures. This provides many of SOA&rsquo;s benefits while further improving "
    "memory access locality.":
        "另一种选择是<em>数组结构体的数组</em>，即 <em>AOSOA</em>。这是 AOS 与 SOA 之间的一种折中方式。"
        "它以固定长度的数组（例如每组 32 个元素）来组织 SOA，再把各组汇入一个结构体数组。"
        "这样既保留了 SOA 的不少好处，又能进一步改善内存访问的局部性。",
    "We have found that this partitioning of texture evaluation work can give as much as a 20% "
    "improvement in rendering performance on current GPUs.":
        "我们发现，这种划分纹理求值任务的方法在当时的 GPU 上可使渲染性能提升多达 20%。",
    "The explicit <tt>SampledSpectrum</tt> cast of the <tt>L</tt> value read from <tt>pixelSampleState</tt> "
    "is an unfortunate artifact of the <tt>GetSetIndirector</tt> used in the <tt>SOA</tt> classes. If "
    "the value read from the array is not immediately converted to a <tt>SampledSpectrum</tt>, then "
    "the compiler is left with what seems to be an attempt to multiply a <tt>GetSetIndirector</tt> type "
    'with a <a href="../Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html#SampledSpectrum">'
    "<tt>SampledSpectrum</tt></a>, leading to a syntax error.":
        "从 <tt>pixelSampleState</tt> 读出的 <tt>L</tt> 值需要显式转换为 <tt>SampledSpectrum</tt>，"
        "这是 <tt>SOA</tt> 类使用 <tt>GetSetIndirector</tt> 带来的问题。如果从数组读出的值不立即转为 "
        "<tt>SampledSpectrum</tt>，编译器就会把后续运算理解为将 <tt>GetSetIndirector</tt> 类型与 "
        '<a href="../Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html#SampledSpectrum">'
        "<tt>SampledSpectrum</tt></a> 相乘，从而报语法错误。",
    "Similar issues apply with packet or stream tracing on the CPU; see Section&nbsp;16.2.3 for "
    "discussion of work on that topic.":
        "在 CPU 上进行分包或流式追踪也有类似的问题，相关研究见第&nbsp;16.2.3 节。",
    "It is an integro-differential equation due to the integral over the sphere in the source function.":
        "由于源函数含有在球面上的积分，这是一个积分微分方程。",
    "Strictly speaking, two such paths ending at the same point on a light may have a different "
    "number of vertices due to different numbers of null-scattering vertices along the last segment. "
    "To simplify notation, we will here describe both as <i>n</i> vertex paths with p<sub><i>n</i></sub> "
    "the point on the light and p<sub><i>n-1</i></sub> the scattering vertex immediately before it; "
    "we will index intermediate vertices on the last segment independently.":
        "严格来说，两条在同一光源点上终止的这类路径，顶点数可能不同，因为最后一段上的零散射顶点数可能不同。"
        "为简化记号，这里都写成有 <i>n</i> 个顶点的路径。p<sub><i>n</i></sub> 是光源上的点，"
        "p<sub><i>n-1</i></sub> 是紧挨其前的散射顶点。最后一段上的中间顶点单独编号。",
    "This misconception periodically played a role in our initial development of this integrator.":
        "这个误解在我们最初开发该积分器时也曾不时造成困扰。",
    "As was learned, painfully, during the implementation of this <tt>BxDF</tt>.":
        "这是我们实现这个 <tt>BxDF</tt> 时费了不少周折才学到的。",
    "It is admittedly unfriendly to provide an implementation of a method with a name that very "
    "clearly indicates that it should return a valid PDF and yet does not in fact do that, and to "
    "justify this with the fact that doing so is fine due to the current usage of the function. "
    "This represents a potentially gnarly bug lying in wait for someone in the future who might "
    "not expect this when extending the system. For that, our apologies in advance.":
        "这个方法的名字明明表示它应该返回有效的概率密度，实际却没有这样做。"
        "尽管这种实现在当前用法下没有问题，却可能让日后扩展系统的人遇到一个难以排查的错误。"
        "我们先为此向他们致歉。",
    "Indeed, this sort of series expansion and inversion can be used in the general case, where "
    "quantities like the BSDF are expressed in terms of general operators that map incident "
    "radiance functions to exitant radiance functions. This approach forms the foundation for "
    "applying sophisticated tools from analysis to the light transport problem. "
    "See Arvo&rsquo;s thesis (Arvo 1995a) and Veach&rsquo;s thesis (Veach 1997) for further information.":
        "实际上，这类级数展开和求逆方法也适用于更一般的情况，其中 BSDF 等量用把入射辐亮度函数"
        "映射到出射辐亮度函数的一般算子表示。这种方法为将高级数学分析工具用于光传输问题奠定了基础。"
        "详情见 Arvo 的学位论文（Arvo 1995a）和 Veach 的学位论文（Veach 1997）。",
    "&ldquo;Depth&rdquo; is something of a misnomer in that this integrator constructs the path "
    "iteratively rather than recursively as the <tt>RandomWalkIntegrator</tt> did. Nevertheless, here "
    "and in the following integrators, we will continue to describe the path length in this way.":
        "这里用「深度」来称呼路径长度并不完全贴切，因为这个积分器以迭代的方式构造路径，"
        "有别于递归构造的 <tt>RandomWalkIntegrator</tt>。这里及后面的积分器将沿用这一说法。",
    "By this we mean that this is a place where the current version of <tt>pbrt</tt> does markedly "
    "better than previous ones.":
        "也就是说，这是当前版本的 <tt>pbrt</tt> 相比旧版本有明显改进的一处。",
    "As a special case, <tt>pbrt</tt> also (reluctantly) supports the trick of creating an invisible "
    "light source by specifying a light with a zero-valued alpha texture. Though non-physical, such "
    "lights can be useful for artistic purposes. In code not included in the text here, the "
    "<tt>DiffuseAreaLight</tt> constructor characterizes them as being of <tt>LightType::DeltaPosition</tt>, "
    "which leads to their being handled correctly in the lighting integration routines even though rays "
    "can never intersect them.":
        "有一种特殊用法，<tt>pbrt</tt> 也勉强提供支持：将光源的 alpha 纹理设为零，便可创建不可见的光源。"
        "这类光源不符合物理规律，但可用于某些艺术效果。本文省略了相关代码，"
        "<tt>DiffuseAreaLight</tt> 构造函数会把这类光源标记为 <tt>LightType::DeltaPosition</tt>。"
        "这样即使光线始终不会与其相交，光照积分函数也能正确处理。",
    "Our use of the term &ldquo;sampling light sources&rdquo; is admittedly overloaded: it can refer to "
    "both sampling a point on the surface of a light or a direction toward it, as well as choosing an "
    "individual light source. The intended meaning should always be clear in context.":
        "「光源采样」在本书中有多种含义。它既可指在光源表面采样一个点或采样指向光源的一个方向，"
        "也可指从多个光源中选出一个。具体含义可由上下文判断。",
    "The position for the <i>L</i><sub>i</sub> functions should actually be p + d<i>t</i> &omega;, "
    "though in a slight abuse of notation we will here and elsewhere use p.":
        "<i>L</i><sub>i</sub> 函数的位置参数实际应为 p + d<i>t</i> &omega;。"
        "为简化记号，此处和其他地方都写作 p。",
    "This difference is purely due to convention; the phase function could have equally well "
    "been defined to include the albedo, like the BSDF.":
        "这个区别只是约定所致。相函数也可以像 BSDF 那样定义为包含反照率，两种定义都可用。",
    "The attentive reader will note that for some of the following Monte Carlo estimators based on null "
    "scattering, there is no mathematical requirement that &sigma;<sub>n</sub> must be positive and "
    "that thus, the so-called majorant is not necessarily greater than or equal to &sigma;<sub>a</sub>+"
    "&sigma;<sub>s</sub>. It turns out that Monte Carlo estimators that include negative &sigma;<sub>n</sub> "
    "values tend to have high variance, so in practice actual majorants are used.":
        "细心的读者会注意到，下面一些基于零散射的蒙特卡洛估计量在数学上并不要求 "
        "&sigma;<sub>n</sub> 为正，因此所谓的上界未必大于或等于 &sigma;<sub>a</sub>+&sigma;<sub>s</sub>。"
        "不过，含有负 &sigma;<sub>n</sub> 值的蒙特卡洛估计量的方差通常很高，所以实践中会采用真正的上界。",
    "Note that the sign of the 2 g cos &theta; term in the denominator is the opposite of the sign "
    "used in the scattering literature. This difference is due to our use of the same direction "
    "convention for BSDFs and phase functions.":
        "注意，分母中 2 g cos &theta; 项的符号与散射文献中采用的符号相反。"
        "这是因为这里的 BSDF 和相函数采用了同一种方向约定。",
    "Once more, there is a sign difference compared to the radiative transfer literature: the first "
    "argument to p is negated due to our use of the same direction convention for BSDFs and phase functions.":
        "这里也与辐射传输文献有一处符号差异。因为 BSDF 和相函数采用同一种方向约定，所以 p 的第一个实参要取反。",
    "If you are wondering why it is correct to use the value of <tt>tMin</tt> that was computed "
    "using <tt>ray</tt> with <tt>rayGrid</tt> to find the point <tt>gridIntersect</tt>, review "
    'Section&nbsp;<a href="../Shapes/Basic_Shape_Interface.html#sec:isect-coordinate-spaces">6.1.4</a> '
    "and carefully consider how the components of <tt>rayGrid</tt> are initialized.":
        "如果你想知道，为什么可以把用 <tt>ray</tt> 计算的 <tt>tMin</tt> 用到 <tt>rayGrid</tt> 上，"
        '求得 <tt>gridIntersect</tt>，请回顾第&nbsp;<a href="../Shapes/Basic_Shape_Interface.html#sec:isect-coordinate-spaces">6.1.4</a>&nbsp;节，'
        "并留意 <tt>rayGrid</tt> 各分量的初始化方式。",
    "Igehy&rsquo;s formulation is slightly different from the one here&mdash;he effectively tracked the "
    "differences between the main ray and the offset rays, while we store the offset rays explicitly. "
    "The mathematics all work out to be the same in the end; we chose this alternative because we "
    "believe that it makes the algorithm&rsquo;s operation for camera rays easier to understand.":
        "Igehy 的表示方式与这里略有不同。他实际上追踪的是主光线与偏移光线的差，而我们直接存储偏移光线。"
        "两种表示的数学结果相同。我们选用这里的表示，是因为它能让算法对相机光线的处理更容易理解。",
    "One simplification that is present in this ideal filtering process is the implicit assumption "
    "that the texture function makes a linear contribution to frequency content in the image, so "
    "that filtering out its high frequencies removes high frequencies from the image. This is true "
    "for many uses of textures&mdash;for example, if an image map is used to modulate the diffuse "
    "term of a <tt>DiffuseMaterial</tt>. However, if a texture is used to determine the roughness of "
    "a glossy specular object, for example, this linearity assumption is incorrect, since a linear "
    "change in the roughness value has a nonlinear effect on the reflected radiance from the "
    "microfacet BRDF. We will ignore this issue here, since it is not easily solved in general. "
    "The &ldquo;Further Reading&rdquo; section has more discussion of this topic.":
        "这个理想的滤波过程作了一项简化，隐含地假定纹理函数对图像频率成分的贡献是线性的，"
        "因此滤掉纹理中的高频成分也会去掉图像中的相应高频成分。纹理的许多用途满足这一假设，"
        "例如用图像贴图调节 <tt>DiffuseMaterial</tt> 的漫反射项。"
        "但如果用纹理来决定有光泽的镜面物体的粗糙度，这个线性假设就不成立，"
        "因为粗糙度值的线性变化会以非线性的方式影响微表面 BRDF 给出的反射辐亮度。"
        "这个问题在一般情况下难以解决，这里暂且略过。「延伸阅读」有进一步讨论。",
    "The term <em>texture map</em> is often used to refer to this type of texture, although this usage "
    "blurs the distinction between the mapping that computes texture coordinates and the texture function itself.":
        "人们常用<em>纹理贴图</em>指代这类纹理，不过这种用法会模糊计算纹理坐标的映射和纹理函数本身之间的区别。",
    "The name &ldquo;MIP map&rdquo; comes from the Latin <em>multum in parvo</em>, which means "
    "&ldquo;much in little,&rdquo; a nod to the image pyramid.":
        "「MIP 贴图」得名于拉丁文 <em>multum in parvo</em>，意为「小中见多」，暗指图像金字塔。",
    "Heckbert&rsquo;s thesis has the original derivation (Heckbert 1989b, p.&nbsp;80): A and C have "
    "an extra term of 1 added to them so the ellipse is a minimum of one texel separation wide. "
    "This ensures that the ellipse will not fall between the texels when magnifying at the most detailed level.":
        "最初的推导见 Heckbert 的学位论文（Heckbert 1989b，第&nbsp;80 页）。A 和 C 都额外加了 1，"
        "使椭圆的宽度至少为一个纹素间距，以确保在最高分辨率级进行放大时，椭圆不会完全落在纹素之间。",
    "It could be argued that a shortcoming of the <tt>BxDF</tt> sampling interface is that "
    "there are not entry points to sample from the 4D distribution of <i>f</i>(&omega;, &omega;'). "
    "This is a reasonably esoteric case for the applications envisioned for <tt>pbrt</tt>, however.":
        "<tt>BxDF</tt> 的采样接口没有提供直接从 <i>f</i>(&omega;, &omega;') 的四维分布取样的方法，"
        "这一点可以视作它的不足。不过，在 <tt>pbrt</tt> 预期的应用中，很少需要这种操作。",
    "Strictly speaking, this is not always true: for example, the other method might also involve "
    "a delta distribution with matching direction &omega;'. <tt>pbrt</tt>&nbsp;does not consider this case, "
    "which may lead to a small loss of sampling efficiency in this rare corner case.":
        "严格说来，这个结论并非总是成立。例如，另一种方法也可能包含方向同为 &omega;' 的 delta 分布。"
        "<tt>pbrt</tt>&nbsp;省略了对这种情况的处理，在这一罕见的边界情况下，采样效率可能略有下降。",
    'The same model was also independently derived by Walter et&nbsp;al. '
    '(<a href="Further_Reading.html#cite:Walter07">2007</a>), who dubbed it &ldquo;GGX.&rdquo;':
        'Walter et&nbsp;al.（<a href="Further_Reading.html#cite:Walter07">2007</a>）也独立推导出了同一模型，'
        '并将它命名为「GGX」。',
    "Both steps use &omega;<sub>i</sub> instead of &omega;<sub>i</sub><sup>(k)</sup> "
    "to improve the smoothness of the interpolation.":
        "为了使插值更加平滑，这两步都用 &omega;<sub>i</sub> 代替 &omega;<sub>i</sub><sup>(k)</sup>。",
    "A repository of compatible files that cover the 360&ndash;1000&nbsp;nm interval at roughly "
    "4&nbsp;nm resolution is available at <tt>http://rgl.epfl.ch/materials</tt>.":
        "<tt>http://rgl.epfl.ch/materials</tt> 提供格式兼容的数据文件，覆盖 360&ndash;1000&nbsp;nm 波段，"
        "波长间隔约为 4&nbsp;nm。",
    "Other authors generally include <i>A<sub>p</sub></i> in the <i>N<sub>p</sub></i> term, "
    "though we find it more clear to keep them separate for the following exposition. Here we also "
    "use <i>f</i> for the BSDF, which most hair scattering papers denote by <i>S</i>.":
        "其他作者一般将 <i>A<sub>p</sub></i> 纳入 <i>N<sub>p</sub></i> 项。为了让后面的论述更清楚，这里将两者分开。"
        "本文也用 <i>f</i> 表示 BSDF，多数关于毛发散射的论文用 <i>S</i> 表示。",
    "This is due to the <em>Bravais properties</em> of cylindrical scattering. "
    "See Appendix B of Marschner et&nbsp;al. (2003) for a derivation and further explanation.":
        "这是圆柱体散射的<em>Bravais 性质</em>所致。推导和进一步说明见 Marschner et&nbsp;al.（2003）的附录 B。",
    "This approach is applicable since the BSDF&rsquo;s definition includes the product of "
    "<i>M<sub>p</sub></i> and <i>N<sub>p</sub></i> and so their joint PDF is separable.":
        "BSDF 的定义包含 <i>M<sub>p</sub></i> 与 <i>N<sub>p</sub></i> 的乘积，因此二者的联合概率密度可分离，"
        "可以采用此方法。",
    "An area light and not a point or directional light is necessary due to subtleties in how "
    "lights are seen in specular surfaces. With the light transport algorithms used in <tt>pbrt</tt>, "
    "infinitesimal point sources are never visible in mirrored surfaces. This is a typical limitation "
    "of ray-tracing renderers and usually not bothersome in practice.":
        "这里必须用面光源，因为光源在镜面中的可见性有些特殊。用 <tt>pbrt</tt> 的光传输算法时，"
        "镜面中始终看不到无限小的点光源。这是光线追踪渲染器常见的局限，实际应用中通常影响不大。",
    "Randomly permuting the current digit based on either\n"
    "the previous digits or their permuted values is equivalent in terms of Owen\nscrambling.":
        "就 Owen 扰码而言，依据前面各位的原值，或依据它们置换后的值，来随机置换当前位，二者等价。",
    "The\nfollowing implementation scales by no more than 128, so multiple instances\n"
    "are usually required to cover the full image.  Some of the samples may\n"
    "fall outside the image; they are simply not considered.":
        "下面的实现最多放大 128 倍，因此通常需要多个实例才能覆盖整幅图像。"
        "可能有一些样本落在图像之外，忽略即可。",
    "The data for these\nplots was gathered using <tt>pbrt</tt>&rsquo;s <tt>FunctionIntegrator</tt>, which is not\n"
    "discussed further in the text.  It is a simple <tt>Integrator</tt>\n"
    "that can evaluate integrals of a handful of simple 2D functions with the\nspecified sampler.":
        "这些图的数据由 <tt>pbrt</tt> 的 <tt>FunctionIntegrator</tt> 生成，正文不再详述。"
        "这是一个简单的 <tt>Integrator</tt>，可用指定的采样器计算若干简单二维函数的积分。",
    "We will continue to stick with 1D for Fourier analysis,\n"
    "though as before, all concepts extend naturally to multiple dimensions.":
        "我们仍以一维情形为例介绍 Fourier 分析，前面的概念同样可以自然地推广到多维。",
    "Some\nof the sampling patterns that we will see later in the\n"
    "chapter have anisotropic PSDs, in which case a radial average loses some\n"
    "information about their behavior, though these two patterns are both\n"
    "isotropic and thus radially symmetric.":
        "本章后面的一些采样模式具有各向异性的 PSD，这时取径向平均会丢失其行为的一些信息。"
        "不过这里的两种模式都是各向同性的，因而具有径向对称性。",
    "The sup\noperator, also referred to as the <em>least upper bound</em>, gives the\n"
    "tightest-possible upper bound of the value of the function over its domain.":
        "sup 运算符给出函数在其定义域上所有取值的<em>最小上界</em>，即可能的最紧上界。",
    "In this book, we will ignore issues related to\n"
    "the characteristics of physical display pixels and will work under the\n"
    "assumption that the display performs the ideal reconstruction process\n"
    "described later in this section.  This assumption is patently at odds with\n"
    "how actual displays work, but it avoids unnecessary complication of the\n"
    "analysis here. Chapter&nbsp;3 of Glassner (1995) has a good treatment of\n"
    "nonidealized display devices and their impact on the image sampling and\n"
    "reconstruction process.":
        "本书略去实际显示像素特性带来的问题，假定显示器按照本节后面所述的理想过程重建图像。"
        "这一假设显然简化了真实显示器的工作方式，但可以避免分析过于复杂。"
        "Glassner（1995）第&nbsp;3 章详细讨论了非理想显示设备及其对图像采样和重建的影响。",
    "The\nreader should be warned that the constants in front\n"
    "of these integrals are not always the same in different fields.  For\n"
    "example, some authors (including many in the physics community) prefer to\n"
    "multiply both integrals by 1/&radic;(2&pi;).":
        "须留意，不同领域采用的积分前置常数并不总相同。例如，有些作者（包括许多物理学家）"
        "习惯给两个积分都乘以 1/&radic;(2&pi;)。",
    "In this chapter, we will use the\n&amp;omega; symbol to denote frequency.  Throughout the rest of the book,\n"
    "&amp;omega; denotes normalized direction vectors.  This overloading of\n"
    "notation should never be confusing, given the contexts where these symbols\n"
    "are used.  Similarly, when we refer to a function&rsquo;s &ldquo;spectrum&rdquo; in this\n"
    "chapter, we are\nreferring to its distribution of frequencies in its frequency space\nrepresentation.":
        "本章用 &amp;omega; 表示频率。本书其他章节用 &amp;omega; 表示归一化的方向向量，"
        "按使用语境即可区分两种含义。类似地，本章所说的函数「频谱」指函数在频域表示中的频率分布。",
    "The <tt>pspec</tt> program, found in the file\n<tt>cmd/pspec.cpp</tt> in the <tt>pbrt</tt> distribution, efficiently computes\n"
    "high-quality visualizations of various sampling patterns&rsquo; power spectra,\n"
    "using the GPU when one is available.":
        "<tt>pbrt</tt> 发行版中 <tt>cmd/pspec.cpp</tt> 文件的 <tt>pspec</tt> 程序可以高效生成"
        "多种采样模式功率谱的可视化结果。有 GPU 时，程序会使用它来加速。",
    "In the following, when we speak of the PSD of a\nstochastic sampling method, we mean the expectation of its PSD, but we\n"
    "will often omit that qualifier.":
        "下文所说的随机采样方法的 PSD 指其 PSD 的期望，行文中常省略「期望」二字。",
    "The previous version of <tt>pbrt</tt> used 7&nbsp;GB of memory\n"
    "when rendering this scene, with most of that difference due to less\n"
    "memory-efficient <tt>Primitive</tt> representations, virtual function pointers\n"
    "stored with each <tt>Shape</tt> and each <tt>Primitive</tt>, and the use of\n"
    "32-bit floats for image texture pixels even for textures that were\n"
    "originally stored with 8-bit values.":
        "上一版 <tt>pbrt</tt> 渲染此场景时使用了 7&nbsp;GB 内存。差异主要来自内存效率较低的 "
        "<tt>Primitive</tt> 表示、每个 <tt>Shape</tt> 和 <tt>Primitive</tt> 存储的虚函数指针，"
        "以及所有图像纹理像素都用 32 位浮点数存储，其中也包括原本用 8 位值存储的纹理。",
    "The\n<em>mailboxing</em> technique can be used to avoid these multiple\n"
    "intersections for accelerators that use spatial subdivision, though its\n"
    "implementation can be tricky in the presence of multi-threading.  More\n"
    "information on mailboxing is available in the &ldquo;Further Reading&rdquo; section.":
        "在采用空间划分的加速器中，可以用<em>邮箱技术</em>避免重复求交，不过多线程实现会比较棘手。"
        "更多资料见「延伸阅读」。",
    "Previous versions of <tt>pbrt</tt> instead computed these values\n"
    "from scratch for each candidate split, which resulted in <i>O</i>(<i>n</i><sup>2</sup>)\n"
    "performance.  Even with the small <i>n</i> here, we have found that this\n"
    "implementation speeds up BVH construction by approximately 2&times;.":
        "<tt>pbrt</tt> 的早期版本为每个候选划分重新计算这些值，时间复杂度为 <i>O</i>(<i>n</i><sup>2</sup>)。"
        "即使这里的 <i>n</i> 很小，测试也表明，当前实现仍能使 BVH 构建速度提升至原来的约两倍。",
    "Many GPUs store texture images in memory using a Morton\n"
    "layout.  One advantage of doing so is that when performing bilinear\n"
    "interpolation between four texel values, the values are much more likely to\n"
    "be close together in memory than if the texture is laid out in scanline\n"
    "order.  In turn, texture cache performance benefits.":
        "许多 GPU 在内存中用 Morton 顺序排列纹理图像。对四个纹素值进行双线性插值时，"
        "相比按扫描线排列，这种布局下的四个值更可能在内存中彼此靠近，有利于提高纹理缓存性能。",
    "This assumes\nthat the architecture being used supports IEEE floating-point arithmetic,\n"
    "which is universal on modern systems.  The relevant\n"
    "properties of IEEE floating-point arithmetic are that for all\n"
    "<i>v</i> &gt; 0, <i>v</i>/0 = &infin; and for all <i>w</i> &lt; 0,\n"
    "<i>w</i>/0 = -&infin;, where &infin;is a special\n"
    "value such that any positive number multiplied by &infin; gives &infin;\n"
    "and any negative number multiplied by &infin; gives -&infin; and so on. See\n"
    "Section&nbsp;6.8.1 for more information about floating-point\narithmetic.":
        "这里假定所用体系结构支持现代系统通用的 IEEE 浮点运算。"
        "本节用到的性质是：对于任意 <i>v</i> &gt; 0，有 <i>v</i>/0 = &infin;。"
        "对于任意 <i>w</i> &lt; 0，有 <i>w</i>/0 = -&infin;。"
        "&infin; 是一个特殊值，正数乘以 &infin; 得 &infin;，负数乘以 &infin; 得 -&infin;，依此类推。"
        "浮点运算详见第&nbsp;6.8.1 节。",
    "Some ray tracers require that the direction\nvector of a ray be normalized, meaning <i>a</i>=1.\n"
    "This can lead to subtle errors, however, if the caller forgets to\n"
    "normalize the ray direction.  Of course, these errors can be avoided by\n"
    "normalizing the direction in the ray constructor, but this wastes effort when\n"
    "the provided direction is <em>already</em> normalized.  To avoid this\n"
    "needless complexity, <tt>pbrt</tt> never insists on vector normalization in\n"
    "intersection routines.  This is particularly helpful since it reduces the\n"
    "amount of computation needed to transform rays to object space, because no\n"
    "normalization is necessary there.":
        "一些光线追踪器要求光线方向向量归一化，也就是 <i>a</i>=1。若调用方忘记归一化，"
        "就可能产生不易察觉的错误。可以在光线构造函数中统一归一化，不过当传入的方向<em>已经</em>"
        "归一化时，这会白做一次运算。为避免这种复杂性，<tt>pbrt</tt> 的求交例程从不要求方向向量"
        "归一化。这样，变换光线到物体空间时也可以省去归一化运算。",
    "This computation implicitly assumes a counterclockwise\nvertex ordering.":
        "这个计算隐含假定顶点按逆时针顺序排列。",
    "Note the abuse of terminology:\nwhile a curve is a 1D mathematical entity, a <tt>Curve</tt> shape represents\n"
    "a 2D surface.  In the following, we will generally refer to the <tt>Shape</tt>\n"
    "as a curve.  The 1D entity will be distinguished by the name &ldquo;B&eacute;zier\n"
    "curve&rdquo; when the distinction would not otherwise be clear.":
        "注意这里对术语的宽泛用法。数学意义上的曲线是一维对象，而 <tt>Curve</tt> 形状表示二维表面。"
        "下文通常把这种 <tt>Shape</tt> 称为曲线。在容易混淆时，用「B&eacute;zier 曲线」特指一维对象。",
    "The word <em>mantissa</em> is often used in\nplace of <em>significand,</em> though floating-point purists note that\n"
    "<em>mantissa</em> has a different meaning in the context of logarithms and thus prefer\n"
    "<em>significand</em>.  We follow this usage here.":
        "<em>mantissa</em> 一词常被用来表示<em>有效数（significand）</em>。"
        "注重浮点术语的读者指出，<em>mantissa</em> 在对数中另有含义，因此倾向于用<em>significand</em>。"
        "本书采用后一种叫法。",
    "Denormalized numbers are\nalso known as <em>subnormal numbers</em>.":
        "非规格化数也称为<em>次正规数</em>。",
    "This is\none of a few places where compilers must not perform seemingly obvious and\n"
    "safe algebraic simplifications with expressions that include floating-point\n"
    "values&mdash;this particular comparison must not be simplified to <tt>false</tt>.  Enabling\n"
    "compiler &ldquo;fast math&rdquo; or &ldquo;perform unsafe math optimizations&rdquo; flags may\n"
    "allow these optimizations to be performed.  In turn, buggy behavior may be\nintroduced in <tt>pbrt</tt>.":
        "这是一个少见的例子，编译器不能对包含浮点值的表达式执行貌似显然且安全的代数化简。"
        "这个比较绝不能简化为 <tt>false</tt>。如果启用「快速数学」或「执行不安全数学优化」等编译选项，"
        "<tt>pbrt</tt> 可能因这类优化而出现错误。",
    "IEEE float\n  allows the user to select one of a number of rounding modes, but we will\n"
    "  assume the default&mdash;round to nearest even&mdash;here.":
        "IEEE 浮点标准允许用户选择多种舍入模式。本文采用默认模式，即舍入到最近值，"
        "遇到中点时舍入到末位为偶数的值。",
    "The C and C++ standards define the machine epsilon as\n"
    "the magnitude of one ulp above the number 1.  For a 32-bit float, this\n"
    "value is 2<sup>-23</sup>, which is twice as large as the machine epsilon as the\n"
    "term is generally used in numerical analysis.":
        "C 和 C++ 标准把机器精度定义为从 1 向上一个 ulp 的距离。"
        "对 32 位浮点数，该值为 2<sup>-23</sup>，是数值分析领域常用的机器精度定义的两倍。",
    "This bound assumes that there is no overflow or\n"
    "underflow in the computation; these possibilities can be easily handled\n"
    "(Higham 2002, p.&nbsp;56) but are not generally important for our application here.":
        "这一界限假定计算中没有上溢或下溢。这两种情况很容易处理（Higham 2002，第&nbsp;56 页），"
        "在这里的应用中通常也无关紧要。",
    "These functions\nare equivalent to <tt>std::nextafter(v, Infinity)</tt> and\n"
    "<tt>std::nextafter(v, -Infinity)</tt>, but are more efficient since they\n"
    "do not try to handle NaN values or deal with signaling floating-point\nexceptions.":
        "这些函数分别等价于 <tt>std::nextafter(v, Infinity)</tt> 和 "
        "<tt>std::nextafter(v, -Infinity)</tt>。由于省略了对 NaN 值和浮点异常信号的处理，它们效率更高。",
    "Some numerical analysts use a rule of thumb\n"
    "that the number of ulps of error in practice is often close to the square\n"
    "root of the bound&rsquo;s number of ulps, thanks to the cancellation of error\nin intermediate results.":
        "一些数值分析人员使用如下经验法则。由于中间结果的误差会相互抵消，实测误差的 ulp 数往往接近"
        "误差界的 ulp 数的平方根。",
    "Although rounding error is\nintroduced when transforming triangle vertices to rendering space (for\n"
    "example), this error does not add error that needs to be handled in\n"
    "computing intersection points.  In other words, the transformed vertices\n"
    "may represent a perturbed representation of the scene, but they are the\n"
    "most accurate representation available given the transformation.":
        "例如，把三角形顶点变换到渲染空间时会引入舍入误差，但计算交点时无须另外处理这一误差。"
        "变换后的顶点可能表示一个略受扰动的场景，但在给定变换下，它们已经是能得到的最准确的表示。",
    "The observant reader may now wonder about the effect of\n"
    "rounding error when computing the error bounds that are passed into this\n"
    "function. Indeed, these bounds should also be computed with rounding toward\n"
    "positive infinity. We ignore that issue under the expectation that the\n"
    "additional offset of one ulp here will be enough to cover that error.":
        "细心的读者可能会问，计算传给该函数的误差界时，舍入误差会产生什么影响。"
        "原则上，这些界限也应使用朝正无穷大的舍入方式。这里假定额外加上的一个 ulp 偏移足以覆盖该误差，"
        "因此省略了这一处理。",
    "&ldquo;Camera-world space&rdquo; and &ldquo;rendering space&rdquo; are\n"
    "non-standard names, though we are unaware of generally accepted names for\n"
    "those coordinate spaces.":
        "「相机世界空间」和「渲染空间」并非标准名称，作者也未见这两种坐标空间有通行的名称。",
    "A moving\ncamera generally does not affect ray tracing performance, as rendering with\n"
    "one just causes different camera rays to be traced.  Moving geometry\n"
    "requires larger bounding boxes to bound the motion of objects, which in\n"
    "turn reduces the effectiveness of acceleration structures.  Thus, it is\n"
    "undesirable to make objects move that do not need to be in motion.":
        "移动相机一般只会改变要追踪的相机光线，通常不影响光线追踪性能。"
        "移动的几何体需要用更大的包围盒覆盖物体的运动范围，这会降低加速结构的效果。"
        "因此，没有必要运动的物体应保持静止。",
    "One inconvenience with <tt>pbrt</tt>&rsquo;s\n"
    "custom dynamic dispatch approach is that the interface class cannot provide\n"
    "such functionality via default method implementations.  It is not too much\n"
    "work to do so with an explicitly shared base class as is done here,\n"
    "however.":
        "<tt>pbrt</tt> 的自定义动态分派方式有一个不便之处，接口类无法通过默认方法实现提供这类功能。"
        "像这里这样显式使用共享基类，所需的额外工作并不多。",
    "A typical size for\npixels in digital cameras in 2022-era mobile phones is 1.8 microns per\nside.":
        "在 2022 年前后的手机数码相机中，像素的典型边长为 1.8 微米。",
    "Its original implementation\nis due to Anders Langlands and Luca Fascione and is based on the sensor\n"
    "model in Weta Digital&rsquo;s <em>PhysLight</em> system, which is used in Weta&rsquo;s\n"
    "<em>Manuka</em> renderer.":
        "最初的实现由 Anders Langlands 和 Luca Fascione 编写，"
        "以 Weta Digital 的 <em>PhysLight</em> 系统中的传感器模型为基础。"
        "Weta 的 <em>Manuka</em> 渲染器使用了这个系统。",
    "These reflectance measurements are courtesy of Danny\nPascale and are used with permission.":
        "这些反射率测量数据由 Danny Pascale 提供，并经许可使用。",
    "The full range of perceptible wavelengths\n"
    "slightly extends beyond this interval, though the eye&rsquo;s sensitivity at\n"
    "these wavelengths is lower by many orders of magnitude.  The range\n"
    "360&ndash;830&nbsp;nm is often used as a conservative bound when tabulating spectral\n"
    "curves.":
        "人眼能够感知的波长范围略宽于这个区间，但对区间外这些波长的灵敏度要低许多个数量级。"
        "将光谱曲线制成表格时，常用 360&ndash;830&nbsp;nm 作为较宽的范围。",
    "The spectral response curve\n"
    "model is based on experiments done in a normally illuminated indoor\n"
    "environment. Because sensitivity to color decreases in dark environments,\n"
    "it does not model the human visual system&rsquo;s response well under all lighting\n"
    "situations.\n"
    "Nonetheless, it forms the basis for the definition of luminance and other\n"
    "related photometric properties.":
        "光谱响应曲线模型基于在正常室内照明条件下完成的实验。"
        "由于人眼在暗处对颜色的灵敏度会下降，此模型只在部分照明条件下能较好地描述人眼的响应。"
        "亮度和其他相关光度量仍以这一模型为定义基础。",
    "The various photometric\n"
    "quantities have fairly unusual names; the somewhat confusing state of\n"
    "affairs was nicely summarized by Jim Kajiya: &ldquo;Thus one nit is one lux per\n"
    "steradian is one candela per square meter is one lumen per square meter per\n"
    "steradian. Got it?&rdquo;":
        "各种光度量的名称颇为特别。Jim Kajiya 对这套容易混淆的单位有过一段概括。"
        "「所以，1 尼特等于每球面度 1 勒克斯，等于每平方米 1 坎德拉，也等于每平方米每球面度 1 流明。明白了吗？」",
    "The fact\nthat these two quantities are equal is due to the reciprocity of reflection\nfunctions.":
        "这两个量之所以相等，是因为反射函数具有互易性。",
    "C++ arcana: the <tt>explicit</tt> qualifier ensures\n"
    "that a <tt>SampledSpectrum</tt> is not unintentionally passed as a\n"
    "<tt>bool</tt> argument to a function without an explicit cast. However, if a\n"
    "<tt>SampledSpectrum</tt> is used as the condition in an &ldquo;if&rdquo; test, it is\n"
    "still automatically converted to a Boolean value without a\ncast.":
        "这里涉及一条 C++ 规则。<tt>explicit</tt> 限定符可防止在缺少显式转换时，"
        "误将 <tt>SampledSpectrum</tt> 作为 <tt>bool</tt> 实参传给函数。"
        "不过若将 <tt>SampledSpectrum</tt> 直接用作 if 语句的条件，它仍会自动转换成布尔值。",
    "This mistake is one of the bugs that the authors encountered during\n"
    "the initial development of this functionality in <tt>pbrt</tt>.":
        "作者在 <tt>pbrt</tt> 中首次开发此功能时就曾遇到这个错误。",
    "A variety of conventions are used to define these\n"
    "integrals, sometimes with other or no normalization factors.  For use in\n"
    "<tt>pbrt</tt>, the normalization by one over the integral of the <i>Y</i> matching curve\n"
    "is convenient, as it causes a spectral distribution with a constant value\n"
    "of 1 to have <i>y<sub>&lambda;</sub></i>=1.":
        "这些积分有多种定义约定，有些采用不同的归一化因子，有些省略这一因子。"
        "<tt>pbrt</tt> 取 <i>Y</i> 匹配曲线积分的倒数作为归一化因子。"
        "这样，恒为 1 的光谱分布就有 <i>y<sub>&lambda;</sub></i>=1，计算起来比较方便。",
    "This model is admittedly a\n"
    "simplification in that it neglects any additional processing the display\n"
    "does; in particular, many displays perform nonlinear remappings of the\n"
    "displayed values; this topic will be discussed in\n"
    "Section&nbsp;<a href=\"../Utilities/Images.html#sec:color-encodings\">B.5.6</a>.":
        "这个简化模型忽略了显示设备所做的额外处理。很多显示设备会对显示值做非线性重映射，"
        "详见第&nbsp;<a href=\"../Utilities/Images.html#sec:color-encodings\">B.5.6</a> 节。",
    "Some displays use more than three primaries to increase\n"
    "the size of the gamut, though we will assume conventional RGB here.":
        "有些显示设备用三种以上的原色来扩展色域。这里采用传统的 RGB 三原色模型。",
    "In\nSection&nbsp;5.4.2, we will see that nonuniform\n"
    "sampling of wavelengths is beneficial but will stick to uniform sampling\n"
    "here for simplicity.":
        "第&nbsp;5.4.2 节会说明对波长进行非均匀采样的好处。为简化讨论，此处沿用均匀采样。",
    "Note that this observation does not always hold: in the\n"
    "ultraviolet and infrared wavelength range, absorption bands cause sharp\n"
    "spikes in reflectance spectra. Furthermore, wave-optical effects such as\n"
    "iridescence produce oscillatory spectral variation. These behaviors could\n"
    "likely be handled using specialized conversion techniques, which are beyond\n"
    "the scope of the simple approach discussed here.":
        "在紫外和红外波段，吸收带会使反射光谱出现尖峰。虹彩等波动光学效应也会让光谱呈振荡变化。"
        "这些现象可能需要专门的转换技术来处理，超出了这里所讨论的简单方法的适用范围。",
    "This form of\ninheritance is often referred to as the <em>curiously recurring template\n"
    "pattern</em> (CRTP) in C++.":
        "在 C++ 中，这种继承方式通常称为<em>奇异递归模板模式</em>（CRTP）。",
    "A tighter bound is\npossible in this case, but it occurs very rarely and so we have not bothered with\n"
    "handling it more effectively.":
        "在这种情况下可以求出更紧的界，但这种情况很少出现，因此我们没有为它另设处理。",
    "For brevity, we will refer to Monte Carlo\n"
    "integration simply as &ldquo;Monte Carlo.&rdquo;":
        "为简洁起见，下文将蒙特卡洛积分简称为&ldquo;蒙特卡洛&rdquo;。",

    "Of\ncourse, any computer simulation of physics requires carefully choosing\n"
    "approximations that trade off requirements for fidelity with computational\n"
    "efficiency.  See Section&nbsp;<a href=\"Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html#sec:photorealistic-rendering-context\">1.2</a> for\n"
    "further discussion of the choices made in <tt>pbrt</tt>.":
        "当然，任何物理的计算机模拟都需要仔细选择近似方式，以便在保真度要求与计算效率"
        "之间取得平衡。关于 <tt>pbrt</tt> 所作取舍的进一步讨论，参见第&nbsp;"
        "<a href=\"Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html#sec:photorealistic-rendering-context\">1.2</a> 节。",

    "The\nexample code in this section is merely illustrative and is not part of "
    "<tt>pbrt</tt> itself.":
        "本节的示例代码仅用于说明，并不属于 <tt>pbrt</tt> 本身。",

    "Although\ndigital sensors are now more common than physical film, we will use\n"
    "&ldquo;film&rdquo; to encompass both in cases where either could be used.":
        "尽管如今数字传感器比传统的胶片更为常见，但在两者皆可的场合，"
        "我们用&ldquo;胶片&rdquo;来统指二者。",

    "Although ray tracing&rsquo;s logarithmic\n"
    "complexity is often heralded as one of its key strengths, this complexity\n"
    "is typically only true on average.  A number of ray-tracing algorithms that\n"
    "have guaranteed logarithmic running time have been published in the\n"
    "computational geometry literature, but these algorithms only work for\n"
    "certain types of scenes and have very expensive preprocessing and storage\n"
    "requirements.  Szirmay-Kalos and M&aacute;rton provide pointers to the relevant\n"
    "literature (Kelemen and Szirmay-Kalos 2001).  In practice, the ray intersection algorithms\n"
    "presented in this book are sublinear, but without expensive preprocessing\n"
    "and huge memory usage it is always possible to construct worst-case scenes\n"
    "where ray tracing runs in O(mn) time.  One consolation is that\n"
    "scenes representing realistic environments generally do not exhibit this\n"
    "worst-case behavior.":
        "尽管光线追踪的对数复杂度常被称道为其主要优势之一，但这种复杂度通常只在"
        "平均意义上成立。计算几何文献中已发表了一些具有保证对数运行时间的光线追踪"
        "算法，但它们只适用于特定类型的场景，且预处理与存储需求极为昂贵。"
        "Szirmay-Kalos 与 M&aacute;rton 给出了相关文献的指引（Kelemen and Szirmay-Kalos 2001）。"
        "在实践中，本书介绍的光线求交算法是次线性的，但若不借助昂贵的预处理和巨大的"
        "内存开销，总能构造出使光线追踪以 O(mn) 时间运行的最坏情形场景。聊可自慰的是，"
        "表现真实环境的场景一般不会呈现这种最坏情形行为。",

    "At the time of writing, these\n"
    "capabilities are only available on NVIDIA hardware, but it would not be too\n"
    "difficult to port <tt>pbrt</tt> to other architectures that provide them in the future.":
        "在撰写本书时，这些能力仅在 NVIDIA 硬件上可用，但日后把 <tt>pbrt</tt> "
        "移植到提供这些能力的其他体系结构上并不困难。",

    "It would be easy enough to check if the\n"
    "BSDF was only reflective and to only sample directions on the same side of\n"
    "the surface as the ray, but for this simple integrator we will not bother.":
        "要检查 BSDF 是否只具有反射性、并只在光线所在的表面一侧采样方向，"
        "本来是很容易做到的，但对于这个简单的积分器我们就不费这个事了。",

    "Because <tt>pmr::polymorphic_allocator</tt> is a recent\n"
    "addition to C++ that is not yet widely used, yet is widely used in <tt>pbrt</tt>,\n"
    "we break our regular habit of not documenting standard library\n"
    "functionality in the text here.":
        "由于 <tt>pmr::polymorphic_allocator</tt> 是 C++ 中较新的补充、尚未被广泛使用，"
        "却在 <tt>pbrt</tt> 中被大量使用，我们在此打破不在正文中记录标准库功能的"
        "一贯做法。",

    "Exceptions\n"
    "include the fact that we try to load image maps and binary geometry files\n"
    "in parallel, some image resampling performed on texture images, and\n"
    "construction of one variant of the <tt>BVHAggregate</tt>, though all of these are\n"
    "highly localized.":
        "例外之处包括：我们并行加载图像贴图与二进制几何文件，对纹理图像做一些图像"
        "重采样，以及构造 <tt>BVHAggregate</tt> 的一种变体——不过这些都是高度局部化的。",

    "Although the\n"
    "theory of Monte Carlo is based on using truly random numbers, in practice a\n"
    "well-written pseudo-random number generator (PRNG) is sufficient.  "
    "<tt>pbrt</tt> uses a particularly high-quality PRNG that returns a sequence of\n"
    "pseudo-random values that is effectively as &ldquo;random&rdquo; as true random\n"
    "numbers.  True random numbers, found by measuring random phenomena like\n"
    "atomic decay or atmospheric noise, are available from sources like\n"
    "<em>www.random.org</em> for those for whom PRNGs are not acceptable.":
        "尽管理论上蒙特卡洛方法以使用真正的随机数为前提，但在实践中，一个编写良好的"
        "伪随机数生成器（PRNG）就已足够。<tt>pbrt</tt> 使用的是一个质量特别高的 PRNG，"
        "它返回的伪随机值序列在效果上与真正的随机数一样&ldquo;随机&rdquo;。真正的随机数"
        "可以通过测量原子衰变、大气噪声之类的随机现象获得，对于无法接受 PRNG 的人，"
        "可以从 <em>www.random.org</em> 等来源获取。",

    "When computing expected values with a\n"
    "uniform distribution, we will drop the subscript <i>p</i> from E<sub><i>p</i></sub>.":
        "在用均匀分布计算期望值时，我们将省略 E<sub><i>p</i></sub> 中的下标 <i>p</i>。",

    "As a technical note, it is possible for an\n"
    "estimator with infinite variance to be unbiased but not consistent.  Such\n"
    "estimators do not generally come up in rendering, however.":
        "从技术上说，方差无穷的估计量可以是无偏的，但却不是一致的。"
        "不过，这类估计量在渲染中通常不会出现。",

    "See Veach (1997) for a derivation of this result.":
        "该结果的推导见 Veach (1997)。",

    "We will generally assume that <i>f(x) &ge; 0</i>; if it is\n"
    "negative, we might set <i>p(x)</i> &prop; |<i>f(x)</i>|. See the &ldquo;Further Reading&rdquo;\n"
    "section for more discussion of this topic.":
        "我们通常假定 <i>f(x) &ge; 0</i>；若它为负值，可以令 <i>p(x)</i> &prop; "
        "|<i>f(x)</i>|。关于这一话题的更多讨论，参见&ldquo;延伸阅读&rdquo;一节。",

    "Note that the definition of variance in\n"
    "Equation&nbsp;(2.8) does not preclude computing the\n"
    "variance of a function itself.":
        "注意，式&nbsp;(2.8) 中方差的定义并不排斥计算函数本身方差的做法。",

    "In general, the lower limit of integration\n"
    "should be -&infin;, although if <i>p(x)</i> = 0 for <i>x</i> &lt; 0, this equation\n"
    "is equivalent.":
        "一般而言，积分下限应取 -&infin;；不过若当 <i>x</i> &lt; 0 时 <i>p(x)</i> = 0，"
        "则本式与之等价。",
}


WRAPPED_FOOTNOTES = {
    marking.collapse_ws(text).strip(): zh for text, zh in FOOTNOTES.items()
}


MARKED_FOOTNOTES = {
    "The following argument applies equivalently to computing the value as {0}.":
        "若按 {0} 的形式求值，下面的论证同样适用。",
    "Note that these are coefficients to the equation {0} and not {1}, {2}, and {3} plane coefficients.":
        "这些是方程 {0} 的系数，与平面系数 {1}、{2} 和 {3} 含义不同。",
    "Note that this is a different usage of {0} than in earlier chapters when it was used for the "
    "parametric coordinate along the width of a curve.":
        "注意，{0} 的含义在此处有所变化，前面章节用它表示沿曲线宽度方向的参数坐标。",
}


def lookup(text):
    """Chinese for an extracted string, or None if unknown."""
    if text in CHROME:
        return CHROME[text]
    if text in FOOTNOTES:
        return FOOTNOTES[text]
    wrapped = marking.collapse_ws(text).strip()
    if wrapped in WRAPPED_FOOTNOTES:
        return WRAPPED_FOOTNOTES[wrapped]
    if " / " in text:
        section = text.split(" / ")
        if all(part in CHROME for part in section):
            return " / ".join(CHROME[part] for part in section)
    if text.startswith("(Previous: ") and text.endswith(")"):
        title = CHROME.get(text[len("(Previous: "):-1])
        if title is not None:
            return "（上一页：%s）" % title
    if "<svg" in text:
        marked, tags = marking.mark(text)
        if marked in MARKED_FOOTNOTES:
            return marking.decode(MARKED_FOOTNOTES[marked], tags)
    return None


def translate_page_strings(data):
    """Fill data["zh_strings"] from the tables; return the untranslated keys."""
    zh = {}
    missing = {}
    for key, value in data["strings"].items():
        translated = lookup(value)
        if translated is not None:
            zh[key] = translated
        else:
            missing[key] = value
    data["zh_strings"] = zh
    return missing
