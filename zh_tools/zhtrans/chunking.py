"""Chunking: slice a page's units into translator-sized batches.

A chunk is the unit of *work assignment*, not of storage: translations still
land in the per-page unit file once imported.  Each chunk gets

    work/chunks/<name>.txt        English units + glossary + placeholder hints
    work/chunks/<name>.ids.json   the unit ids the chunk covers

and translators write `work/chunks/<name>.zh.json`, which `importer` merges
back.  Splitting is data, not code, so a new page only needs an entry in
SPLITS (or, for small pages, nothing at all — they become a single chunk).
"""
import os
import re

from . import extract
from . import layout


def _fixed_spans(prefix, units, size=20):
    """Give consecutive assignments stable names for a source snapshot."""
    return [
        (f"{prefix}-{i:02d}", (start, start + size if start + size < units else None))
        for i, start in enumerate(range(0, units, size), 1)
    ]


# page -> [(chunk name, (first unit, last unit))].  A None range means "all".
# Ranges are tuned to roughly 1000-1500 English words per chunk.
SPLITS = {
    "Preface.html": [
        ("p01", (0, 28)), ("p02", (28, 60)), ("p03", (60, None)),
    ],
    "Preface/Further_Reading.html": [("p04", None)],
    "Introduction.html": [("p05", None)],
    "Introduction/Literate_Programming.html": [("p06", None)],
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html": [
        ("p07", (0, 33)), ("p08", (33, None)),
    ],
    "Introduction/pbrt_System_Overview.html": [
        ("p09", (0, 32)), ("p10", (32, 64)),
        ("p11", (64, 96)), ("p12", (96, None)),
    ],
    "Introduction/How_to_Proceed_through_This_Book.html": [("p13", None)],
    "Introduction/Using_and_Understanding_the_Code.html": [
        ("p14", (0, 33)), ("p15", (33, None)),
    ],
    "Introduction/A_Brief_History_of_Physically_Based_Rendering.html": [("p16", None)],
    "Introduction/Further_Reading.html": [("p17", (0, 40)), ("p18", (40, None))],
    "Introduction/Exercises.html": [("p19", None)],
    # chapter 2 was translated before the book-order pages; keep its names
    "Monte_Carlo_Integration.html": [("c01", None)],
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": [
        ("c02", (0, 30)), ("c03", (30, None)),
    ],
    "Monte_Carlo_Integration/Improving_Efficiency.html": [
        ("c04", (0, 36)), ("c05", (36, None)),
    ],
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html": [("c06", None)],
    "Monte_Carlo_Integration/Transforming_between_Distributions.html": [("c07", None)],
    "Monte_Carlo_Integration/Further_Reading.html": [("c08", None)],
    "Monte_Carlo_Integration/Exercises.html": [("c09", None)],
    "Geometry_and_Transformations.html": [("g01", None)],
    "Geometry_and_Transformations/Coordinate_Systems.html": [("g02", None)],
    "Geometry_and_Transformations/n-Tuple_Base_Classes.html": [("g03", None)],
    "Geometry_and_Transformations/Vectors.html": [("g04", (0, 24)), ("g05", (24, None))],
    "Geometry_and_Transformations/Points.html": [("g06", None)],
    "Geometry_and_Transformations/Normals.html": [("g07", None)],
    "Geometry_and_Transformations/Rays.html": [("g08", None)],
    "Geometry_and_Transformations/Bounding_Boxes.html": [("g09", None)],
    "Geometry_and_Transformations/Spherical_Geometry.html": [
        ("g10", (0, 30)), ("g11", (30, 60)), ("g12", (60, None)),
    ],
    "Geometry_and_Transformations/Transformations.html": [
        ("g13", (0, 32)), ("g14", (32, 61)), ("g15", (61, None)),
    ],
    "Geometry_and_Transformations/Applying_Transformations.html": [("g16", None)],
    "Geometry_and_Transformations/Interactions.html": [("g17", None)],
    "Geometry_and_Transformations/Further_Reading.html": [("g18", None)],
    "Geometry_and_Transformations/Exercises.html": [("g19", None)],
    "Radiometry,_Spectra,_and_Color.html": [("r01", None)],
    "Radiometry,_Spectra,_and_Color/Radiometry.html": [
        ("r02", (0, 23)), ("r03", (23, 45)), ("r04", (45, 62)),
        ("r05", (62, 85)), ("r06", (85, None)),
    ],
    "Radiometry,_Spectra,_and_Color/Working_with_Radiometric_Integrals.html": [("r07", None)],
    "Radiometry,_Spectra,_and_Color/Surface_Reflection.html": [("r08", None)],
    "Radiometry,_Spectra,_and_Color/Light_Emission.html": [
        ("r09", (0, 19)), ("r10", (19, None)),
    ],
    "Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html": [
        ("r11", (0, 22)), ("r12", (22, 46)), ("r13", (46, None)),
    ],
    "Radiometry,_Spectra,_and_Color/Color.html": [
        ("r14", (0, 22)), ("r15", (22, 46)), ("r16", (46, 71)),
        ("r17", (71, 93)), ("r18", (93, 111)), ("r19", (111, 129)),
        ("r20", (129, None)),
    ],
    "Radiometry,_Spectra,_and_Color/Further_Reading.html": [
        ("r21", (0, 24)), ("r22", (24, None)),
    ],
    "Radiometry,_Spectra,_and_Color/Exercises.html": [("r23", None)],
    "Cameras_and_Film.html": [("f01", None)],
    "Cameras_and_Film/Camera_Interface.html": [
        ("f02", (0, 18)), ("f03", (18, 34)), ("f04", (34, None)),
    ],
    "Cameras_and_Film/Projective_Camera_Models.html": [
        ("f05", (0, 16)), ("f06", (16, 34)), ("f07", (34, 53)),
        ("f08", (53, None)),
    ],
    "Cameras_and_Film/Spherical_Camera.html": [("f09", None)],
    "Cameras_and_Film/Film_and_Imaging.html": [
        ("f10", (0, 18)), ("f11", (18, 36)), ("f12", (36, 56)),
        ("f13", (56, 73)), ("f14", (73, 92)), ("f15", (92, 110)),
        ("f16", (110, 128)), ("f17", (128, None)),
    ],
    "Cameras_and_Film/Further_Reading.html": [
        ("f18", (0, 22)), ("f19", (22, None)),
    ],
    "Cameras_and_Film/Exercises.html": [("f20", None)],
    "Shapes.html": [("s00", None)],
    "Shapes/Basic_Shape_Interface.html": _fixed_spans("s01", 56),
    "Shapes/Spheres.html": _fixed_spans("s02", 97),
    "Shapes/Cylinders.html": _fixed_spans("s03", 30, size=15),
    "Shapes/Disks.html": _fixed_spans("s04", 27, size=14),
    "Shapes/Triangle_Meshes.html": _fixed_spans("s05", 181, size=19),
    "Shapes/Bilinear_Patches.html": _fixed_spans("s06", 102, size=18),
    "Shapes/Curves.html": _fixed_spans("s07", 66, size=17),
    "Shapes/Managing_Rounding_Error.html": _fixed_spans("s08", 242),
    "Shapes/Further_Reading.html": [
        ("s09-01", (0, 14)), ("s09-02", (14, 31)), ("s09-bib", (31, None)),
    ],
    "Shapes/Exercises.html": _fixed_spans("s10", 26, size=9),
    "Primitives_and_Intersection_Acceleration.html": [("i00", None)],
    "Primitives_and_Intersection_Acceleration/Primitive_Interface_and_Geometric_Primitives.html":
        _fixed_spans("i01", 40, size=14),
    "Primitives_and_Intersection_Acceleration/Aggregates.html": [("i02", None)],
    "Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies.html":
        _fixed_spans("i03", 130, size=17),
    "Primitives_and_Intersection_Acceleration/Further_Reading.html": [
        ("i04-01", (0, 16)), ("i04-02", (16, 32)), ("i04-03", (32, 49)),
        ("i04-bib", (49, None)),
    ],
    "Primitives_and_Intersection_Acceleration/Exercises.html":
        _fixed_spans("i05", 14, size=7),
    "Sampling_and_Reconstruction.html": [("m00", None)],
    "Sampling_and_Reconstruction/Sampling_Theory.html": _fixed_spans("m01", 116),
    "Sampling_and_Reconstruction/Sampling_and_Integration.html": _fixed_spans("m02", 60),
    "Sampling_and_Reconstruction/Sampling_Interface.html": [("m03", None)],
    "Sampling_and_Reconstruction/Independent_Sampler.html": [("m04", None)],
    "Sampling_and_Reconstruction/Stratified_Sampler.html": _fixed_spans("m05", 25, size=13),
    "Sampling_and_Reconstruction/Halton_Sampler.html": _fixed_spans("m06", 122, size=21),
    "Sampling_and_Reconstruction/Sobol_Samplers.html": _fixed_spans("m07", 102, size=18),
    "Sampling_and_Reconstruction/Image_Reconstruction.html": _fixed_spans("m08", 78),
    "Sampling_and_Reconstruction/Further_Reading.html": [
        ("m09-01", (0, 15)), ("m09-02", (15, 30)), ("m09-03", (30, 45)),
        ("m09-bib", (45, None)),
    ],
    "Sampling_and_Reconstruction/Exercises.html": [("m10", None)],
    "Reflection_Models.html": [("n00", None)],
    "Reflection_Models/BSDF_Representation.html": _fixed_spans("n01", 61),
    "Reflection_Models/Diffuse_Reflection.html": [("n02", None)],
    "Reflection_Models/Specular_Reflection_and_Transmission.html": _fixed_spans("n03", 90),
    "Reflection_Models/Conductor_BRDF.html": [("n04", None)],
    "Reflection_Models/Dielectric_BSDF.html": _fixed_spans("n05", 52),
    "Reflection_Models/Roughness_Using_Microfacet_Theory.html": _fixed_spans("n06", 107),
    "Reflection_Models/Rough_Dielectric_BSDF.html": _fixed_spans("n07", 31),
    "Reflection_Models/Measured_BSDFs.html": _fixed_spans("n08", 71),
    "Reflection_Models/Scattering_from_Hair.html": _fixed_spans("n09", 115),
    "Reflection_Models/Further_Reading.html": [
        ("n10-01", (0, 16)), ("n10-02", (16, 32)), ("n10-03", (32, 48)),
        ("n10-04", (48, 62)), ("n10-bib", (62, None)),
    ],
    "Reflection_Models/Exercises.html": [("n11", None)],
    "Textures_and_Materials.html": [("t00", None)],
    "Textures_and_Materials/Texture_Sampling_and_Antialiasing.html": _fixed_spans("t01", 93),
    "Textures_and_Materials/Texture_Coordinate_Generation.html": _fixed_spans("t02", 44),
    "Textures_and_Materials/Texture_Interface_and_Basic_Textures.html": _fixed_spans("t03", 25),
    "Textures_and_Materials/Image_Texture.html": _fixed_spans("t04", 64),
    "Textures_and_Materials/Material_Interface_and_Implementations.html": _fixed_spans("t05", 96),
    "Textures_and_Materials/Further_Reading.html": [
        ("t06-01", (0, 19)), ("t06-02", (19, 38)), ("t06-bib", (38, None)),
    ],
    "Textures_and_Materials/Exercises.html": [("t07", None)],
    "Volume_Scattering.html": [("v00", None)],
    "Volume_Scattering/Volume_Scattering_Processes.html": _fixed_spans("v01", 41, size=21),
    "Volume_Scattering/Transmittance.html": _fixed_spans("v02", 45),
    "Volume_Scattering/Phase_Functions.html": _fixed_spans("v03", 31),
    "Volume_Scattering/Media.html": _fixed_spans("v04", 110),
    "Volume_Scattering/Further_Reading.html": [("v05", (0, 19)), ("v05-bib", (19, None))],
    "Volume_Scattering/Exercises.html": [("v06", None)],
    "Light_Sources.html": [("l00", None)],
    "Light_Sources/Light_Interface.html": _fixed_spans("l01", 43, size=22),
    "Light_Sources/Point_Lights.html": _fixed_spans("l02", 54),
    "Light_Sources/Distant_Lights.html": [("l03", None)],
    "Light_Sources/Area_Lights.html": [("l04", None)],
    "Light_Sources/Infinite_Area_Lights.html": _fixed_spans("l05", 72),
    "Light_Sources/Light_Sampling.html": _fixed_spans("l06", 129),
    "Light_Sources/Further_Reading.html": [("l07-01", (0, 15)), ("l07-02", (15, 29)), ("l07-bib", (29, None))],
    "Light_Sources/Exercises.html": [("l08", None)],
    "Light_Transport_I_Surface_Reflection.html": [("x00", None)],
    "Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation.html": _fixed_spans("x01", 62, size=21),
    "Light_Transport_I_Surface_Reflection/Path_Tracing.html": _fixed_spans("x02", 34),
    "Light_Transport_I_Surface_Reflection/A_Simple_Path_Tracer.html": _fixed_spans("x03", 26),
    "Light_Transport_I_Surface_Reflection/A_Better_Path_Tracer.html": _fixed_spans("x04", 77),
    "Light_Transport_I_Surface_Reflection/Further_Reading.html": [
        ("x05-01", (0, 16)), ("x05-02", (16, 32)), ("x05-03", (32, 47)),
        ("x05-bib", (47, None)),
    ],
    "Light_Transport_I_Surface_Reflection/Exercises.html": [("x06", None)],
    "Light_Transport_II_Volume_Rendering.html": [("y00", None)],
    "Light_Transport_II_Volume_Rendering/The_Equation_of_Transfer.html": _fixed_spans("y01", 109),
    "Light_Transport_II_Volume_Rendering/Volume_Scattering_Integrators.html": _fixed_spans("y02", 136),
    "Light_Transport_II_Volume_Rendering/Scattering_from_Layered_Materials.html": _fixed_spans("y03", 98),
    "Light_Transport_II_Volume_Rendering/Further_Reading.html": [
        ("y04-01", (0, 13)), ("y04-02", (13, 26)), ("y04-03", (26, 39)),
        ("y04-bib", (39, None)),
    ],
    "Light_Transport_II_Volume_Rendering/Exercises.html": [("y05", None)],
    "Wavefront_Rendering_on_GPUs.html": [("z00", None)],
    "Wavefront_Rendering_on_GPUs/Mapping_Path_Tracing_to_the_GPU.html": _fixed_spans("z01", 89),
    "Wavefront_Rendering_on_GPUs/Implementation_Foundations.html": _fixed_spans("z02", 66),
    "Wavefront_Rendering_on_GPUs/Path_Tracer_Implementation.html": _fixed_spans("z03", 193),
    "Wavefront_Rendering_on_GPUs/Further_Reading.html": [("z04", (0, 17)), ("z04-bib", (17, None))],
    "Wavefront_Rendering_on_GPUs/Exercises.html": [("z05", None)],
    "Retrospective_and_the_Future.html": [("r16-00", None)],
    "Retrospective_and_the_Future/pbrt_over_the_Years.html": [("r16-01", None)],
    "Retrospective_and_the_Future/Design_Alternatives.html": _fixed_spans("r16-02", 38),
    "Retrospective_and_the_Future/Emerging_Topics.html": _fixed_spans("r16-03", 54),
    "Retrospective_and_the_Future/The_Future.html": [("r16-04", None)],
    "Retrospective_and_the_Future/Conclusion.html": [("r16-05", None)],
    "Retrospective_and_the_Future/Further_Reading.html": [("r16-06", (0, 2)), ("r16-06-bib", (2, None))],
    "Sampling_Algorithms.html": [("ap-a00", None)],
    "Sampling_Algorithms/The_Alias_Method.html": _fixed_spans("ap-a01", 28),
    "Sampling_Algorithms/Reservoir_Sampling.html": [("ap-a02", None)],
    "Sampling_Algorithms/The_Rejection_Method.html": [("ap-a03", None)],
    "Sampling_Algorithms/Sampling_1D_Functions.html": _fixed_spans("ap-a04", 74),
    "Sampling_Algorithms/Sampling_Multidimensional_Functions.html": _fixed_spans("ap-a05", 107),
    "Sampling_Algorithms/Further_Reading.html": [("ap-a06", (0, 11)), ("ap-a06-bib", (11, None))],
    "Sampling_Algorithms/Exercises.html": [("ap-a07", None)],
    "Utilities.html": [("ap-b00", None)],
    "Utilities/System_Startup,_Cleanup,_and_Options.html": [("ap-b01", None)],
    "Utilities/Mathematical_Infrastructure.html": _fixed_spans("ap-b02", 182),
    "Utilities/User_Interaction.html": _fixed_spans("ap-b03", 60),
    "Utilities/Containers_and_Memory_Management.html": _fixed_spans("ap-b04", 70),
    "Utilities/Images.html": _fixed_spans("ap-b05", 102),
    "Utilities/Parallelism.html": _fixed_spans("ap-b06", 105),
    "Utilities/Statistics.html": [("ap-b07", None)],
    "Utilities/Further_Reading.html": [("ap-b08", (0, 15)), ("ap-b08-bib", (15, None))],
    "Utilities/Exercises.html": [("ap-b09", None)],
    "Processing_the_Scene_Description.html": [("ap-c00", None)],
    "Processing_the_Scene_Description/Tokenizing_and_Parsing.html": [("ap-c01", None)],
    "Processing_the_Scene_Description/Managing_the_Scene_Description.html": _fixed_spans("ap-c02", 77),
    "Processing_the_Scene_Description/BasicScene_and_Final_Object_Creation.html": [("ap-c03", None)],
    "Processing_the_Scene_Description/Adding_New_Object_Implementations.html": [("ap-c04", None)],
    "Processing_the_Scene_Description/Further_Reading.html": [("ap-c05", (0, 4)), ("ap-c05-bib", (4, None))],
    "Processing_the_Scene_Description/Exercises.html": [("ap-c06", None)],
}

