"""Project layout: where the source book lives, where the translation goes."""
import os

PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))
TOOLS_DIR = os.path.dirname(PACKAGE_DIR)
REPO_ROOT = os.path.dirname(TOOLS_DIR)

SRC = os.path.join(REPO_ROOT, "4ed")          # English original
DST = os.path.join(REPO_ROOT, "4ed-zh")       # Chinese edition
WORK = os.path.join(TOOLS_DIR, "work")        # per-page translation units
CHUNKS = os.path.join(WORK, "chunks")         # translator-facing slices

# Short stable prefix for the unit ids of each page ("basics-u12").
PAGE_KEYS = {
    # Preface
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
    # Monte Carlo Integration
    "Monte_Carlo_Integration.html": "ch2",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": "basics",
    "Monte_Carlo_Integration/Improving_Efficiency.html": "eff",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html": "invert",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html": "trans",
    "Monte_Carlo_Integration/Further_Reading.html": "reading",
    "Monte_Carlo_Integration/Exercises.html": "exerc",
    # Geometry and Transformations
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
    # Radiometry, Spectra, and Color
    "Radiometry,_Spectra,_and_Color.html": "radch",
    "Radiometry,_Spectra,_and_Color/Radiometry.html": "radiom",
    "Radiometry,_Spectra,_and_Color/Working_with_Radiometric_Integrals.html": "radint",
    "Radiometry,_Spectra,_and_Color/Surface_Reflection.html": "surfrefl",
    "Radiometry,_Spectra,_and_Color/Light_Emission.html": "emit",
    "Radiometry,_Spectra,_and_Color/Representing_Spectral_Distributions.html": "spectra",
    "Radiometry,_Spectra,_and_Color/Color.html": "color",
    "Radiometry,_Spectra,_and_Color/Further_Reading.html": "radread",
    "Radiometry,_Spectra,_and_Color/Exercises.html": "radex",
    # Cameras and Film
    "Cameras_and_Film.html": "cam",
    "Cameras_and_Film/Camera_Interface.html": "camif",
    "Cameras_and_Film/Projective_Camera_Models.html": "camproj",
    "Cameras_and_Film/Spherical_Camera.html": "camsphere",
    "Cameras_and_Film/Film_and_Imaging.html": "film",
    "Cameras_and_Film/Further_Reading.html": "camread",
    "Cameras_and_Film/Exercises.html": "camex",
    # Shapes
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
    # Primitives and Intersection Acceleration
    "Primitives_and_Intersection_Acceleration.html": "primch",
    "Primitives_and_Intersection_Acceleration/Primitive_Interface_and_Geometric_Primitives.html": "primif",
    "Primitives_and_Intersection_Acceleration/Aggregates.html": "aggregate",
    "Primitives_and_Intersection_Acceleration/Bounding_Volume_Hierarchies.html": "bvh",
    "Primitives_and_Intersection_Acceleration/Further_Reading.html": "primread",
    "Primitives_and_Intersection_Acceleration/Exercises.html": "primex",
    # Sampling and Reconstruction
    "Sampling_and_Reconstruction.html": "samplech",
    "Sampling_and_Reconstruction/Sampling_Theory.html": "theory",
    "Sampling_and_Reconstruction/Sampling_and_Integration.html": "sampleint",
    "Sampling_and_Reconstruction/Sampling_Interface.html": "sampleif",
    "Sampling_and_Reconstruction/Independent_Sampler.html": "indep",
    "Sampling_and_Reconstruction/Stratified_Sampler.html": "strat",
    "Sampling_and_Reconstruction/Halton_Sampler.html": "halton",
    "Sampling_and_Reconstruction/Sobol_Samplers.html": "sobol",
    "Sampling_and_Reconstruction/Image_Reconstruction.html": "reconstruct",
    "Sampling_and_Reconstruction/Further_Reading.html": "sampleread",
    "Sampling_and_Reconstruction/Exercises.html": "sampleex",
    # Reflection Models
    "Reflection_Models.html": "reflectch",
    "Reflection_Models/BSDF_Representation.html": "bsdfrep",
    "Reflection_Models/Diffuse_Reflection.html": "diffuse",
    "Reflection_Models/Specular_Reflection_and_Transmission.html": "specular",
    "Reflection_Models/Conductor_BRDF.html": "conductor",
    "Reflection_Models/Dielectric_BSDF.html": "dielectric",
    "Reflection_Models/Roughness_Using_Microfacet_Theory.html": "microfacet",
    "Reflection_Models/Rough_Dielectric_BSDF.html": "roughdielectric",
    "Reflection_Models/Measured_BSDFs.html": "measuredbsdf",
    "Reflection_Models/Scattering_from_Hair.html": "hair",
    "Reflection_Models/Further_Reading.html": "reflectread",
    "Reflection_Models/Exercises.html": "reflectex",
    # Textures and Materials
    "Textures_and_Materials.html": "texturech",
    "Textures_and_Materials/Texture_Sampling_and_Antialiasing.html": "texsample",
    "Textures_and_Materials/Texture_Coordinate_Generation.html": "texcoord",
    "Textures_and_Materials/Texture_Interface_and_Basic_Textures.html": "texif",
    "Textures_and_Materials/Image_Texture.html": "imagetex",
    "Textures_and_Materials/Material_Interface_and_Implementations.html": "material",
    "Textures_and_Materials/Further_Reading.html": "texread",
    "Textures_and_Materials/Exercises.html": "texex",
    # Volume Scattering
    "Volume_Scattering.html": "volch",
    "Volume_Scattering/Volume_Scattering_Processes.html": "volproc",
    "Volume_Scattering/Transmittance.html": "transmit",
    "Volume_Scattering/Phase_Functions.html": "phase",
    "Volume_Scattering/Media.html": "media",
    "Volume_Scattering/Further_Reading.html": "volread",
    "Volume_Scattering/Exercises.html": "volex",
    # Light Sources
    "Light_Sources.html": "lightch",
    "Light_Sources/Light_Interface.html": "lightif",
    "Light_Sources/Point_Lights.html": "pointlight",
    "Light_Sources/Distant_Lights.html": "distantlight",
    "Light_Sources/Area_Lights.html": "arealight",
    "Light_Sources/Infinite_Area_Lights.html": "inflight",
    "Light_Sources/Light_Sampling.html": "lightsample",
    "Light_Sources/Further_Reading.html": "lightread",
    "Light_Sources/Exercises.html": "lightex",
    # Light Transport I: Surface Reflection
    "Light_Transport_I_Surface_Reflection.html": "surflightch",
    "Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation.html": "lte",
    "Light_Transport_I_Surface_Reflection/Path_Tracing.html": "pathtrace",
    "Light_Transport_I_Surface_Reflection/A_Simple_Path_Tracer.html": "simplepath",
    "Light_Transport_I_Surface_Reflection/A_Better_Path_Tracer.html": "betterpath",
    "Light_Transport_I_Surface_Reflection/Further_Reading.html": "surflightread",
    "Light_Transport_I_Surface_Reflection/Exercises.html": "surflightex",
    # Light Transport II: Volume Rendering
    "Light_Transport_II_Volume_Rendering.html": "volrenderch",
    "Light_Transport_II_Volume_Rendering/The_Equation_of_Transfer.html": "transfer",
    "Light_Transport_II_Volume_Rendering/Volume_Scattering_Integrators.html": "volintegrators",
    "Light_Transport_II_Volume_Rendering/Scattering_from_Layered_Materials.html": "layered",
    "Light_Transport_II_Volume_Rendering/Further_Reading.html": "volrenderread",
    "Light_Transport_II_Volume_Rendering/Exercises.html": "volrenderex",
    # Wavefront Rendering on GPUs
    "Wavefront_Rendering_on_GPUs.html": "gpuch",
    "Wavefront_Rendering_on_GPUs/Mapping_Path_Tracing_to_the_GPU.html": "gpumap",
    "Wavefront_Rendering_on_GPUs/Implementation_Foundations.html": "gpufound",
    "Wavefront_Rendering_on_GPUs/Path_Tracer_Implementation.html": "gpupath",
    "Wavefront_Rendering_on_GPUs/Further_Reading.html": "gpuread",
    "Wavefront_Rendering_on_GPUs/Exercises.html": "gpuex",
    # Retrospective and the Future
    "Retrospective_and_the_Future.html": "retro",
    "Retrospective_and_the_Future/pbrt_over_the_Years.html": "retroyears",
    "Retrospective_and_the_Future/Design_Alternatives.html": "alternatives",
    "Retrospective_and_the_Future/Emerging_Topics.html": "emerging",
    "Retrospective_and_the_Future/The_Future.html": "future",
    "Retrospective_and_the_Future/Conclusion.html": "conclusion",
    "Retrospective_and_the_Future/Further_Reading.html": "retroread",
    # Sampling Algorithms
    "Sampling_Algorithms.html": "samplalgs",
    "Sampling_Algorithms/The_Alias_Method.html": "aliasmethod",
    "Sampling_Algorithms/Reservoir_Sampling.html": "reservoir",
    "Sampling_Algorithms/The_Rejection_Method.html": "reject",
    "Sampling_Algorithms/Sampling_1D_Functions.html": "sample1d",
    "Sampling_Algorithms/Sampling_Multidimensional_Functions.html": "samplemd",
    "Sampling_Algorithms/Further_Reading.html": "aparead",
    "Sampling_Algorithms/Exercises.html": "apaex",
    # Utilities
    "Utilities.html": "utility",
    "Utilities/System_Startup,_Cleanup,_and_Options.html": "startup",
    "Utilities/Mathematical_Infrastructure.html": "mathinfra",
    "Utilities/User_Interaction.html": "userio",
    "Utilities/Containers_and_Memory_Management.html": "containers",
    "Utilities/Images.html": "utilimage",
    "Utilities/Parallelism.html": "parallel",
    "Utilities/Statistics.html": "statistics",
    "Utilities/Further_Reading.html": "apbread",
    "Utilities/Exercises.html": "apbex",
    # Processing the Scene Description
    "Processing_the_Scene_Description.html": "scenech",
    "Processing_the_Scene_Description/Tokenizing_and_Parsing.html": "tokenparse",
    "Processing_the_Scene_Description/Managing_the_Scene_Description.html": "scenemanage",
    "Processing_the_Scene_Description/BasicScene_and_Final_Object_Creation.html": "basicscene",
    "Processing_the_Scene_Description/Adding_New_Object_Implementations.html": "objectimpl",
    "Processing_the_Scene_Description/Further_Reading.html": "apcread",
    "Processing_the_Scene_Description/Exercises.html": "apcex",
}

# The mapping preserves the source book order.
PAGES = list(PAGE_KEYS)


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
