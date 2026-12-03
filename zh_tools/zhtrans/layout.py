"""Project layout: where the source book lives, where the translation goes."""
import os

PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))
TOOLS_DIR = os.path.dirname(PACKAGE_DIR)
REPO_ROOT = os.path.dirname(TOOLS_DIR)

SRC = os.path.join(REPO_ROOT, "4ed")          # English original
DST = os.path.join(REPO_ROOT, "4ed-zh")       # Chinese edition
WORK = os.path.join(TOOLS_DIR, "work")        # per-page translation units
CHUNKS = os.path.join(WORK, "chunks")         # translator-facing slices

# Every page that has been translated, in book order.  Adding a page here is
# the single act that brings it into the pipeline (build, render, verify).
PAGES = [
    # front matter and chapter 1
    "Preface.html",
    "Preface/Further_Reading.html",
    "Introduction.html",
    "Introduction/Literate_Programming.html",
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html",
    "Introduction/pbrt_System_Overview.html",
    "Introduction/How_to_Proceed_through_This_Book.html",
    "Introduction/Using_and_Understanding_the_Code.html",
    "Introduction/A_Brief_History_of_Physically_Based_Rendering.html",
    "Introduction/Further_Reading.html",
    "Introduction/Exercises.html",
    # chapter 2
    "Monte_Carlo_Integration.html",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html",
    "Monte_Carlo_Integration/Improving_Efficiency.html",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html",
    "Monte_Carlo_Integration/Further_Reading.html",
    "Monte_Carlo_Integration/Exercises.html",
    # chapter 3
    "Geometry_and_Transformations.html",
    "Geometry_and_Transformations/Coordinate_Systems.html",
    "Geometry_and_Transformations/n-Tuple_Base_Classes.html",
    "Geometry_and_Transformations/Vectors.html",
    "Geometry_and_Transformations/Points.html",
    "Geometry_and_Transformations/Normals.html",
    "Geometry_and_Transformations/Rays.html",
    "Geometry_and_Transformations/Bounding_Boxes.html",
    "Geometry_and_Transformations/Spherical_Geometry.html",
    "Geometry_and_Transformations/Transformations.html",
    "Geometry_and_Transformations/Applying_Transformations.html",
    "Geometry_and_Transformations/Interactions.html",
    "Geometry_and_Transformations/Further_Reading.html",
    "Geometry_and_Transformations/Exercises.html",
    # chapter 4
    "Radiometry,_Spectra,_and_Color.html",
    "Radiometry,_Spectra,_and_Color/Radiometry.html",
    "Radiometry,_Spectra,_and_Color/Working_with_Radiometric_Integrals.html",
    "Radiometry,_Spectra,_and_Color/Surface_Reflection.html",
    "Radiometry,_Spectra,_and_Color/Light_Emission.html",
    "Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html",
    "Radiometry,_Spectra,_and_Color/Color.html",
    "Radiometry,_Spectra,_and_Color/Further_Reading.html",
    "Radiometry,_Spectra,_and_Color/Exercises.html",
    # chapter 5
    "Cameras_and_Film.html",
    "Cameras_and_Film/Camera_Interface.html",
    "Cameras_and_Film/Projective_Camera_Models.html",
    "Cameras_and_Film/Spherical_Camera.html",
    "Cameras_and_Film/Film_and_Imaging.html",
    "Cameras_and_Film/Further_Reading.html",
    "Cameras_and_Film/Exercises.html",
    # chapter 6
    "Shapes.html",
    "Shapes/Basic_Shape_Interface.html",
    "Shapes/Spheres.html",
    "Shapes/Cylinders.html",
    "Shapes/Disks.html",
    "Shapes/Triangle_Meshes.html",
    "Shapes/Bilinear_Patches.html",
    "Shapes/Curves.html",
    "Shapes/Managing_Rounding_Error.html",
    "Shapes/Further_Reading.html",
    "Shapes/Exercises.html",
    # chapter 7
    "Primitives_and_Intersection_Acceleration.html",
    "Primitives_and_Intersection_Acceleration/Primitive_Interface_and_Geometric_Primitives.html",
    "Primitives_and_Intersection_Acceleration/Aggregates.html",
    "Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies.html",
    "Primitives_and_Intersection_Acceleration/Further_Reading.html",
    "Primitives_and_Intersection_Acceleration/Exercises.html",
]