GLOSSARY = """\
Terminology (use consistently):
  Monte Carlo integration 蒙特卡洛积分        estimator 估计量
  random variable 随机变量                   sample 样本；sampling 采样
  probability mass function (PMF) 概率质量函数
  probability density function (PDF) 概率密度函数
  cumulative distribution function (CDF) 累积分布函数
  expected value 期望值                      variance 方差
  mean squared error (MSE) 均方误差           standard deviation 标准差
  unbiased 无偏的                            consistent 一致的
  integrand 被积函数                         integral 积分
  stratified sampling 分层采样               stratum / strata 层
  importance sampling 重要性采样             multiple importance sampling (MIS) 多重重要性采样
  balance heuristic 平衡启发式               power heuristic 幂启发式
  canonical uniform random variable 规范均匀随机变量
  inversion method 逆变换法                  alias method 别名法
  Jacobian 雅可比式                          marginal density function 边缘密度函数
  conditional probability 条件概率           joint probability 联合概率
  distribution 分布                          light transport 光传输
  rendering 渲染                             ray tracing 光线追踪
  participating media 参与介质               pseudo-random number generator (PRNG) 伪随机数生成器
  ray tracing 光线追踪                       path tracing 路径追踪
  rasterization 光栅化                       shading 着色
  BSDF 双向散射分布函数                      BRDF 双向反射分布函数
  radiance 辐射亮度                          irradiance 辐照度
  scene description 场景描述                 camera 相机   film 胶片
  pixel 像素   noise 噪声                    antialiasing 抗锯齿
  bounding volume hierarchy (BVH) 包围体层次结构
  allocator 分配器   thread 线程             unit test 单元测试
  literate programming 文学式编程            code listing 代码清单
  Figure 图   Equation 式   Section 节   Chapter 章   Table 表
"""

