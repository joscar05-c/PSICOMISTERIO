# -*- coding: utf-8 -*-
"""
psico_engine.py — Motor 3D Base de PsicoMisterio para Blender 3.6 LTS (EEVEE).

Estilo oficial:
- Personajes 3D minimalistas estilizados (ceramica/porcelana mate con articulaciones limpias,
  bata blanca de laboratorio, gafas minimalistas, cejas expresivas sutiles).
- Escenarios Noir Psicologico (sombras azul petroleo, luz pratica ambar, rim-light cian/rojo,
  EEVEE Bloom + GTAO + Filmic Medium High Contrast).
- Optimizado para render rapido y estable en NVIDIA GT 740M / Intel HD 4600.
"""

import math
import bpy
from mathutils import Vector, Euler


# ==============================================================================
# PALETA OFICIAL PSICOMISTERIO (Linear / sRGB helpers)
# ==============================================================================
PALETTE = {
    "bg_dark": (0.012, 0.020, 0.042, 1.0),
    "floor_slate": (0.032, 0.045, 0.068, 1.0),
    "wall_noir": (0.022, 0.032, 0.052, 1.0),
    "desk_wood": (0.085, 0.048, 0.028, 1.0),
    "metal_dark": (0.065, 0.075, 0.095, 1.0),
    "metal_brushed": (0.28, 0.31, 0.36, 1.0),
    "porcelain_light": (0.78, 0.81, 0.86, 1.0),
    "lab_coat": (0.86, 0.89, 0.94, 1.0),
    "suit_slate": (0.09, 0.12, 0.18, 1.0),
    "shadow_char": (0.045, 0.055, 0.085, 1.0),
    "amber": (0.96, 0.56, 0.04, 1.0),
    "cyan": (0.12, 0.68, 0.96, 1.0),
    "red_alert": (0.92, 0.12, 0.12, 1.0),
    "emerald": (0.08, 0.78, 0.45, 1.0),
}