# Short stable prefix for the unit ids of each page ("basics-u12").
PAGE_KEYS = {
    "Preface.html": "pref",
    "Preface/Further_Reading.html": "prefread",
    "Introduction.html": "intro",
    "Introduction/Literate_Programming.html": "lit",
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html": "ray",
    "Introduction/pbrt_System_Overview.html": "sysov",
    "Introduction/How_to_Proceed_through_This_Book.html": "proceed",
    "Introduction/Using_and_Understanding_the_Code.html": "use",
    "Introduction/A_Brief_History_of_Physically_Based_Rendering.html": "history",
    "Introduction/Further_Reading.html": "introread",
    "Introduction/Exercises.html": "introex",
    "Monte_Carlo_Integration.html": "ch2",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": "basics",
    "Monte_Carlo_Integration/Improving_Efficiency.html": "eff",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html": "invert",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html": "trans",
    "Monte_Carlo_Integration/Further_Reading.html": "reading",
    "Monte_Carlo_Integration/Exercises.html": "exerc",
    "Geometry_and_Transformations.html": "geom",
    "Geometry_and_Transformations/Coordinate_Systems.html": "coords",
    "Geometry_and_Transformations/n-Tuple_Base_Classes.html": "tuples",
    "Geometry_and_Transformations/Vectors.html": "vec",
    "Geometry_and_Transformations/Points.html": "points",
    "Geometry_and_Transformations/Normals.html": "normals",
    "Geometry_and_Transformations/Rays.html": "rays",
    "Geometry_and_Transformations/Bounding_Boxes.html": "bounds",
    "Geometry_and_Transformations/Spherical_Geometry.html": "spheregeom",
    "Geometry_and_Transformations/Transformations.html": "xform",
    "Geometry_and_Transformations/Applying_Transformations.html": "applyxform",
    "Geometry_and_Transformations/Interactions.html": "interact",
    "Geometry_and_Transformations/Further_Reading.html": "geomread",
    "Geometry_and_Transformations/Exercises.html": "geomex",
    "Radiometry,_Spectra,_and_Color.html": "radch",
    "Radiometry,_Spectra,_and_Color/Radiometry.html": "radiom",
    "Radiometry,_Spectra,_and_Color/Working_with_Radiometric_Integrals.html": "radint",
    "Radiometry,_Spectra,_and_Color/Surface_Reflection.html": "surfrefl",
    "Radiometry,_Spectra,_and_Color/Light_Emission.html": "emit",
    "Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html": "spectra",
    "Radiometry,_Spectra,_and_Color/Color.html": "color",
    "Radiometry,_Spectra,_and_Color/Further_Reading.html": "radread",
    "Radiometry,_Spectra,_and_Color/Exercises.html": "radex",
    "Cameras_and_Film.html": "cam",
    "Cameras_and_Film/Camera_Interface.html": "camif",
    "Cameras_and_Film/Projective_Camera_Models.html": "camproj",
    "Cameras_and_Film/Spherical_Camera.html": "camsphere",
    "Cameras_and_Film/Film_and_Imaging.html": "film",
    "Cameras_and_Film/Further_Reading.html": "camread",
    "Cameras_and_Film/Exercises.html": "camex",
    "Shapes.html": "shapech",
    "Shapes/Basic_Shape_Interface.html": "shapeif",
    "Shapes/Spheres.html": "sphere",
    "Shapes/Cylinders.html": "cylinder",
    "Shapes/Disks.html": "disk",
    "Shapes/Triangle_Meshes.html": "triangle",
    "Shapes/Bilinear_Patches.html": "bilinear",
    "Shapes/Curves.html": "curves",
    "Shapes/Managing_Rounding_Error.html": "rounding",
    "Shapes/Further_Reading.html": "shaperead",
    "Shapes/Exercises.html": "shapeex",
    "Primitives_and_Intersection_Acceleration.html": "primch",
    "Primitives_and_Intersection_Acceleration/Primitive_Interface_and_Geometric_Primitives.html": "primif",
    "Primitives_and_Intersection_Acceleration/Aggregates.html": "aggregate",
    "Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies.html": "bvh",
    "Primitives_and_Intersection_Acceleration/Further_Reading.html": "primread",
    "Primitives_and_Intersection_Acceleration/Exercises.html": "primex",
}


def slug(page):
    """Filesystem-safe name for a page ("Introduction/Foo.html" -> "Introduction__Foo")."""
    return page.replace("/", "__").replace(".html", "")


def unit_path(page):
    return os.path.join(WORK, slug(page) + ".json")


def dst_path(page):
    return os.path.join(DST, page.replace("/", os.sep))


def src_path(page):
    return os.path.join(SRC, page.replace("/", os.sep))


def book_pages():
    """Read the source table of contents for the scope of the translation."""
    from . import htmlscan, io

    html = io.read_text(src_path("contents.html"))
    pages = {}
    for start, end in htmlscan.content_regions(html):
        for kind, tag in htmlscan.tokenize(html[start:end]):
            if kind == "tag" and htmlscan.tag_name(tag) == "a":
                href = htmlscan.get_attr(tag, "href")
                if href and href.endswith(".html"):
                    pages[href] = None
    return list(pages)