GEOMETRY_GLOSSARY = """\
Geometry terminology:
  coordinate system 坐标系    reference frame 参考系    basis 基
  right-handed 右手    left-handed 左手    orthonormal 标准正交
  n-tuple n 元组    vector 向量    point 点    normal 法线
  dot product 点积    cross product 叉积    norm 范数    normalize 归一化
  ray 光线    ray differential 光线微分    intersection 交点；相交；求交
  bounds 范围；边界    bounding box 包围盒    axis-aligned 轴对齐
  solid angle 立体角    unit sphere 单位球面    direction cone 方向锥
  spherical coordinates 球坐标    spherical triangle 球面三角形
  transform / transformation 变换    translation 平移    rotation 旋转
  scale 缩放    homogeneous coordinates 齐次坐标    quaternion 四元数
  surface interaction 表面交互    medium interaction 介质交互
  shading normal 着色法线    geometric normal 几何法线
"""

RADIOMETRY_GLOSSARY = """\
Radiometry and color terminology:
  radiometry 辐射度量学    photometry 光度学
  radiant energy 辐射能    radiant flux 辐射通量    radiant intensity 辐射强度
  radiance 辐射亮度    irradiance 辐照度    radiant exitance 辐射出射度
  luminous flux 光通量    luminous intensity 发光强度
  luminance 亮度    illuminance 照度    luminous exitance 光出射度
  projected solid angle 投影立体角    incident 入射    exitant 出射
  spectral distribution 光谱分布    wavelength 波长    spectral rendering 光谱渲染
  spectral power distribution 光谱功率分布    illuminant 照明体    blackbody 黑体
  color-matching function 颜色匹配函数    tristimulus value 三刺激值
  chromaticity 色度    color space 色彩空间    gamut 色域
  white point 白点    metamerism 同色异谱    metamer 同色异谱色
  primary 原色    reflectance 反射率    transmittance 透射率
  BRDF 双向反射分布函数    BTDF 双向透射分布函数
  BSSRDF 双向表面散射反射分布函数
"""

