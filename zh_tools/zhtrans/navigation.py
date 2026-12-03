"""The contents page and index redirect for the Chinese edition.

The Chinese edition covers part of the book, so the contents page lists the
translated chapters in Chinese and everything else in English, pointing at
the original site.  The chapter list is derived from layout.PAGES so it stays
in step with what is actually translated.
"""
import os
import posixpath
import re

from . import io
from . import layout

# Chinese titles for the translated sections, keyed by page.
SECTION_TITLES = {
    "Preface.html": "前言",
    "Preface/Further_Reading.html": "延伸阅读",
    "Introduction.html": "1 引言",
    "Introduction/Literate_Programming.html": "1.1 文学式编程",
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html":
        "1.2 照片级真实感渲染与光线追踪算法",
    "Introduction/pbrt_System_Overview.html": "1.3 pbrt：系统概述",
    "Introduction/How_to_Proceed_through_This_Book.html": "1.4 如何阅读本书",
    "Introduction/Using_and_Understanding_the_Code.html": "1.5 使用与理解代码",
    "Introduction/A_Brief_History_of_Physically_Based_Rendering.html":
        "1.6 基于物理的渲染简史",
    "Introduction/Further_Reading.html": "延伸阅读",
    "Introduction/Exercises.html": "习题",
    "Monte_Carlo_Integration.html": "2 蒙特卡洛积分",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": "2.1 蒙特卡洛：基础",
    "Monte_Carlo_Integration/Improving_Efficiency.html": "2.2 提高效率",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html":
        "2.3 使用逆变换法采样",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html":
        "2.4 分布之间的变换",
    "Monte_Carlo_Integration/Further_Reading.html": "延伸阅读",
    "Monte_Carlo_Integration/Exercises.html": "习题",
    "Geometry_and_Transformations.html": "3 几何与变换",
    "Geometry_and_Transformations/Coordinate_Systems.html": "3.1 坐标系",
    "Geometry_and_Transformations/n-Tuple_Base_Classes.html": "3.2 n 元组基类",
    "Geometry_and_Transformations/Vectors.html": "3.3 向量",
    "Geometry_and_Transformations/Points.html": "3.4 点",
    "Geometry_and_Transformations/Normals.html": "3.5 法线",
    "Geometry_and_Transformations/Rays.html": "3.6 光线",
    "Geometry_and_Transformations/Bounding_Boxes.html": "3.7 包围盒",
    "Geometry_and_Transformations/Spherical_Geometry.html": "3.8 球面几何",
    "Geometry_and_Transformations/Transformations.html": "3.9 变换",
    "Geometry_and_Transformations/Applying_Transformations.html": "3.10 应用变换",
    "Geometry_and_Transformations/Interactions.html": "3.11 交互",
    "Geometry_and_Transformations/Further_Reading.html": "延伸阅读",
    "Geometry_and_Transformations/Exercises.html": "习题",
    "Radiometry,_Spectra,_and_Color.html": "4 辐射度量学、光谱与颜色",
    "Radiometry,_Spectra,_and_Color/Radiometry.html": "4.1 辐射度量学",
    "Radiometry,_Spectra,_and_Color/Working_with_Radiometric_Integrals.html": "4.2 辐射度量积分的计算",
    "Radiometry,_Spectra,_and_Color/Surface_Reflection.html": "4.3 表面反射",
    "Radiometry,_Spectra,_and_Color/Light_Emission.html": "4.4 光的发射",
    "Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html": "4.5 表示光谱分布",
    "Radiometry,_Spectra,_and_Color/Color.html": "4.6 颜色",
    "Radiometry,_Spectra,_and_Color/Further_Reading.html": "延伸阅读",
    "Radiometry,_Spectra,_and_Color/Exercises.html": "习题",
    "Cameras_and_Film.html": "5 相机与胶片",
    "Cameras_and_Film/Camera_Interface.html": "5.1 相机接口",
    "Cameras_and_Film/Projective_Camera_Models.html": "5.2 投影相机模型",
    "Cameras_and_Film/Spherical_Camera.html": "5.3 球面相机",
    "Cameras_and_Film/Film_and_Imaging.html": "5.4 胶片与成像",
    "Cameras_and_Film/Further_Reading.html": "延伸阅读",
    "Cameras_and_Film/Exercises.html": "习题",
    "Shapes.html": "6 形状",
    "Shapes/Basic_Shape_Interface.html": "6.1 基本形状接口",
    "Shapes/Spheres.html": "6.2 球面",
    "Shapes/Cylinders.html": "6.3 圆柱面",
    "Shapes/Disks.html": "6.4 圆盘",
    "Shapes/Triangle_Meshes.html": "6.5 三角网格",
    "Shapes/Bilinear_Patches.html": "6.6 双线性曲面片",
    "Shapes/Curves.html": "6.7 曲线",
    "Shapes/Managing_Rounding_Error.html": "6.8 处理舍入误差",
    "Shapes/Further_Reading.html": "延伸阅读",
    "Shapes/Exercises.html": "习题",
    "Primitives_and_Intersection_Acceleration.html": "7 图元与求交加速",
    "Primitives_and_Intersection_Acceleration/Primitive_Interface_and_Geometric_Primitives.html":
        "7.1 图元接口与几何图元",
    "Primitives_and_Intersection_Acceleration/Aggregates.html": "7.2 聚合体",
    "Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies.html": "7.3 包围体层次结构",
    "Primitives_and_Intersection_Acceleration/Further_Reading.html": "延伸阅读",
    "Primitives_and_Intersection_Acceleration/Exercises.html": "习题",
    "Sampling_and_Reconstruction.html": "8 采样与重建",
    "Sampling_and_Reconstruction/Sampling_Theory.html": "8.1 采样理论",
    "Sampling_and_Reconstruction/Sampling_and_Integration.html": "8.2 采样与积分",
    "Sampling_and_Reconstruction/Sampling_Interface.html": "8.3 采样接口",
    "Sampling_and_Reconstruction/Independent_Sampler.html": "8.4 独立采样器",
    "Sampling_and_Reconstruction/Stratified_Sampler.html": "8.5 分层采样器",
    "Sampling_and_Reconstruction/Halton_Sampler.html": "8.6 Halton 采样器",
    "Sampling_and_Reconstruction/Sobol_Samplers.html": "8.7 Sobol 采样器",
    "Sampling_and_Reconstruction/Image_Reconstruction.html": "8.8 图像重建",
    "Sampling_and_Reconstruction/Further_Reading.html": "延伸阅读",
    "Sampling_and_Reconstruction/Exercises.html": "习题",
    "Reflection_Models.html": "9 反射模型",
    "Reflection_Models/BSDF_Representation.html": "9.1 BSDF 表示",
    "Reflection_Models/Diffuse_Reflection.html": "9.2 漫反射",
    "Reflection_Models/Specular_Reflection_and_Transmission.html": "9.3 镜面反射与透射",
    "Reflection_Models/Conductor_BRDF.html": "9.4 导体 BRDF",
    "Reflection_Models/Dielectric_BSDF.html": "9.5 电介质 BSDF",
    "Reflection_Models/Roughness_Using_Microfacet_Theory.html": "9.6 用微表面理论描述粗糙度",
    "Reflection_Models/Rough_Dielectric_BSDF.html": "9.7 粗糙电介质 BSDF",
    "Reflection_Models/Measured_BSDFs.html": "9.8 实测 BSDF",
    "Reflection_Models/Scattering_from_Hair.html": "9.9 毛发散射",
    "Reflection_Models/Further_Reading.html": "延伸阅读",
    "Reflection_Models/Exercises.html": "习题",
    "Textures_and_Materials.html": "10 纹理与材质",
    "Textures_and_Materials/Texture_Sampling_and_Antialiasing.html": "10.1 纹理采样与抗锯齿",
    "Textures_and_Materials/Texture_Coordinate_Generation.html": "10.2 生成纹理坐标",
    "Textures_and_Materials/Texture_Interface_and_Basic_Textures.html": "10.3 纹理接口与基本纹理",
    "Textures_and_Materials/Image_Texture.html": "10.4 图像纹理",
    "Textures_and_Materials/Material_Interface_and_Implementations.html": "10.5 材质接口与实现",
    "Textures_and_Materials/Further_Reading.html": "延伸阅读",
    "Textures_and_Materials/Exercises.html": "习题",
    "Volume_Scattering.html": "11 体积散射",
    "Volume_Scattering/Volume_Scattering_Processes.html": "11.1 体积散射过程",
    "Volume_Scattering/Transmittance.html": "11.2 透射率",
    "Volume_Scattering/Phase_Functions.html": "11.3 相函数",
    "Volume_Scattering/Media.html": "11.4 介质",
    "Volume_Scattering/Further_Reading.html": "延伸阅读",
    "Volume_Scattering/Exercises.html": "习题",
    "Light_Sources.html": "12 光源",
    "Light_Sources/Light_Interface.html": "12.1 光源接口",
    "Light_Sources/Point_Lights.html": "12.2 点光源",
    "Light_Sources/Distant_Lights.html": "12.3 远距离光源",
    "Light_Sources/Area_Lights.html": "12.4 面光源",
    "Light_Sources/Infinite_Area_Lights.html": "12.5 无限面光源",
    "Light_Sources/Light_Sampling.html": "12.6 光源采样",
    "Light_Sources/Further_Reading.html": "延伸阅读",
    "Light_Sources/Exercises.html": "习题",
    "Light_Transport_I_Surface_Reflection.html": "13 光传输 I：表面反射",
    "Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation.html": "13.1 光传输方程",
    "Light_Transport_I_Surface_Reflection/Path_Tracing.html": "13.2 路径追踪",
    "Light_Transport_I_Surface_Reflection/A_Simple_Path_Tracer.html": "13.3 简单路径追踪器",
    "Light_Transport_I_Surface_Reflection/A_Better_Path_Tracer.html": "13.4 改进的路径追踪器",
    "Light_Transport_I_Surface_Reflection/Further_Reading.html": "延伸阅读",
    "Light_Transport_I_Surface_Reflection/Exercises.html": "习题",
    "Light_Transport_II_Volume_Rendering.html": "14 光传输 II：体积渲染",
    "Light_Transport_II_Volume_Rendering/The_Equation_of_Transfer.html": "14.1 传输方程",
    "Light_Transport_II_Volume_Rendering/Volume_Scattering_Integrators.html": "14.2 体积散射积分器",
    "Light_Transport_II_Volume_Rendering/Scattering_from_Layered_Materials.html": "14.3 分层材质的散射",
    "Light_Transport_II_Volume_Rendering/Further_Reading.html": "延伸阅读",
    "Light_Transport_II_Volume_Rendering/Exercises.html": "习题",
    "Wavefront_Rendering_on_GPUs.html": "15 GPU 上的波前渲染",
    "Wavefront_Rendering_on_GPUs/Mapping_Path_Tracing_to_the_GPU.html": "15.1 将路径追踪映射到 GPU",
    "Wavefront_Rendering_on_GPUs/Implementation_Foundations.html": "15.2 实现基础",
    "Wavefront_Rendering_on_GPUs/Path_Tracer_Implementation.html": "15.3 路径追踪器的实现",
    "Wavefront_Rendering_on_GPUs/Further_Reading.html": "延伸阅读",
    "Wavefront_Rendering_on_GPUs/Exercises.html": "习题",
    "Retrospective_and_the_Future.html": "16 回顾与展望",
    "Retrospective_and_the_Future/pbrt_over_the_Years.html": "16.1 pbrt 的演进",
    "Retrospective_and_the_Future/Design_Alternatives.html": "16.2 其他设计方案",
    "Retrospective_and_the_Future/Emerging_Topics.html": "16.3 新兴课题",
    "Retrospective_and_the_Future/The_Future.html": "16.4 未来",
    "Retrospective_and_the_Future/Conclusion.html": "16.5 结语",
    "Retrospective_and_the_Future/Further_Reading.html": "延伸阅读",
    "Sampling_Algorithms.html": "A 采样算法",
    "Sampling_Algorithms/The_Alias_Method.html": "A.1 别名法",
    "Sampling_Algorithms/Reservoir_Sampling.html": "A.2 蓄水池采样",
    "Sampling_Algorithms/The_Rejection_Method.html": "A.3 拒绝采样法",
    "Sampling_Algorithms/Sampling_1D_Functions.html": "A.4 一维函数采样",
    "Sampling_Algorithms/Sampling_Multidimensional_Functions.html": "A.5 多维函数采样",
    "Sampling_Algorithms/Further_Reading.html": "延伸阅读",
    "Sampling_Algorithms/Exercises.html": "习题",
    "Utilities.html": "B 实用工具",
    "Utilities/System_Startup,_Cleanup,_and_Options.html": "B.1 系统启动、清理与选项",
    "Utilities/Mathematical_Infrastructure.html": "B.2 数学基础设施",
    "Utilities/User_Interaction.html": "B.3 用户交互",
    "Utilities/Containers_and_Memory_Management.html": "B.4 容器与内存管理",
    "Utilities/Images.html": "B.5 图像",
    "Utilities/Parallelism.html": "B.6 并行计算",
    "Utilities/Statistics.html": "B.7 统计",
    "Utilities/Further_Reading.html": "延伸阅读",
    "Utilities/Exercises.html": "习题",
    "Processing_the_Scene_Description.html": "C 处理场景描述",
    "Processing_the_Scene_Description/Tokenizing_and_Parsing.html": "C.1 词法分析与语法解析",
    "Processing_the_Scene_Description/Managing_the_Scene_Description.html": "C.2 管理场景描述",
    "Processing_the_Scene_Description/BasicScene_and_Final_Object_Creation.html": "C.3 BasicScene 与最终对象的创建",
    "Processing_the_Scene_Description/Adding_New_Object_Implementations.html": "C.4 添加新的对象实现",
    "Processing_the_Scene_Description/Further_Reading.html": "延伸阅读",
    "Processing_the_Scene_Description/Exercises.html": "习题",
}