def reset_scene():
    """Limpia completamente la escena actual de Blender."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    return scene


def configure_eevee_noir(scene, width=1080, height=1920, fps=30, samples=24):
    """Configura EEVEE 3.6 LTS para look cinematografico noir y velocidad optima."""
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.render.image_settings.file_format = "PNG"

    eevee = scene.eevee
    eevee.taa_render_samples = samples
    eevee.taa_samples = min(16, samples)
    eevee.use_gtao = True
    eevee.gtao_distance = 0.65
    eevee.gtao_factor = 1.25
    eevee.use_bloom = True
    eevee.bloom_threshold = 0.82
    eevee.bloom_knee = 0.5
    eevee.bloom_radius = 5.5
    eevee.bloom_intensity = 0.14
    eevee.use_ssr = True
    eevee.use_ssr_refraction = False
    eevee.shadow_cube_size = "1024"
    eevee.shadow_cascade_size = "1024"
    eevee.use_soft_shadows = True

    # Color management cinematografico
    scene.view_settings.view_transform = "Filmic"
    scene.view_settings.look = "Medium High Contrast"
    scene.view_settings.exposure = 0.15

    # World oscuro azul petroleo
    world = bpy.data.worlds.new("PsicoWorld")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = PALETTE["bg_dark"]
    bg.inputs["Strength"].default_value = 0.35
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])


# ==============================================================================
# MATERIALES PBR PROCEDURALES
# ==============================================================================
def make_pbr_material(
    name,
    color=(0.7, 0.7, 0.7, 1.0),
    roughness=0.4,
    metallic=0.0,
    specular=0.5,
    coat=0.0,
    bump_scale=0.0,
    bump_strength=0.08,
    emission_color=None,
    emission_strength=0.0,
):
    """Crea un material Principled BSDF limpio con relieve procedural opcional."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular" in bsdf.inputs:
        bsdf.inputs["Specular"].default_value = specular
    if "Clearcoat" in bsdf.inputs:
        bsdf.inputs["Clearcoat"].default_value = coat
    if emission_color and emission_strength > 0:
        if "Emission" in bsdf.inputs:
            bsdf.inputs["Emission"].default_value = emission_color
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = emission_strength

    if bump_scale > 0:
        tex_coord = nt.nodes.new("ShaderNodeTexCoord")
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = bump_scale
        noise.inputs["Detail"].default_value = 4.0
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.02
        nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
        nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_emissive_material(name, color, strength=6.0):
    """Material puramente emisivo para indicadores, botones, pantallas y halos."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = color
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return mat


# ==============================================================================
# PRIMITIVAS LIMPIAS CON SUAVIZADO
# ==============================================================================
def _add_mesh(op_fn, name, location=(0, 0, 0), rotation=(0, 0, 0), scale=(1, 1, 1), mat=None, smooth=True, parent=None, **kwargs):
    op_fn(location=location, rotation=rotation, **kwargs)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    if smooth and obj.type == "MESH":
        bpy.ops.object.shade_smooth()
    if mat is not None:
        if len(obj.data.materials) == 0:
            obj.data.materials.append(mat)
        else:
            obj.data.materials[0] = mat
    if parent is not None:
        obj.parent = parent
    return obj


def add_box(name, size=(1, 1, 1), location=(0, 0, 0), rotation=(0, 0, 0), mat=None, bevel=0.015, parent=None):
    obj = _add_mesh(
        bpy.ops.mesh.primitive_cube_add,
        name,
        location=location,
        rotation=rotation,
        scale=(size[0] / 2.0, size[1] / 2.0, size[2] / 2.0),
        mat=mat,
        smooth=False,
        parent=parent,
        size=2.0,
    )
    if bevel > 0:
        mod = obj.modifiers.new(name="Bevel", type="BEVEL")
        mod.width = bevel
        mod.segments = 2
        bpy.ops.object.shade_smooth()
        obj.data.use_auto_smooth = True
        obj.data.auto_smooth_angle = math.radians(35)
    return obj


def add_cylinder(name, radius=0.1, depth=1.0, location=(0, 0, 0), rotation=(0, 0, 0), mat=None, vertices=28, parent=None):
    obj = _add_mesh(
        bpy.ops.mesh.primitive_cylinder_add,
        name,
        location=location,
        rotation=rotation,
        mat=mat,
        smooth=True,
        parent=parent,
        vertices=vertices,
        radius=radius,
        depth=depth,
    )
    obj.data.use_auto_smooth = True
    obj.data.auto_smooth_angle = math.radians(40)
    return obj


def add_sphere(name, radius=0.2, location=(0, 0, 0), scale=(1, 1, 1), mat=None, segments=28, rings=18, parent=None):
    return _add_mesh(
        bpy.ops.mesh.primitive_uv_sphere_add,
        name,
        location=location,
        scale=scale,
        mat=mat,
        smooth=True,
        parent=parent,
        segments=segments,
        ring_count=rings,
        radius=radius,
    )


# ==============================================================================
# PERSONAJE 3D MINIMALISTA ESTILIZADO (SELLO VISUAL PSICOMISTERIO)
# ==============================================================================
def create_minimal_character(
    name="Char",
    role="subject",
    location=(0, 0, 0),
    rotation_z=0.0,
    pose="standing",
    expression="neutral",
    accent_color=None,
):
    """
    Crea un personaje 3D minimalista estilizado con jerarquia limpia:
      - role: 'subject' | 'authority' | 'shadow' | 'highlighted'
      - pose: 'standing' | 'seated_console' | 'clipboard' | 'thinking'
      - expression: 'neutral' | 'tense' | 'shock' | 'authoritative' | 'doubt'
    Devuelve un dict con root y partes animables (head, torso, arm_l, arm_r).
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    root.location = Vector(location)
    root.rotation_euler = Euler((0.0, 0.0, rotation_z), "XYZ")

    # Materiales segun rol
    if role == "authority":
        head_mat = make_pbr_material("Mat_Head_Auth", PALETTE["porcelain_light"], roughness=0.28, coat=0.2)
        body_mat = make_pbr_material("Mat_LabCoat", PALETTE["lab_coat"], roughness=0.45, bump_scale=28.0, bump_strength=0.03)
        limb_mat = make_pbr_material("Mat_Limb_Auth", (0.12, 0.15, 0.20, 1.0), roughness=0.5)
        tie_mat = make_pbr_material("Mat_Tie_Auth", PALETTE["cyan"], roughness=0.35)
    elif role == "shadow":
        head_mat = make_pbr_material("Mat_Head_Shadow", (0.08, 0.10, 0.14, 1.0), roughness=0.32, coat=0.25)
        body_mat = make_pbr_material("Mat_Body_Shadow", PALETTE["shadow_char"], roughness=0.5)
        limb_mat = body_mat
        tie_mat = make_emissive_material("Mat_Accent_Shadow", accent_color or PALETTE["red_alert"], strength=2.5)
    elif role == "highlighted":
        col = accent_color or PALETTE["amber"]
        head_mat = make_pbr_material("Mat_Head_High", PALETTE["porcelain_light"], roughness=0.25, coat=0.25)
        body_mat = make_pbr_material("Mat_Body_High", col, roughness=0.35, coat=0.15)
        limb_mat = make_pbr_material("Mat_Limb_High", (0.14, 0.17, 0.22, 1.0), roughness=0.48)
        tie_mat = make_pbr_material("Mat_Tie_High", (0.06, 0.08, 0.12, 1.0), roughness=0.4)
    else:  # subject
        head_mat = make_pbr_material("Mat_Head_Subj", PALETTE["porcelain_light"], roughness=0.30, coat=0.18)
        body_mat = make_pbr_material("Mat_Body_Subj", PALETTE["suit_slate"], roughness=0.48, bump_scale=22.0, bump_strength=0.03)
        limb_mat = make_pbr_material("Mat_Limb_Subj", (0.06, 0.08, 0.12, 1.0), roughness=0.55)
        tie_mat = make_pbr_material("Mat_Tie_Subj", accent_color or PALETTE["amber"], roughness=0.38)

    eye_mat = make_pbr_material("Mat_Eye_Dark", (0.015, 0.02, 0.03, 1.0), roughness=0.15, coat=0.6)
    glass_rim_mat = make_pbr_material("Mat_Glass_Rim", (0.04, 0.05, 0.07, 1.0), roughness=0.2, metallic=0.85)
    glass_lens_mat = make_emissive_material("Mat_Glass_Glow", PALETTE["cyan"], strength=1.4)

    # Altura base (sentado vs de pie)
    hip_z = 0.56 if pose == "seated_console" else 0.90

    # Pelvis + Piernas
    pelvis = add_sphere(f"{name}_Pelvis", radius=0.16, location=(0, 0, hip_z), scale=(1.1, 0.85, 0.75), mat=limb_mat, parent=root)

    if pose == "seated_console":
        for side, sx in (("L", -0.10), ("R", 0.10)):
            # Muslo horizontal hacia adelante (+Y)
            add_cylinder(f"{name}_Thigh_{side}", radius=0.068, depth=0.42, location=(sx, 0.20, hip_z - 0.02), rotation=(math.radians(90), 0, 0), mat=limb_mat, parent=root)
            # Rodilla + pantorrilla hacia abajo
            add_sphere(f"{name}_Knee_{side}", radius=0.068, location=(sx, 0.41, hip_z - 0.02), mat=limb_mat, parent=root)
            add_cylinder(f"{name}_Shin_{side}", radius=0.058, depth=0.48, location=(sx, 0.41, hip_z - 0.27), mat=limb_mat, parent=root)
            add_box(f"{name}_Foot_{side}", size=(0.11, 0.21, 0.07), location=(sx, 0.46, 0.035), mat=limb_mat, bevel=0.02, parent=root)
    else:
        for side, sx in (("L", -0.10), ("R", 0.10)):
            add_cylinder(f"{name}_Leg_{side}", radius=0.064, depth=0.82, location=(sx, 0, 0.45), mat=limb_mat, parent=root)
            add_box(f"{name}_Foot_{side}", size=(0.11, 0.22, 0.07), location=(sx, 0.05, 0.035), mat=limb_mat, bevel=0.02, parent=root)

    # Torso pivot
    torso = bpy.data.objects.new(f"{name}_TorsoPivot", None)
    bpy.context.scene.collection.objects.link(torso)
    torso.parent = root
    torso.location = (0, 0, hip_z + 0.04)
    if pose == "seated_console":
        torso.rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")  # leve inclinacion hacia la consola

    # Pecho estilizado continuo (cono suavizado para bata o torso limpio)
    if role == "authority":
        # Bata blanca continua con leve ensanchamiento elegante (cero escalon brusco)
        bpy.ops.mesh.primitive_cone_add(
            vertices=32,
            radius1=0.215,
            radius2=0.175,
            depth=0.84,
            location=(0, 0, 0.06),
        )
        coat_obj = bpy.context.active_object
        coat_obj.name = f"{name}_LabCoatMesh"
        bpy.ops.object.shade_smooth()
        coat_obj.data.use_auto_smooth = True
        coat_obj.data.auto_smooth_angle = math.radians(40)
        coat_obj.data.materials.append(body_mat)
        coat_obj.parent = torso
        add_sphere(f"{name}_Shoulders", radius=0.195, location=(0, 0, 0.45), scale=(1.16, 0.80, 0.52), mat=body_mat, parent=torso)
        # Solapas finas
        add_box(f"{name}_LapelL", size=(0.048, 0.024, 0.20), location=(-0.052, 0.168, 0.36), rotation=(0, 0, math.radians(15)), mat=body_mat, bevel=0.006, parent=torso)
        add_box(f"{name}_LapelR", size=(0.048, 0.024, 0.20), location=(0.052, 0.168, 0.36), rotation=(0, 0, math.radians(-15)), mat=body_mat, bevel=0.006, parent=torso)
    else:
        add_cylinder(f"{name}_Chest", radius=0.175, depth=0.46, location=(0, 0, 0.26), mat=body_mat, parent=torso)
        add_sphere(f"{name}_Shoulders", radius=0.195, location=(0, 0, 0.45), scale=(1.16, 0.80, 0.52), mat=body_mat, parent=torso)

    # Corbata / linea central minimalista
    add_box(f"{name}_Tie", size=(0.038, 0.018, 0.26), location=(0, 0.176, 0.31), mat=tie_mat, bevel=0.005, parent=torso)

    # Cuello + Cabeza Pivot
    add_cylinder(f"{name}_Neck", radius=0.052, depth=0.11, location=(0, 0, 0.54), mat=head_mat, parent=torso)
    head = bpy.data.objects.new(f"{name}_HeadPivot", None)
    bpy.context.scene.collection.objects.link(head)
    head.parent = torso
    head.location = (0, 0, 0.67)

    # Cabeza ovoide limpia
    add_sphere(f"{name}_HeadMesh", radius=0.155, location=(0, 0, 0), scale=(0.92, 0.96, 1.12), mat=head_mat, parent=head)

    # Ojos minimalistas + cejas expresivas
    for side, sx in (("L", -0.050), ("R", 0.050)):
        add_sphere(f"{name}_Eye_{side}", radius=0.018, location=(sx, 0.136, 0.014), scale=(1.0, 0.50, 1.12), mat=eye_mat, parent=head)

    brow_rot = {
        "neutral": (0.0, 0.0),
        "tense": (math.radians(-16), math.radians(16)),
        "shock": (math.radians(14), math.radians(-14)),
        "authoritative": (math.radians(-12), math.radians(12)),
        "doubt": (math.radians(12), math.radians(8)),
    }.get(expression, (0.0, 0.0))
    brow_z = 0.064 if expression == "shock" else 0.050
    add_box(f"{name}_Brow_L", size=(0.052, 0.014, 0.012), location=(-0.050, 0.140, brow_z), rotation=(0, brow_rot[0], 0), mat=eye_mat, bevel=0.003, parent=head)
    add_box(f"{name}_Brow_R", size=(0.052, 0.014, 0.012), location=(0.050, 0.140, brow_z), rotation=(0, brow_rot[1], 0), mat=eye_mat, bevel=0.003, parent=head)

    # Gafas minimalistas estilizadas pegadas al rostro para 'authority'
    if role == "authority":
        for side, sx in (("L", -0.052), ("R", 0.052)):
            add_box(f"{name}_GlassFrame_{side}", size=(0.078, 0.009, 0.046), location=(sx, 0.142, 0.015), mat=glass_rim_mat, bevel=0.003, parent=head)
            add_box(f"{name}_GlassLens_{side}", size=(0.066, 0.006, 0.036), location=(sx, 0.145, 0.015), mat=glass_lens_mat, bevel=0.001, parent=head)
            # Patillas finas hacia los costados
            tx = -0.095 if side == "L" else 0.095
            add_box(f"{name}_GlassTemple_{side}", size=(0.008, 0.14, 0.008), location=(tx, 0.075, 0.018), mat=glass_rim_mat, bevel=0.002, parent=head)
        add_box(f"{name}_GlassBridge", size=(0.028, 0.009, 0.009), location=(0, 0.144, 0.018), mat=glass_rim_mat, bevel=0.002, parent=head)

    # Brazos articulados
    def make_arm(side, sx, upper_rot, fore_rot):
        sh = bpy.data.objects.new(f"{name}_Arm_{side}", None)
        bpy.context.scene.collection.objects.link(sh)
        sh.parent = torso
        sh.location = (sx, 0, 0.44)
        sh.rotation_euler = Euler(upper_rot, "XYZ")
        add_sphere(f"{name}_ShoulderJoint_{side}", radius=0.060, location=(0, 0, 0), mat=body_mat, parent=sh)
        add_cylinder(f"{name}_UpperArm_{side}", radius=0.048, depth=0.28, location=(0, 0, -0.14), mat=body_mat, parent=sh)

        elbow = bpy.data.objects.new(f"{name}_Elbow_{side}", None)
        bpy.context.scene.collection.objects.link(elbow)
        elbow.parent = sh
        elbow.location = (0, 0, -0.28)
        elbow.rotation_euler = Euler(fore_rot, "XYZ")
        add_sphere(f"{name}_ElbowJoint_{side}", radius=0.046, location=(0, 0, 0), mat=body_mat, parent=elbow)
        add_cylinder(f"{name}_ForeArm_{side}", radius=0.042, depth=0.26, location=(0, 0, -0.13), mat=body_mat, parent=elbow)
        add_sphere(f"{name}_Hand_{side}", radius=0.045, location=(0, 0, -0.27), scale=(0.9, 1.15, 0.72), mat=head_mat, parent=elbow)
        return sh, elbow

    if pose == "seated_console":
        # Brazo izquierdo descansando en el borde, brazo derecho elevado sobre el boton rojo 450V (cero colision con consola)
        arm_l, _ = make_arm("L", -0.22, (math.radians(52), 0, math.radians(-12)), (math.radians(62), 0, math.radians(16)))
        arm_r, _ = make_arm("R", 0.22, (math.radians(74), 0, math.radians(6)), (math.radians(46), 0, math.radians(-10)))
    elif pose == "clipboard":
        arm_l, elbow_l = make_arm("L", -0.23, (math.radians(28), 0, math.radians(-8)), (math.radians(78), 0, math.radians(25)))
        arm_r, _ = make_arm("R", 0.23, (math.radians(36), 0, math.radians(12)), (math.radians(64), 0, math.radians(-28)))
        # Portapapeles clinico en mano izquierda
        board_mat = make_pbr_material("Mat_Clipboard", (0.14, 0.10, 0.07, 1.0), roughness=0.55)
        paper_mat = make_pbr_material("Mat_Paper", (0.92, 0.90, 0.84, 1.0), roughness=0.75)
        add_box(f"{name}_Clipboard", size=(0.24, 0.018, 0.32), location=(0.06, 0.03, -0.26), rotation=(math.radians(-68), 0, math.radians(-15)), mat=board_mat, bevel=0.004, parent=elbow_l)
        add_box(f"{name}_ClipPaper", size=(0.20, 0.008, 0.27), location=(0.06, 0.042, -0.252), rotation=(math.radians(-68), 0, math.radians(-15)), mat=paper_mat, bevel=0.001, parent=elbow_l)
    elif pose == "thinking":
        arm_l, _ = make_arm("L", -0.23, (math.radians(10), 0, math.radians(-5)), (math.radians(18), 0, 0))
        arm_r, _ = make_arm("R", 0.23, (math.radians(52), 0, math.radians(18)), (math.radians(95), 0, math.radians(-28)))
    else:
        arm_l, _ = make_arm("L", -0.23, (math.radians(6), math.radians(-6), 0), (math.radians(14), 0, 0))
        arm_r, _ = make_arm("R", 0.23, (math.radians(6), math.radians(6), 0), (math.radians(14), 0, 0))

    return {
        "root": root,
        "pelvis": pelvis,
        "torso": torso,
        "head": head,
        "arm_l": arm_l,
        "arm_r": arm_r,
    }