CAMERA_GLOSSARY = """\
Camera and film terminology:
  camera space 相机空间    camera-world space 相机世界空间    rendering space 渲染空间
  screen space 屏幕空间    raster space 光栅空间    normalized device coordinates 归一化设备坐标
  projective camera 投影相机    orthographic camera 正交相机    perspective camera 透视相机
  pinhole camera 针孔相机    spherical camera 球面相机    thin lens model 薄透镜模型
  field of view 视场角    aperture 光圈    aperture diameter 光圈直径
  focal length 焦距    focus distance 对焦距离    focal plane 焦平面
  depth of field 景深    defocus blur 离焦模糊    circle of confusion 弥散圆
  shutter 快门    exposure 曝光    exposure time 曝光时间
  sensor 传感器    sensor response 传感器响应    measurement equation 测量方程
  chromatic adaptation 色适应    white balance 白平衡    color chart 色卡
  reconstruction filter 重建滤波器    filter weight 滤波权重
  film 胶片    film plane 胶片平面    pixel sample 像素样本    image patch 图像块
  equirectangular mapping 等距圆柱映射    equal-area mapping 等面积映射
  denoising 去噪    ray differential 光线微分    radiance 辐射亮度    luminance 亮度
"""

SHAPE_GLOSSARY = """\
Shape terminology:
  shape 形状    geometric primitive 几何图元    parametric surface 参数曲面
  object space 物体空间    rendering space 渲染空间    world space 世界空间
  ray intersection 光线求交    intersection point 交点    bounds 包围盒
  slab 平行平面夹层    ray origin 光线原点    ray parameter 光线参数
  quadratic equation 二次方程    discriminant 判别式    quadric 二次曲面
  clipping 裁剪    partial sphere 球面片    radius 半径
  triangle mesh 三角网格    barycentric coordinates 重心坐标
  vertex ordering 顶点顺序    watertight 水密    edge function 边函数
  bilinear patch 双线性曲面片    Bezier curve Bézier 曲线
  surface interaction 表面交互    geometric normal 几何法线    shading normal 着色法线
  rounding error 舍入误差    floating-point 浮点    interval arithmetic 区间算术
  error bound 误差界    machine epsilon 机器精度    ulp 末位单位
  significand 有效数    exponent 指数    subnormal 次正规数
  overflow 上溢    underflow 下溢    robust 稳健
"""

