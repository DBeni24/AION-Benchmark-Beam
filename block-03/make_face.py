import os
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))


def make_material(name, color, roughness=0.5):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material)
    return obj


def add_box(name, location, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=location, scale=scale)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(material)
    return obj


def keyframe_scale(obj, frame, scale):
    obj.scale = scale
    obj.keyframe_insert(data_path="scale", frame=frame)


def main():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    skin = make_material("skin", (0.831, 0.604, 0.455), 0.6)
    white = make_material("white", (0.95, 0.95, 0.95), 0.3)
    dark = make_material("dark", (0.173, 0.208, 0.251), 0.4)
    maroon = make_material("maroon", (0.427, 0.169, 0.192), 0.5)

    head = add_sphere("head", (0, 0, 0), (1.0, 0.7, 1.3), skin)
    eye_l = add_sphere("eye_L", (-0.35, -0.85, 0.35), (0.22, 0.12, 0.12), white)
    eye_r = add_sphere("eye_R", (0.35, -0.85, 0.35), (0.22, 0.12, 0.12), white)
    pupil_l = add_sphere("pupil_L", (-0.35, -0.95, 0.35), (0.09, 0.09, 0.09), dark)
    pupil_r = add_sphere("pupil_R", (0.35, -0.95, 0.35), (0.09, 0.09, 0.09), dark)
    mouth = add_box("mouth", (0, -0.9, -0.5), (0.4, 0.05, 0.12), maroon)

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 48
    scene.render.fps = 24

    for eye in (eye_l, eye_r):
        keyframe_scale(eye, 1, (0.22, 0.12, 0.12))
        keyframe_scale(eye, 10, (0.22, 0.01, 0.12))
        keyframe_scale(eye, 16, (0.22, 0.12, 0.12))
        keyframe_scale(eye, 30, (0.22, 0.01, 0.12))
        keyframe_scale(eye, 36, (0.22, 0.12, 0.12))

    keyframe_scale(mouth, 1, (0.4, 0.05, 0.12))
    keyframe_scale(mouth, 12, (0.4, 0.25, 0.12))
    keyframe_scale(mouth, 24, (0.4, 0.05, 0.12))
    keyframe_scale(mouth, 36, (0.5, 0.3, 0.12))
    keyframe_scale(mouth, 48, (0.4, 0.05, 0.12))

    bpy.ops.object.camera_add(location=(0, -5, 0.5))
    cam = bpy.context.active_object
    cam.rotation_euler = (1.4, 0, 0)
    bpy.context.scene.camera = cam

    bpy.ops.object.light_add(type="SUN", location=(3, -3, 5))
    light = bpy.context.active_object
    light.data.energy = 3.0

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.render.resolution_x = 360
    scene.render.resolution_y = 480
    scene.render.filepath = os.path.join(HERE, "face.png")
    scene.frame_set(1)

    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(HERE, "face.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print("Saved", blend_path, scene.render.filepath)


if __name__ == "__main__":
    main()