# ==============================================================================
# ILUMINACION NOIR Y CAMARAS CINEMATOGRAFICAS
# ==============================================================================
def add_area_light(name, location, target, energy=120.0, color=(1, 1, 1), size=1.5):
    ld = bpy.data.lights.new(name=name, type="AREA")
    ld.energy = energy
    ld.color = color[:3]
    ld.size = size
    ld.use_contact_shadow = True
    obj = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = Vector(location)
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return obj


def add_spot_light(name, location, target, energy=220.0, color=(1, 1, 1), spot_deg=42.0, blend=0.45):
    ld = bpy.data.lights.new(name=name, type="SPOT")
    ld.energy = energy
    ld.color = color[:3]
    ld.spot_size = math.radians(spot_deg)
    ld.spot_blend = blend
    ld.shadow_soft_size = 0.25
    ld.use_contact_shadow = True
    obj = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = Vector(location)
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return obj


def create_camera(name, location, target, lens=50.0, dof_fstop=3.2):
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam_data.clip_start = 0.05
    cam_data.clip_end = 120.0
    cam_obj = bpy.data.objects.new(name, cam_data)
    bpy.context.scene.collection.objects.link(cam_obj)
    cam_obj.location = Vector(location)

    # Empty target para seguimiento limpio + enfoque DOF
    tgt = bpy.data.objects.new(f"{name}_Target", None)
    bpy.context.scene.collection.objects.link(tgt)
    tgt.location = Vector(target)

    c = cam_obj.constraints.new(type="TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"

    if dof_fstop is not None:
        cam_data.dof.use_dof = True
        cam_data.dof.focus_object = tgt
        cam_data.dof.aperture_fstop = dof_fstop

    bpy.context.scene.camera = cam_obj
    return cam_obj, tgt