ACCELERATION_GLOSSARY = """\
Primitive and acceleration terminology:
  primitive 图元    geometric primitive 几何图元    aggregate 聚合体
  object instancing 物体实例化    animated transform 动画变换
  intersection acceleration 求交加速    acceleration structure 加速结构
  bounding volume hierarchy (BVH) 包围体层次结构    bounding box 包围盒
  object subdivision 物体划分    spatial subdivision 空间划分
  node 节点    interior node 内部节点    leaf node 叶节点
  traversal 遍历    split 划分    split plane 划分平面    bucket 桶
  centroid 质心    surface area heuristic (SAH) 表面积启发式
  linear BVH (LBVH) 线性 BVH    HLBVH 层次线性 BVH
  treelet 小型子树    radix sort 基数排序    Morton code Morton 编码
  depth-first traversal 深度优先遍历    axis-aligned 轴对齐
  packet traversal 光线包遍历    mailboxing 邮箱技术
"""

SAMPLING_GLOSSARY = """\
Sampling terminology:
  sample 样本    sampling 采样    sampler 采样器    pixel sample 像素样本
  independent sampling 独立采样    stratified sampling 分层采样    jitter 抖动
  sampling rate 采样率    undersampling 欠采样    aliasing 混叠    antialiasing 抗锯齿
  signal 信号    band-limited 带限    Nyquist frequency Nyquist 频率
  impulse 冲激    impulse train 冲激序列    delta distribution δ 分布
  Fourier transform Fourier 变换    frequency domain 频域    power spectrum 功率谱
  power spectral density (PSD) 功率谱密度    blue noise 蓝噪声    white noise 白噪声
  discrepancy 差异度    low-discrepancy sequence 低差异序列
  quasi-Monte Carlo (QMC) 拟蒙特卡洛    radical inverse 基反演函数
  permutation 置换    scrambling 扰码    Owen scrambling Owen 扰码
  digital net 数字网    elementary interval 基本区间    generating matrix 生成矩阵
  reconstruction 重建    convolution 卷积    separable 可分离
  box filter 盒式滤波器    triangle filter 三角形滤波器
  Gaussian filter Gaussian 滤波器    Mitchell filter Mitchell 滤波器
"""

