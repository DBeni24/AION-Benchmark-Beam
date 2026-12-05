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


def add_box(name, location, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=location, scale=scale)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(material)
    return obj


def add_cylinder(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(material)
    return obj


def main():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    blue = make_material("blue_body", (0.106, 0.376, 0.690), 0.4)
    dark = make_material("dark_gray", (0.173, 0.208, 0.251), 0.6)
    gray = make_material("medium_gray", (0.616, 0.643, 0.690), 0.5)
    cyan = make_material("cyan", (0.353, 0.820, 1.0), 0.3)

    body = add_box("body", (0, 0, 0.6), (2.0, 1.0, 0.5), blue)
    cabin = add_box("cabin", (0, 0, 1.3), (1.2, 0.7, 0.5), dark)
    window = add_box("window", (0, 0, 1.3), (0.9, 0.05, 0.3), cyan)

    wheel_positions = {
        "wheel_FL": (-1.5, 0.9, 0.25),
        "wheel_FR": (1.5, 0.9, 0.25),
        "wheel_RL": (-1.5, -0.9, 0.25),
        "wheel_RR": (1.5, -0.9, 0.25),
    }
    for name, loc in wheel_positions.items():
        add_cylinder(name, loc, radius=0.35, depth=0.3, material=dark, rotation=(1.5708, 0, 0))
        add_cylinder(name + "_hub", (loc[0], loc[1], loc[2]), radius=0.18, depth=0.32, material=gray, rotation=(1.5708, 0, 0))

    sensor = add_cylinder("sensor", (0, 0.6, 1.7), radius=0.15, depth=0.3, material=cyan, rotation=(0, 0, 0))

    bpy.ops.object.camera_add(location=(6, -6, 4))
    cam = bpy.context.active_object
    cam.rotation_euler = (1.1, 0, 0.8)
    bpy.context.scene.camera = cam

    bpy.ops.object.light_add(type="SUN", location=(5, -5, 10))
    light = bpy.context.active_object
    light.data.energy = 3.0

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.render.resolution_x = 480
    scene.render.resolution_y = 270
    scene.render.filepath = os.path.join(HERE, "object.png")
    scene.frame_set(1)

    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(HERE, "object.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)
    print("Saved", blend_path, scene.render.filepath)


if __name__ == "__main__":
    main()