# Back matter available in the original English edition.
ENGLISH_BACK_MATTER = [
    ("/4ed/References.html", "References"),
    ("/4ed/Index_of_Fragments.html", "Index of Fragments"),
    ("/4ed/Index_of_Identifiers.html", "Index of Identifiers"),
]

HEAD = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
<link rel="stylesheet" href="/fonts.css">
<link rel="stylesheet" href="/4ed-zh/pbrstyle.css">
<link rel="stylesheet" href="/fontawesome-free-5.15.3-web/css/all.css">
<link rel="stylesheet" href="/bootstrap.min.css">
<title>Physically Based Rendering 中文版</title>
</head>
<body>

<nav class="fixed-top-lg-navbar navbar navbar-expand bg-light navbar-light">
  <ul class="nav navbar-nav">
    <a class="navbar-brand" href="/4ed-zh/contents.html"><img src="/4ed/pbr.jpg" width=25 height=25></a>
    <li class="nav-item"><a class="nav-link" href="/4ed-zh/contents.html">Physically Based Rendering（中文）</a></li>
  </ul>
</nav>

<div class="maincontainer">
<div class="container-fluid">

<div class="jumbotron jumbotron-fluid bg-cover-100 opener-image" style="background-image: url('/4ed/openers/watercolor-camera-10-crop.jpg'); background-position: center;">
</div>