# Placeholder payload hints, so a translator knows what {0} stands for.
_SVG_SUBSTITUTIONS = (
    ("left-parenthesis", "("), ("right-parenthesis", ")"),
    ("left-bracket", "["), ("right-bracket", "]"),
    ("StartFraction", "frac"), (" Over ", "/"), ("EndFraction", ""),
    ("sigma-summation", "sum"), ("Underscript", "_"), ("Overscript", "^"),
    ("Endscripts", ""), ("almost-equals", "~="), ("period", "."),
    ("comma", ","), ("greater-than-or-equal-to", ">="),
    ("less-than-or-equal-to", "<="), ("element-of", "in"), ("normal", ""),
)


REFLECTION_GLOSSARY = """\
Reflection Models terminology:
  diffuse reflection 漫反射                  Lambertian model Lambert 模型
  glossy specular 有光泽的镜面反射            perfect specular 理想镜面
  retroreflection 逆反射                     grazing angle 掠射角
  index of refraction 折射率                  total internal reflection 全内反射
  dielectric 电介质                          conductor 导体
  microfacet 微面元                          microfacet theory 微表面理论
  normal distribution function 法线分布函数   masking–shadowing function 遮蔽-阴影函数
  Fresnel reflectance Fresnel 反射率         Fresnel equations Fresnel 方程
  longitudinal 纵向                          azimuthal 方位角方向
"""


