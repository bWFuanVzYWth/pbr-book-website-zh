"""Generate 4ed-zh/contents.html and 4ed-zh/index.html.

Chapter 2 is translated, so its subtree is listed in Chinese; all other
chapters keep their English titles and link into the English site.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import DST

CH2 = [
    ("Monte_Carlo_Integration/Monte_Carlo_Basics.html", "2.1 蒙特卡洛：基础"),
    ("Monte_Carlo_Integration/Improving_Efficiency.html", "2.2 提高效率"),
    ("Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html", "2.3 使用逆变换法采样"),
    ("Monte_Carlo_Integration/Transforming_between_Distributions.html", "2.4 分布之间的变换"),
    ("Monte_Carlo_Integration/Further_Reading.html", "延伸阅读"),
    ("Monte_Carlo_Integration/Exercises.html", "习题"),
]

HEAD = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
<link rel="stylesheet" href="/fonts.css">
<link rel="stylesheet" href="/4ed-zh/pbrstyle.css">
<link rel="stylesheet" href="/fontawesome-free-5.15.3-web/css/all.css">
<link rel="stylesheet" href="/bootstrap.min.css">
<title>Physically Based Rendering 第 2 章：蒙特卡洛积分</title>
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

<div class="jumbotron jumbotron-fluid bg-cover-100 opener-image" style="background-image: url('/4ed-zh/openers/watercolor-camera-10-crop.jpg'); background-position: center;">
</div>

<div class="row">
<div class="col-md-1 col-lg-2 leftcolumn">

</div>
<div class="col-md-10 col-lg-8 pretext-layout-root">
<h1>目录</h1>
<p>本目录只覆盖已译出的第 2 章；其余各章标题保留英文，链接指向英文原版页面。</p>
<ul style="list-style:none;">
<li><a href="/4ed-zh/Monte_Carlo_Integration.html">2 蒙特卡洛积分</a></li>
<ul style="list-style:none;">
'''

FOOT = '''</ul>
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
'''

EN_CHAPTERS = [
    ("/4ed/Preface.html", "Preface"),
    ("/4ed/Introduction.html", "1 Introduction"),
    ("/4ed/Geometry_and_Transformations.html", "3 Geometry and Transformations"),
    ("/4ed/Radiometry,_Spectra,_and_Color.html", "4 Radiometry, Spectra, and Color"),
    ("/4ed/Cameras_and_Film.html", "5 Cameras and Film"),
    ("/4ed/Shapes.html", "6 Shapes"),
    ("/4ed/Primitives_and_Intersection_Acceleration.html",
     "7 Primitives and Intersection Acceleration"),
    ("/4ed/Sampling_and_Reconstruction.html", "8 Sampling and Reconstruction"),
    ("/4ed/Reflection_Models.html", "9 Reflection Models"),
    ("/4ed/Textures_and_Materials.html", "10 Textures and Materials"),
    ("/4ed/Volume_Scattering.html", "11 Volume Scattering"),
    ("/4ed/Light_Sources.html", "12 Light Sources"),
    ("/4ed/Light_Transport_I_Surface_Reflection.html", "13 Light Transport I: Surface Reflection"),
    ("/4ed/Light_Transport_II_Volume_Rendering.html", "14 Light Transport II: Volume Rendering"),
    ("/4ed/Wavefront_Rendering_on_GPUs.html", "15 Wavefront Rendering on GPUs"),
    ("/4ed/Retrospective_and_the_Future.html", "16 Retrospective and the Future"),
    ("/4ed/Sampling_Algorithms.html", "A Sampling Algorithms"),
    ("/4ed/Utilities.html", "B Utilities"),
    ("/4ed/Processing_the_Scene_Description.html", "C Processing the Scene Description"),
    ("/4ed/References.html", "References"),
]


def build_contents():
    lines = [HEAD]
    for href, label in CH2:
        lines.append('<li><a href="%s">%s</a></li>\n' % (href, label))
    lines.append("</ul>\n</ul>\n")

    lines.append('<h2>其他章节（英文原版）</h2>\n<ul style="list-style:none;">\n')
    for href, label in EN_CHAPTERS:
        lines.append('<li><a href="%s">%s</a></li>\n' % (href, label))
    lines.append("</ul>\n\n")
    lines.append(FOOT)
    html = "".join(lines)

    with open(os.path.join(DST, "contents.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote 4ed-zh/contents.html", len(html))


def build_index():
    html = ('<html><head><meta charset="utf-8">'
            '<meta http-equiv="refresh" content="0; URL=\'contents.html\'">'
            "<title>Physically Based Rendering 第 2 章（中文）</title></head></html>")
    with open(os.path.join(DST, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote 4ed-zh/index.html")


if __name__ == "__main__":
    build_contents()
    build_index()