<div class="row">
<div class="col-md-1 col-lg-2 leftcolumn">

</div>
<div class="col-md-10 col-lg-8 pretext-layout-root">
<h1>目录</h1>
<p>本目录列出已译出的章节；其余各章标题保留英文，链接指向英文原版页面。</p>
<ul style="list-style:none;">
"""

FOOT = """</ul>
</div> <!-- col-md-10 col-lg-8 -->
<div class="col-md-1 col-lg-2">

</div> <!-- col-md-1 col-lg-2 -->
</div>  <!-- row -->

</div>  <!-- container-fluid -->
</div>  <!-- maincontainer -->

<nav class="navbar navbar-expand-md bg-light navbar-light">
<div class="container-fluid">
  <span class="navbar-text"><i>Physically Based Rendering: From Theory To Implementation</i>,<br>
<a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">&copy; 2004-2023</a> Matt Pharr、Wenzel Jakob、Greg Humphreys 著。<br>
译文基于 <a href="https://pbr-book.org">pbr-book.org</a> 第 4 版在线版（CC BY-NC-ND 4.0）。</span>
</div>
</nav>

</body>
</html>
"""

INDEX = ('<html><head><meta charset="utf-8">'
         '<meta http-equiv="refresh" content="0; URL=\'contents.html\'">'
         "<title>Physically Based Rendering（中文）</title></head></html>")

TOP_LEVEL_RE = re.compile(r"^[^/]+\.html$")


def translated_tree():
    """Group translated pages by their chapter, preserving book order."""
    chapters = []
    for page in layout.PAGES:
        if TOP_LEVEL_RE.match(page):
            chapters.append((page, []))
        elif chapters:
            chapters[-1][1].append(page)
    return chapters


def render_contents():
    lines = [HEAD]
    for chapter, sections in translated_tree():
        lines.append('<li><a href="%s">%s</a></li>\n'
                     % (chapter, SECTION_TITLES.get(chapter, chapter)))
        lines.append('<ul style="list-style:none;">\n')
        for section in sections:
            lines.append('<li><a href="%s">%s</a></li>\n'
                         % (section, SECTION_TITLES.get(section, section)))
        lines.append("</ul>\n")
    lines.append("</ul>\n")

    lines.append('<h2>其他章节（英文原版）</h2>\n<ul style="list-style:none;">\n')
    for href, title in ENGLISH_BACK_MATTER:
        lines.append('<li><a href="%s">%s</a></li>\n' % (href, title))
    lines.append("</ul>\n\n")
    lines.append(FOOT)
    return "".join(lines)


def write_all():
    os.makedirs(layout.DST, exist_ok=True)
    contents = io.write_text(os.path.join(layout.DST, "contents.html"),
                             render_contents())
    index = io.write_text(os.path.join(layout.DST, "index.html"), INDEX)
    return [contents, index]