TEXTURE_GLOSSARY = """\
Textures and Materials terminology:
  texel 纹素                                texture coordinates 纹理坐标
  ray differential 光线微分                  noise function 噪声函数
  image pyramid 图像金字塔                    MIP map MIP 贴图
  elliptical weighted average 椭圆加权平均     wrap mode 环绕模式
  anisotropic filtering 各向异性滤波           bilinear interpolation 双线性插值
  bump mapping 凹凸贴图                       normal mapping 法线贴图
  displacement mapping 置换贴图                coated diffuse 覆层漫反射
"""


VOLUME_GLOSSARY = """\
Volume Scattering terminology:
  participating medium 参与介质             volume scattering 体积散射
  absorption coefficient 吸收系数           scattering coefficient 散射系数
  extinction coefficient 消光系数           transmittance 透射率
  in-scattering 内散射                       out-scattering 外散射
  phase function 相函数                      single-scattering albedo 单次散射反照率
  null scattering 零散射                    majorant 上界
  delta tracking delta 追踪                 ratio tracking 比率追踪
  homogeneous medium 均匀介质                heterogeneous medium 非均匀介质
"""


LIGHT_GLOSSARY = """\
Light Sources terminology:
  point light 点光源                       spotlight 聚光灯
  distant light 远距离光源                  directional light 方向光源
  area light 面光源                        infinite area light 无限面光源
  image-based lighting 基于图像的照明        environment map 环境贴图
  portal 门户                             portal sampling 门户采样
  light bounds 光源包围信息                 bounding box 包围盒
  radiant power 辐射功率                    probability mass function 概率质量函数
"""


TRANSPORT_GLOSSARY = """\
Light Transport terminology:
  light transport equation 光传输方程        path tracing 路径追踪
  path tracer 路径追踪器                     direct lighting 直接光照
  indirect lighting 间接光照                 path throughput 路径吞吐量
  path regularization 路径正则化               participating medium 参与介质
  next-event estimation 下一事件估计           light subpath 光源子路径
  camera subpath 相机子路径                   Neumann series Neumann 级数
"""


GPU_GLOSSARY = """\
Wavefront Rendering terminology:
  wavefront 波前                            kernel 内核
  thread group 线程组                       warp 线程束
  divergence 发散                           shared memory 共享内存
  work queue 工作队列                        unified memory 统一内存
  array of structures (AOS) 结构体数组        structure of arrays (SOA) 数组结构体
  array of structures of arrays (AOSOA) 数组结构体的数组
  path throughput 路径吞吐量                  shadow ray 阴影光线
"""


SAMPLING_ALGORITHMS_GLOSSARY = """\
Sampling Algorithms terminology:
  alias method 别名法                       alias table 别名表
  reservoir sampling 蓄水池采样              weighted reservoir sampling 加权蓄水池采样
  rejection sampling 拒绝采样                cumulative distribution function 累积分布函数
  piecewise-constant function 分段常数函数    summed-area table 面积求和表
  conditional distribution 条件分布          marginal distribution 边缘分布
"""


UTILITIES_GLOSSARY = """\
Utilities terminology:
  allocator 分配器                          memory resource 内存资源
  tagged pointer 带标签指针                   interned object 驻留对象
  rounding error 舍入误差                    compensated summation 补偿求和
  interval arithmetic 区间算术                random number generator 随机数生成器
  thread pool 线程池                        condition variable 条件变量
  data race 数据竞争                        false sharing 伪共享
  compare and swap 比较交换                   thread-local variable 线程局部变量
  image channel 图像通道                     image pyramid 图像金字塔
"""


SCENE_DESCRIPTION_GLOSSARY = """\
Processing the Scene Description terminology:
  scene description 场景描述                  scene entity 场景实体
  tokenizer 词法分析器                       token 词法单元
  parser 语法分析器                          graphics state 图形状态
  parameter dictionary 参数字典               object instancing 对象实例化
  transformation matrix 变换矩阵              animated transformation 动画变换
"""


def describe_tag(tag):
    """One-line human description of a placeholder payload."""
    t = tag.strip()
    if t.startswith("<svg"):
        m = re.search(r"<title[^>]*>(.*?)</title>", t, re.S)
        if not m:
            return "math"
        title = re.sub(r"\s+", " ", m.group(1)).strip()
        for src, dst in _SVG_SUBSTITUTIONS:
            title = title.replace(src, dst)
        return "math: " + re.sub(r"\s+", " ", title)[:90].rstrip()
    if t.startswith("<button"):
        return "footnote button (kept as-is; its tooltip is a @@S__@@ string)"
    if t.startswith("<script"):
        return "script (kept as-is)"
    if t.startswith("<!--"):
        return "comment"
    if t.startswith("<img"):
        return "image (kept as-is)"
    if t.startswith("<a "):
        href = re.search(r'href="([^"]*)"', t)
        return "link: " + (href.group(1) if href else "")
    return t[:80]


def chunk_names():
    return [(name, page) for page, entries in SPLITS.items() for name, _ in entries]


def chunk_units(page, span, data=None):
    if data is None:
        data = extract.build_page(page)
    units = list(extract.iter_units(data))
    if span is None:
        return units
    start, end = span
    return units[start:end]


def write_chunk(name, page, units):
    os.makedirs(layout.CHUNKS, exist_ok=True)
    words = sum(len(re.sub(r"\{\d+\}", " ", u["en"]).split()) for u in units)
    glossary = GLOSSARY
    if page.startswith("Geometry_and_Transformations"):
        glossary += "\n" + GEOMETRY_GLOSSARY
    elif page.startswith("Radiometry,_Spectra,_and_Color"):
        glossary += "\n" + RADIOMETRY_GLOSSARY
    elif page.startswith("Cameras_and_Film"):
        glossary += "\n" + CAMERA_GLOSSARY
    elif page.startswith("Shapes"):
        glossary += "\n" + SHAPE_GLOSSARY
    elif page.startswith("Primitives_and_Intersection_Acceleration"):
        glossary += "\n" + ACCELERATION_GLOSSARY
    elif page.startswith("Sampling_and_Reconstruction"):
        glossary += "\n" + SAMPLING_GLOSSARY
    elif page.startswith("Reflection_Models"):
        glossary += "\n" + REFLECTION_GLOSSARY
    elif page.startswith("Textures_and_Materials"):
        glossary += "\n" + TEXTURE_GLOSSARY
    elif page.startswith("Volume_Scattering"):
        glossary += "\n" + VOLUME_GLOSSARY
    elif page.startswith("Light_Sources"):
        glossary += "\n" + LIGHT_GLOSSARY
    elif page.startswith("Light_Transport"):
        glossary += "\n" + TRANSPORT_GLOSSARY
    elif page.startswith("Wavefront_Rendering_on_GPUs"):
        glossary += "\n" + GPU_GLOSSARY
    elif page.startswith("Sampling_Algorithms"):
        glossary += "\n" + SAMPLING_ALGORITHMS_GLOSSARY
    elif page.startswith("Utilities"):
        glossary += "\n" + UTILITIES_GLOSSARY
    elif page.startswith("Processing_the_Scene_Description"):
        glossary += "\n" + SCENE_DESCRIPTION_GLOSSARY
    lines = [
        "== Page: %s" % page,
        "== Chunk %s: %d units, ~%d English words" % (name, len(units), words),
        "",
        glossary,
        "",
        "Output a JSON object mapping unit id -> Chinese "
        "(see zh_tools/TRANSLATE.md).",
        "",
    ]
    for unit in units:
        lines.append("[%s] %s" % (unit["id"], unit["en"]))
        for i, tag in enumerate(unit["tags"]):
            lines.append("      {%d}: %s" % (i, describe_tag(tag)))
        lines.append("")
    with open(os.path.join(layout.CHUNKS, name + ".txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    with open(os.path.join(layout.CHUNKS, name + ".ids.json"), "w",
              encoding="utf-8", newline="\n") as f:
        import json
        json.dump([u["id"] for u in units], f, ensure_ascii=False, indent=1)
    return {"name": name, "page": page, "units": len(units), "words": words}


def write_all_chunks(prefix=None):
    """Write every chunk file; `prefix` limits to names starting with it."""
    written = []
    for page, entries in SPLITS.items():
        entries = [(name, span) for name, span in entries
                   if not prefix or name.startswith(prefix)]
        if not entries:
            continue
        data = extract.build_page(page)
        for name, span in entries:
            written.append(write_chunk(name, page, chunk_units(page, span, data)))
    return written
