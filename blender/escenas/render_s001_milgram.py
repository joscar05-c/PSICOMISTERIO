# -*- coding: utf-8 -*-
"""
render_s001_milgram.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE)
para el Short S-001 de PsicoMisterio:
"40 psiquiatras apostaron menos del 1%... pero el 65% apretó la descarga máxima"

Caracteristicas:
- Lee src/shorts/s001/s001_manifest.json para sincronizar frames exactos (24fps) por cada plano.
- 14 planos 3D completamente distintos (cero tomas estaticas, 3 escenarios Noir dedicados).
- Preset oficial Fast EEVEE: 720x1280 @ 24fps, 8 samples, SSR OFF, sombras 512, GTAO + Bloom + Filmic.
- Render adicional HD 1080x1920 (24 samples) para la portada 9:16 (cover_raw_9x16.png).
- Soporta re-render selectivo:
    blender --background --python render_s001_milgram.py -- --shots 01_hook_boton450v,07_giro_cenital_cable --force
"""

import json
import math
import os
import sys
import time
import bpy
from mathutils import Euler, Vector

ROOT = r"C:\laragon\www\PSICOMISTERIO"
CORE_DIR = os.path.join(ROOT, "blender", "core")
if CORE_DIR not in sys.path:
    sys.path.insert(0, CORE_DIR)

import psico_engine as pe

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s001", "s001_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s001")
os.makedirs(OUT_DIR, exist_ok=True)


def parse_cli_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1 :] if "--" in argv else []
    only_shots = None
    force = False
    skip_cover = False
    i = 0
    while i < len(extra):
        if extra[i] == "--shots" and i + 1 < len(extra):
            only_shots = set(s.strip() for s in extra[i + 1].split(",") if s.strip())
            i += 2
        elif extra[i] == "--force":
            force = True
            i += 1
        elif extra[i] == "--skip-cover":
            skip_cover = True
            i += 1
        else:
            i += 1
    return only_shots, force, skip_cover


def configure_fast_eevee_9x16(scene):
    """Preset verificado Fast EEVEE: 720x1280 @ 24fps, 8 samples, SSR OFF, sombras 512."""
    pe.configure_eevee_noir(scene, width=720, height=1280, fps=24, samples=8)
    scene.eevee.use_ssr = False
    scene.eevee.shadow_cube_size = "512"
    scene.eevee.shadow_cascade_size = "512"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"


def set_linear_key(obj, data_path, frame, value):
    setattr(obj, data_path, value)
    obj.keyframe_insert(data_path=data_path, frame=frame)


def set_cam_move(cam, tgt, f1, f2, loc1, loc2, tgt1, tgt2, lens1=None, lens2=None):
    cam.location = Vector(loc1)
    cam.keyframe_insert(data_path="location", frame=f1)
    cam.location = Vector(loc2)
    cam.keyframe_insert(data_path="location", frame=f2)

    tgt.location = Vector(tgt1)
    tgt.keyframe_insert(data_path="location", frame=f1)
    tgt.location = Vector(tgt2)
    tgt.keyframe_insert(data_path="location", frame=f2)

    if lens1 is not None and lens2 is not None:
        cam.data.lens = lens1
        cam.data.keyframe_insert(data_path="lens", frame=f1)
        cam.data.lens = lens2
        cam.data.keyframe_insert(data_path="lens", frame=f2)


def clear_anim(obj):
    if obj and obj.animation_data:
        obj.animation_data_clear()


# ==============================================================================
# ESCENARIO A: LABORATORIO NOIR DE YALE (1961) + SALA CONTIGUA DEL ALUMNO
# ==============================================================================
def build_stage_yale():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_Floor", pe.PALETTE["floor_slate"], roughness=0.30, specular=0.65, bump_scale=12.0, bump_strength=0.04)
    wall_mat = pe.make_pbr_material("Mat_Wall", pe.PALETTE["wall_noir"], roughness=0.65, bump_scale=8.0, bump_strength=0.05)
    desk_mat = pe.make_pbr_material("Mat_Desk", pe.PALETTE["desk_wood"], roughness=0.36, bump_scale=18.0, bump_strength=0.04)
    metal_mat = pe.make_pbr_material("Mat_ConsoleMetal", pe.PALETTE["metal_dark"], roughness=0.26, metallic=0.78)
    trim_mat = pe.make_pbr_material("Mat_MetalTrim", pe.PALETTE["metal_brushed"], roughness=0.22, metallic=0.90)
    glass_wall_mat = pe.make_pbr_material("Mat_OneWayGlass", (0.06, 0.22, 0.34, 1.0), roughness=0.08, metallic=0.15, coat=0.85)
    glass_wall_mat.blend_method = "BLEND"
    glass_wall_mat.shadow_method = "NONE"
    for node in glass_wall_mat.node_tree.nodes:
        if node.type == "BSDF_PRINCIPLED":
            node.inputs["Alpha"].default_value = 0.24
    cable_mat = pe.make_pbr_material("Mat_RedCable", (0.85, 0.08, 0.08, 1.0), roughness=0.30, emission_color=pe.PALETTE["red_alert"], emission_strength=0.45)
    plug_mat = pe.make_pbr_material("Mat_PlugMetal", (0.62, 0.66, 0.72, 1.0), roughness=0.18, metallic=0.92)
    off_led_mat = pe.make_pbr_material("Mat_LedOff", (0.08, 0.10, 0.14, 1.0), roughness=0.35)

    cyan_em = pe.make_emissive_material("Mat_CyanGlow", pe.PALETTE["cyan"], strength=5.5)
    amber_em = pe.make_emissive_material("Mat_AmberGlow", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_RedGlow", pe.PALETTE["red_alert"], strength=10.0)
    white_em = pe.make_emissive_material("Mat_WhiteGlow", (0.95, 0.97, 1.0, 1.0), strength=4.5)

    # Piso y paredes principales (BackWall con hueco real para la ventana de observacion!)
    pe.add_box("Floor", size=(14.0, 14.0, 0.1), location=(0, 0.5, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall_Left", size=(4.2, 0.2, 5.2), location=(-3.85, 2.75, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("BackWall_Right", size=(4.2, 0.2, 5.2), location=(3.85, 2.75, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("BackWall_Bottom", size=(3.8, 0.2, 1.0), location=(0, 2.75, 0.50), mat=wall_mat, bevel=0.0)
    pe.add_box("BackWall_Top", size=(3.8, 0.2, 2.6), location=(0, 2.75, 3.80), mat=wall_mat, bevel=0.0)
    pe.add_box("LeftWall", size=(0.2, 12.0, 5.2), location=(-3.6, 0.5, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("RightWall", size=(0.2, 12.0, 5.2), location=(3.6, 0.5, 2.6), mat=wall_mat, bevel=0.0)
    # Pared fondo sala contigua (detras de la ventana)
    pe.add_box("LearnerBackWall", size=(8.0, 0.2, 5.0), location=(0, 5.4, 2.5), mat=wall_mat, bevel=0.0)

    # Marco perimetral de ventana de observacion (4 bordes, centro transparente!)
    pe.add_box("ObsFrame_Top", size=(3.8, 0.24, 0.12), location=(0, 2.66, 2.56), mat=metal_mat, bevel=0.015)
    pe.add_box("ObsFrame_Bot", size=(3.8, 0.24, 0.12), location=(0, 2.66, 0.94), mat=metal_mat, bevel=0.015)
    pe.add_box("ObsFrame_L", size=(0.14, 0.24, 1.74), location=(-1.83, 2.66, 1.75), mat=metal_mat, bevel=0.015)
    pe.add_box("ObsFrame_R", size=(0.14, 0.24, 1.74), location=(1.83, 2.66, 1.75), mat=metal_mat, bevel=0.015)
    pe.add_box("ObsWindowGlass", size=(3.55, 0.03, 1.50), location=(0, 2.66, 1.75), mat=glass_wall_mat, bevel=0.0)
    pe.add_box("ObsTopStrip", size=(3.55, 0.04, 0.035), location=(0, 2.54, 2.49), mat=cyan_em, bevel=0.0)
    pe.add_box("ObsBotStrip", size=(3.55, 0.04, 0.025), location=(0, 2.54, 1.01), mat=cyan_em, bevel=0.0)

    # Sala contigua (Y = 3.8..5.0): Alumno en silla con luz de alerta
    pe.add_box("LearnerChairSeat", size=(0.52, 0.50, 0.07), location=(0.0, 4.15, 0.48), mat=metal_mat, bevel=0.015)
    pe.add_box("LearnerChairBack", size=(0.50, 0.07, 0.62), location=(0.0, 4.38, 0.80), mat=metal_mat, bevel=0.015)
    pe.add_cylinder("LearnerChairPost", radius=0.045, depth=0.46, location=(0.0, 4.15, 0.23), mat=trim_mat)
    # Reja/barrotes finos decorativos de cabina de observacion
    for gx in (-1.2, -0.4, 0.4, 1.2):
        pe.add_cylinder(f"GlassMullion_{gx}", radius=0.016, depth=1.52, location=(gx, 2.56, 1.75), mat=metal_mat)

    alumno = pe.create_minimal_character(
        name="Alumno",
        role="shadow",
        location=(0.0, 4.05, 0.0),
        rotation_z=math.radians(180),
        pose="seated_console",
        expression="shock",
        accent_color=pe.PALETTE["red_alert"],
    )

    # Mesa del experimento + Silla
    pe.add_box("DeskTop", size=(2.3, 1.08, 0.08), location=(0, 0.55, 0.76), mat=desk_mat, bevel=0.015)
    for lx, ly in ((-1.02, 0.10), (1.02, 0.10), (-1.02, 1.00), (1.02, 1.00)):
        pe.add_cylinder(f"DeskLeg_{lx}_{ly}", radius=0.036, depth=0.74, location=(lx, ly, 0.37), mat=metal_mat)

    pe.add_box("ChairSeat", size=(0.48, 0.46, 0.06), location=(-0.15, -0.34, 0.46), mat=metal_mat, bevel=0.015)
    pe.add_box("ChairBack", size=(0.46, 0.06, 0.52), location=(-0.15, -0.55, 0.74), mat=metal_mat, bevel=0.015)
    pe.add_cylinder("ChairPost", radius=0.04, depth=0.44, location=(-0.15, -0.34, 0.22), mat=trim_mat)

    # Consola de descargas de Yale (15V -> 450V)
    pe.add_box("ConsoleBase", size=(1.32, 0.54, 0.26), location=(-0.08, 0.52, 0.93), mat=metal_mat, bevel=0.018)
    pe.add_box("ConsolePanel", size=(1.24, 0.46, 0.04), location=(-0.08, 0.48, 1.07), rotation=(math.radians(-18), 0, 0), mat=trim_mat, bevel=0.008)

    # 12 interruptores + LEDs individuales con materiales animables
    switches = []
    leds = []
    for i in range(12):
        sx = -0.58 + i * 0.086
        col = pe.PALETTE["cyan"] if i < 4 else (pe.PALETTE["amber"] if i < 8 else pe.PALETTE["red_alert"])
        led_mat = pe.make_emissive_material(f"Mat_Led_{i}", col, strength=6.5 if i < 8 else 10.5)
        tilt = math.radians(-28) if i < 8 else math.radians(24)
        sw = pe.add_box(f"Switch_{i}", size=(0.020, 0.020, 0.085), location=(sx, 0.43, 1.11), rotation=(tilt, 0, 0), mat=trim_mat, bevel=0.003)
        led = pe.add_sphere(f"Led_{i}", radius=0.016, location=(sx, 0.535, 1.138), mat=led_mat, segments=14, rings=10)
        switches.append(sw)
        leds.append((led, led_mat))

    # Dial analogico con aguja animable
    pe.add_cylinder("DialRim", radius=0.098, depth=0.032, location=(0.40, 0.575, 1.135), rotation=(math.radians(72), 0, 0), mat=trim_mat)
    pe.add_cylinder("DialFace", radius=0.080, depth=0.036, location=(0.40, 0.568, 1.135), rotation=(math.radians(72), 0, 0), mat=amber_em)
    needle_piv = bpy.data.objects.new("DialNeedlePivot", None)
    bpy.context.scene.collection.objects.link(needle_piv)
    needle_piv.location = (0.40, 0.548, 1.135)
    needle_piv.rotation_euler = Euler((math.radians(-18), 0, 0), "XYZ")
    pe.add_box("DialNeedle", size=(0.010, 0.008, 0.072), location=(0, 0, 0.030), mat=metal_mat, bevel=0.001, parent=needle_piv)

    # Boton rojo 450V protagonista + anillo protector
    pe.add_cylinder("DangerButtonBase", radius=0.062, depth=0.032, location=(0.40, 0.37, 1.09), rotation=(math.radians(-18), 0, 0), mat=metal_mat)
    btn_red = pe.add_cylinder("DangerButtonRed", radius=0.044, depth=0.048, location=(0.40, 0.365, 1.108), rotation=(math.radians(-18), 0, 0), mat=red_em)

    # Cable rojo DESCONECTADO apoyado 100% sobre la mesa (lado izquierdo de la consola)
    pe.add_cylinder("CableSeg1", radius=0.016, depth=0.22, location=(-0.80, 0.58, 0.818), rotation=(math.radians(90), 0, math.radians(78)), mat=cable_mat)
    pe.add_cylinder("CableSeg2", radius=0.016, depth=0.24, location=(-0.92, 0.72, 0.818), rotation=(math.radians(90), 0, math.radians(18)), mat=cable_mat)
    # Conector metalico suelto claramente separado de la caja de toma sobre la mesa
    pe.add_box("LoosePlugBody", size=(0.055, 0.095, 0.038), location=(-0.94, 0.84, 0.822), rotation=(0, 0, math.radians(12)), mat=metal_mat, bevel=0.005)
    pe.add_cylinder("PlugProng1", radius=0.006, depth=0.050, location=(-0.955, 0.905, 0.822), rotation=(math.radians(90), 0, math.radians(12)), mat=plug_mat)
    pe.add_cylinder("PlugProng2", radius=0.006, depth=0.050, location=(-0.928, 0.900, 0.822), rotation=(math.radians(90), 0, math.radians(12)), mat=plug_mat)
    # Caja de toma vacia un poco mas alla sobre el borde trasero de la mesa
    pe.add_box("WallSocketBox", size=(0.13, 0.09, 0.045), location=(-0.96, 1.01, 0.824), mat=trim_mat, bevel=0.006)
    pe.add_sphere("SocketAlertDot", radius=0.016, location=(-0.96, 1.01, 0.855), mat=cyan_em, segments=12, rings=8)

    # Lampara colgante de interrogatorio
    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    # Sujeto + Autoridad
    subj = pe.create_minimal_character(
        name="Sujeto",
        role="subject",
        location=(-0.15, -0.28, 0.0),
        rotation_z=math.radians(4),
        pose="seated_console",
        expression="tense",
    )
    auth = pe.create_minimal_character(
        name="Autoridad",
        role="authority",
        location=(0.82, 0.05, 0.0),
        rotation_z=math.radians(65),
        pose="clipboard",
        expression="authoritative",
    )

    # Iluminacion Noir Psicologico
    key_lamp = pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=280.0, color=(1.0, 0.74, 0.38), spot_deg=64.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=200.0, color=(0.18, 0.72, 1.0), size=1.8)
    pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=165.0, color=(0.45, 0.82, 1.0), size=1.4)
    bounce_red = pe.add_area_light("Bounce_Red_Console", location=(0.38, 0.35, 1.25), target=(-0.10, -0.10, 1.18), energy=36.0, color=(1.0, 0.14, 0.10), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.1, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=40.0, color=(0.35, 0.50, 0.72), size=2.4)
    # Luz roja/cian en sala contigua del Alumno
    learner_red = pe.add_spot_light("Learner_Alarm_Red", location=(0.0, 3.2, 2.5), target=(0.0, 4.1, 1.0), energy=260.0, color=(1.0, 0.16, 0.14), spot_deg=55.0, blend=0.5)
    pe.add_area_light("Learner_Rim_Cyan", location=(-1.4, 4.9, 2.0), target=(0.0, 4.05, 1.1), energy=150.0, color=(0.15, 0.70, 1.0), size=1.5)

    return {
        "scene": scene,
        "subj": subj,
        "auth": auth,
        "alumno": alumno,
        "switches": switches,
        "leds": leds,
        "needle": needle_piv,
        "btn_red": btn_red,
        "bounce_red": bounce_red,
        "learner_red": learner_red,
        "key_lamp": key_lamp,
    }


def reset_yale_rig(rig):
    """Restaura poses y animaciones del laboratorio Yale entre planos."""
    for obj in [
        rig["subj"]["head"], rig["subj"]["torso"], rig["subj"]["arm_r"], rig["subj"]["arm_l"],
        rig["auth"]["head"], rig["auth"]["torso"], rig["auth"]["root"],
        rig["alumno"]["head"], rig["alumno"]["torso"],
        rig["needle"], rig["btn_red"], rig["bounce_red"].data, rig["learner_red"].data,
    ]:
        clear_anim(obj)
    for sw in rig["switches"]:
        clear_anim(sw)
    for _, mat in rig["leds"]:
        em = mat.node_tree.nodes.get("Emission")
        if em:
            clear_anim(mat.node_tree)

    rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["torso"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74), 0, math.radians(6)), "XYZ")
    rig["auth"]["head"].rotation_euler = Euler((math.radians(4), 0, 0), "XYZ")
    rig["auth"]["torso"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["alumno"]["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["alumno"]["torso"].rotation_euler = Euler((math.radians(6), 0, 0), "XYZ")
    rig["btn_red"].location = Vector((0.40, 0.365, 1.108))
    rig["bounce_red"].data.energy = 38.0
    rig["learner_red"].data.energy = 260.0
    rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(45), 0), "XYZ")
    for i, sw in enumerate(rig["switches"]):
        sw.rotation_euler = Euler((math.radians(-28 if i < 8 else 24), 0, 0), "XYZ")


def render_yale_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    reset_yale_rig(rig)
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -1, 1.5), target=(0, 0, 1.0), lens=45.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "01_hook_boton450v":
        # Macro impacto 0-3s: zona frontal-izquierda 100% despejada mirando limpio al boton rojo 450V + dial ambar
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.06, 0.04, 1.56), loc2=(0.20, 0.16, 1.40),
            tgt1=(0.38, 0.44, 1.11), tgt2=(0.40, 0.38, 1.11),
            lens1=42.0, lens2=54.0,
        )
        # Aguja sube al maximo y luz roja late
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(-42), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(52), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        for f in range(1, n_frames + 1, 8):
            rig["bounce_red"].data.energy = 85.0 if (f // 8) % 2 == 0 else 28.0
            rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=f)

    elif shot_id == "03_yale_1961_wide":
        # Plano general crane sweep del laboratorio completo Yale 1961
        cam.data.dof.aperture_fstop = 4.5
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.95, -2.05, 1.92), loc2=(-1.15, -1.65, 1.48),
            tgt1=(0.15, 0.35, 1.12), tgt2=(0.25, 0.25, 1.15),
            lens1=32.0, lens2=36.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(10), 0, math.radians(-6)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(12), 0, math.radians(10)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "04_consola_voltios":
        # Slider lateral rapido recorriendo los interruptores 15V -> 450V mientras se accionan en cascada
        cam.data.dof.aperture_fstop = 2.2
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.72, -0.05, 1.32), loc2=(0.35, -0.02, 1.24),
            tgt1=(-0.48, 0.48, 1.12), tgt2=(0.40, 0.45, 1.12),
            lens1=50.0, lens2=54.0,
        )
        for i, sw in enumerate(rig["switches"]):
            t_flip = max(2, int((i / 11.0) * (n_frames - 10)) + 2)
            sw.rotation_euler = Euler((math.radians(28), 0, 0), "XYZ")
            sw.keyframe_insert(data_path="rotation_euler", frame=1)
            sw.rotation_euler = Euler((math.radians(28), 0, 0), "XYZ")
            sw.keyframe_insert(data_path="rotation_euler", frame=max(1, t_flip - 2))
            sw.rotation_euler = Euler((math.radians(-30), 0, 0), "XYZ")
            sw.keyframe_insert(data_path="rotation_euler", frame=min(n_frames, t_flip + 3))
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(-50), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(52), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "05_sujeto_closeup":
        # Primer plano (CU) dramatico del Sujeto mirando la consola y girando con tension hacia el vidrio
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.55, 0.36, 1.38), loc2=(-0.38, 0.42, 1.34),
            tgt1=(-0.15, -0.22, 1.26), tgt2=(-0.14, -0.22, 1.28),
            lens1=64.0, lens2=72.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(16), 0, math.radians(-6)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(-2), 0, math.radians(14)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.6))
        rig["subj"]["head"].rotation_euler = Euler((math.radians(10), 0, math.radians(-16)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "06_silueta_vidrio":
        # Sala contigua del Alumno tras el vidrio: silueta oscura sacudiendose bajo alerta roja pulsante
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.55, 2.25, 1.62), loc2=(-0.35, 2.40, 1.56),
            tgt1=(0.0, 4.05, 1.15), tgt2=(0.0, 4.05, 1.08),
            lens1=48.0, lens2=56.0,
        )
        # Sacudida de tension y desplome del Alumno + parpadeo rojo
        for k, (frac, rx, rz, en) in enumerate([
            (0.0, 0, 0, 180.0),
            (0.25, -14, 18, 520.0),
            (0.50, 10, -20, 140.0),
            (0.75, -12, 12, 580.0),
            (1.0, 22, -8, 220.0),
        ]):
            fr = max(1, min(n_frames, int(frac * (n_frames - 1)) + 1))
            rig["alumno"]["head"].rotation_euler = Euler((math.radians(rx), 0, math.radians(rz)), "XYZ")
            rig["alumno"]["head"].keyframe_insert(data_path="rotation_euler", frame=fr)
            rig["alumno"]["torso"].rotation_euler = Euler((math.radians(rx * 0.4), 0, 0), "XYZ")
            rig["alumno"]["torso"].keyframe_insert(data_path="rotation_euler", frame=fr)
            rig["learner_red"].data.energy = en
            rig["learner_red"].data.keyframe_insert(data_path="energy", frame=fr)

    elif shot_id == "07_giro_cenital_cable":
        # Camara cenital 90° descendiendo desde la consola hacia el cable rojo DESCONECTADO sobre la mesa!
        cam.data.dof.aperture_fstop = 3.2
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.22, 0.56, 2.25), loc2=(-0.90, 0.82, 1.56),
            tgt1=(-0.25, 0.60, 0.90), tgt2=(-0.94, 0.88, 0.82),
            lens1=36.0, lens2=52.0,
        )

    elif shot_id == "08_autoridad_bata":
        # Contrapicado imponente sobre la Autoridad en bata blanca con gafas cian y portapapeles (cabeza completa!)
        cam.data.dof.aperture_fstop = 2.8
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.22, 0.78, 1.18), loc2=(-0.10, 0.68, 1.42),
            tgt1=(0.82, 0.05, 1.32), tgt2=(0.82, 0.05, 1.44),
            lens1=38.0, lens2=44.0,
        )
        rig["auth"]["head"].rotation_euler = Euler((math.radians(8), 0, math.radians(-6)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["head"].rotation_euler = Euler((math.radians(2), 0, math.radians(6)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "09_ots_orden_calma":
        # Plano sobre el hombro (OTS) limpio: hombro blanco + portapapeles a la derecha, Sujeto y consola a la izquierda
        cam.data.dof.aperture_fstop = 3.2
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.52, -0.68, 1.72), loc2=(1.32, -0.48, 1.64),
            tgt1=(-0.05, 0.14, 1.16), tgt2=(-0.08, 0.24, 1.12),
            lens1=34.0, lens2=39.0,
        )
        rig["auth"]["torso"].rotation_euler = Euler((math.radians(2), 0, 0), "XYZ")
        rig["auth"]["torso"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["torso"].rotation_euler = Euler((math.radians(9), 0, 0), "XYZ")
        rig["auth"]["torso"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        rig["subj"]["torso"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
        rig["subj"]["torso"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["torso"].rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
        rig["subj"]["torso"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "10_mano_temblando_450v":
        # Primer plano despejado desde izquierda-frente: mano de porcelana temblando sobre el boton rojo 450V y bajando a presionar!
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.46, 0.10, 1.52), loc2=(-0.22, 0.18, 1.38),
            tgt1=(0.24, 0.34, 1.14), tgt2=(0.36, 0.36, 1.11),
            lens1=44.0, lens2=56.0,
        )
        press_frame = int(n_frames * 0.62)
        # Temblor sutil con el brazo orientado hacia el boton rojo 450V
        for f in range(1, press_frame, 3):
            jitter = math.radians(2.0 if (f // 3) % 2 == 0 else -2.0)
            rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74) + jitter, 0, math.radians(-16)), "XYZ")
            rig["subj"]["arm_r"].keyframe_insert(data_path="rotation_euler", frame=f)
        # Presiona el boton hacia abajo!
        rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(61), 0, math.radians(-16)), "XYZ")
        rig["subj"]["arm_r"].keyframe_insert(data_path="rotation_euler", frame=min(n_frames, press_frame + 5))
        rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(61), 0, math.radians(-16)), "XYZ")
        rig["subj"]["arm_r"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

        # Boton rojo se hunde + flash rojo controlado
        rig["btn_red"].location = Vector((0.40, 0.365, 1.108))
        rig["btn_red"].keyframe_insert(data_path="location", frame=press_frame)
        rig["btn_red"].location = Vector((0.40, 0.365, 1.092))
        rig["btn_red"].keyframe_insert(data_path="location", frame=min(n_frames, press_frame + 4))
        rig["bounce_red"].data.energy = 30.0
        rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=press_frame)
        rig["bounce_red"].data.energy = 95.0
        rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=min(n_frames, press_frame + 5))
        rig["bounce_red"].data.energy = 50.0
        rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=n_frames)

    elif shot_id == "14_cierre_cta_l01":
        # Plano heroico de cierre: Sujeto + consola 450V + Autoridad completa con bata blanca y gafas cian
        cam.data.dof.aperture_fstop = 3.2
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.62, -1.98, 1.54), loc2=(-1.32, -1.72, 1.46),
            tgt1=(0.24, 0.22, 1.18), tgt2=(0.28, 0.24, 1.20),
            lens1=34.0, lens2=38.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, math.radians(-10)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(-26)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        rig["bounce_red"].data.energy = 55.0

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


def render_cover_still_9x16(rig):
    """Render HD 1080x1920 (24 samples) de la composicion heroica para portada_9x16.png."""
    scene = rig["scene"]
    reset_yale_rig(rig)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.eevee.taa_render_samples = 24
    scene.eevee.use_ssr = True
    scene.render.image_settings.file_format = "PNG"

    rig["subj"]["head"].rotation_euler = Euler((math.radians(6), 0, math.radians(-18)), "XYZ")
    rig["auth"]["head"].rotation_euler = Euler((math.radians(2), 0, math.radians(-12)), "XYZ")
    rig["bounce_red"].data.energy = 85.0

    cam, _ = pe.create_camera("Cam_Cover_9x16", location=(-1.55, -1.92, 1.52), target=(0.24, 0.20, 1.22), lens=35.0, dof_fstop=3.2)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time() - t0:.2f}s")


# ==============================================================================
# ESCENARIO B1: GRAFICA 3D NOIR 1% vs 65% (SHOT 02)
# ==============================================================================
def render_shot_02_grafica(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_ChartFloor", (0.020, 0.028, 0.045, 1.0), roughness=0.22, specular=0.75)
    pedestal_mat = pe.make_pbr_material("Mat_Pedestal", (0.06, 0.08, 0.12, 1.0), roughness=0.30, metallic=0.65)
    grid_em = pe.make_emissive_material("Mat_GridLine", pe.PALETTE["cyan"], strength=2.2)
    cyan_bar = pe.make_pbr_material("Mat_BarCyan", pe.PALETTE["cyan"], roughness=0.20, metallic=0.1, emission_color=pe.PALETTE["cyan"], emission_strength=2.8)
    red_bar = pe.make_pbr_material("Mat_BarRed", pe.PALETTE["red_alert"], roughness=0.18, metallic=0.1, emission_color=pe.PALETTE["red_alert"], emission_strength=4.2)
    amber_trim = pe.make_emissive_material("Mat_AmberTrim", pe.PALETTE["amber"], strength=5.0)

    pe.add_box("Floor", size=(16, 16, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    # Rejilla luminosa sutil de datos
    for g in range(-4, 5):
        pe.add_box(f"GridX_{g}", size=(8.0, 0.012, 0.006), location=(0, g * 0.8, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GridY_{g}", size=(0.012, 8.0, 0.006), location=(g * 0.8, 0, 0.004), mat=grid_em, bevel=0.0)

    # Pedestal base
    pe.add_box("PlinthBase", size=(3.2, 1.4, 0.14), location=(0, 0, 0.07), mat=pedestal_mat, bevel=0.02)

    # Barra izquierda: 1% (diminuta cian)
    bar1 = pe.add_box("Bar_1pct", size=(0.56, 0.56, 1.0), location=(-0.72, 0, 0.14), mat=cyan_bar, bevel=0.02)
    # Mover origen abajo mediante pivote
    piv1 = bpy.data.objects.new("Piv_Bar1", None)
    bpy.context.scene.collection.objects.link(piv1)
    piv1.location = (-0.72, 0, 0.14)
    bar1.parent = piv1
    bar1.location = (0, 0, 0.5)
    piv1.scale = (1.0, 1.0, 0.10)  # barra pequena (<1%)

    # Barra derecha: 65% (colosal roja subiendo con fuerza!)
    bar65 = pe.add_box("Bar_65pct", size=(0.64, 0.64, 1.0), location=(0.72, 0, 0.14), mat=red_bar, bevel=0.02)
    piv65 = bpy.data.objects.new("Piv_Bar65", None)
    bpy.context.scene.collection.objects.link(piv65)
    piv65.location = (0.72, 0, 0.14)
    bar65.parent = piv65
    bar65.location = (0, 0, 0.5)

    # Anillos de escala horizontales detras de la barra 65%
    for lv in (0.6, 1.2, 1.8, 2.4):
        pe.add_box(f"ScaleLine_{lv}", size=(2.8, 0.015, 0.015), location=(0, 0.65, 0.14 + lv), mat=amber_trim, bevel=0.0)

    # Animacion: barra roja dispara de 0.10 hasta 2.65!
    piv65.scale = (1.0, 1.0, 0.08)
    piv65.keyframe_insert(data_path="scale", frame=1)
    piv65.scale = (1.0, 1.0, 2.70)
    piv65.keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
    piv65.scale = (1.0, 1.0, 2.75)
    piv65.keyframe_insert(data_path="scale", frame=n_frames)

    # Silueta testigo al pie para transmitir escala monumental
    pe.create_minimal_character("ScaleWitness", role="subject", location=(-0.72, -0.58, 0.14), rotation_z=math.radians(-30), pose="thinking", expression="shock")

    pe.add_spot_light("Chart_Key", location=(-1.8, -2.5, 4.2), target=(0.2, 0, 1.3), energy=320.0, color=(0.95, 0.82, 0.65), spot_deg=55.0)
    pe.add_area_light("Chart_RimRed", location=(2.2, 1.4, 2.6), target=(0.72, 0, 1.5), energy=260.0, color=(1.0, 0.14, 0.14), size=1.8)
    pe.add_area_light("Chart_RimCyan", location=(-2.4, 1.5, 2.0), target=(-0.72, 0, 0.6), energy=190.0, color=(0.14, 0.72, 1.0), size=1.5)

    cam, tgt = pe.create_camera("Cam_02_Grafica", location=(-1.5, -3.6, 0.95), target=(0.0, 0.0, 0.75), lens=38.0, dof_fstop=3.2)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-1.55, -3.55, 0.85), loc2=(0.45, -3.75, 1.85),
        tgt1=(0.05, 0.0, 0.75), tgt2=(0.35, 0.0, 1.55),
        lens1=38.0, lens2=34.0,
    )

    out_path = os.path.join(OUT_DIR, "02_grafica_1_vs_65.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 02_grafica_1_vs_65.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO B2: ESTADO AGENTICO — CEREBRO / PILOTO AUTOMATICO 3D (SHOT 11)
# ==============================================================================
def render_shot_11_estado_agentico(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_MindFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.7)
    porcelain = pe.make_pbr_material("Mat_MindHead", (0.76, 0.80, 0.88, 1.0), roughness=0.22, coat=0.45)
    dark_metal = pe.make_pbr_material("Mat_MindRing", (0.08, 0.10, 0.14, 1.0), roughness=0.20, metallic=0.88)
    cyan_em = pe.make_emissive_material("Mat_MindCyan", pe.PALETTE["cyan"], strength=7.5)
    amber_em = pe.make_emissive_material("Mat_MindAmber", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_MindRed", pe.PALETTE["red_alert"], strength=6.0)

    pe.add_box("Floor", size=(16, 16, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Busto minimalista escultorico central (representando la mente humana)
    pe.add_cylinder("BustBase", radius=0.42, depth=0.14, location=(0, 0, 0.07), mat=dark_metal)
    pe.add_cylinder("BustNeck", radius=0.14, depth=0.38, location=(0, 0, 0.65), mat=porcelain)
    pe.add_sphere("BustShoulders", radius=0.42, location=(0, 0, 0.40), scale=(1.15, 0.72, 0.58), mat=dark_metal)
    pe.add_sphere("BustHead", radius=0.36, location=(0, 0, 1.18), scale=(0.90, 0.96, 1.14), mat=porcelain)

    # Anillos neuronales concentricos girando (piloto automatico activandose)
    rings = []
    for idx, (rad, mat, rot0) in enumerate([
        (0.56, cyan_em, (math.radians(22), math.radians(15), 0)),
        (0.72, amber_em, (math.radians(-30), math.radians(40), 0)),
        (0.88, red_em, (math.radians(55), math.radians(-20), 0)),
    ]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=rad,
            minor_radius=0.014,
            major_segments=48,
            minor_segments=12,
            location=(0, 0, 1.22),
            rotation=rot0,
        )
        r_obj = bpy.context.active_object
        r_obj.name = f"NeuralRing_{idx}"
        bpy.ops.object.shade_smooth()
        r_obj.data.materials.append(mat)
        rings.append(r_obj)

    # Haz vertical de control desde una figura/monolito de Autoridad arriba
    pe.add_cylinder("ControlBeam", radius=0.032, depth=2.2, location=(0, 0, 2.45), mat=cyan_em)
    pe.add_box("AuthorityCrown", size=(0.90, 0.16, 0.16), location=(0, 0, 2.38), mat=cyan_em, bevel=0.02)

    # Animacion de rotacion hipnotica de anillos (cambio de libre albedrio -> piloto automatico)
    for idx, r_obj in enumerate(rings):
        r_obj.keyframe_insert(data_path="rotation_euler", frame=1)
        speed = (1.0 if idx % 2 == 0 else -1.0) * math.radians(140 + idx * 50)
        r_obj.rotation_euler = Euler((r_obj.rotation_euler.x + speed * 0.4, r_obj.rotation_euler.y + speed, r_obj.rotation_euler.z + speed * 0.6), "XYZ")
        r_obj.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    pe.add_spot_light("Mind_Top", location=(0, -0.2, 3.8), target=(0, 0, 1.2), energy=360.0, color=(0.25, 0.78, 1.0), spot_deg=45.0)
    pe.add_area_light("Mind_KeyWarm", location=(-2.0, -1.8, 1.8), target=(0, 0, 1.1), energy=150.0, color=(1.0, 0.68, 0.30), size=1.4)
    pe.add_area_light("Mind_RimRed", location=(2.0, 1.4, 1.6), target=(0, 0, 1.2), energy=140.0, color=(1.0, 0.18, 0.18), size=1.4)

    cam, tgt = pe.create_camera("Cam_11_Agentic", location=(-1.4, -2.2, 1.55), target=(0, 0, 1.25), lens=44.0, dof_fstop=2.6)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-1.55, -2.35, 1.42), loc2=(1.25, -2.20, 1.72),
        tgt1=(0, 0, 1.22), tgt2=(0, 0, 1.32),
        lens1=44.0, lens2=50.0,
    )

    out_path = os.path.join(OUT_DIR, "11_estado_agentico_3d.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 11_estado_agentico_3d.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C1: MULTITUD 3D — 13 DE 20 (65%) ILUMINADOS EN ROJO (SHOT 12)
# ==============================================================================
def render_shot_12_multitud(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_CrowdFloor", (0.018, 0.026, 0.042, 1.0), roughness=0.25, specular=0.7)
    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # 20 figuras (4 filas x 5 columnas): exactamente 13 iluminadas en rojo/ambar (65%) y 7 oscuras/cian (35%)
    idx = 0
    for row in range(4):
        for col in range(5):
            x = (col - 2) * 0.95
            y = (row - 1.5) * 1.05
            is_obedient = idx < 13  # 13 / 20 = 65% exacto!
            role = "highlighted" if is_obedient else "shadow"
            accent = pe.PALETTE["red_alert"] if is_obedient else pe.PALETTE["cyan"]
            ch = pe.create_minimal_character(
                name=f"Crowd_{idx:02d}",
                role=role,
                location=(x, y, 0.0),
                rotation_z=math.radians(180),
                pose="standing",
                expression="tense" if is_obedient else "neutral",
                accent_color=accent,
            )
            # Base circular luminosa bajo cada uno de los 13 obedientes
            ring_mat = pe.make_emissive_material(f"Mat_Base_{'R' if is_obedient else 'C'}", accent, strength=5.0 if is_obedient else 1.4)
            pe.add_cylinder(f"CrowdPad_{idx:02d}", radius=0.34, depth=0.025, location=(x, y, 0.012), mat=ring_mat)

            # Leve inclinacion sincronizada en los 13 obedientes (obediencia en masa)
            if is_obedient:
                ch["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
                ch["head"].keyframe_insert(data_path="rotation_euler", frame=1)
                ch["head"].rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
                ch["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
            idx += 1

    pe.add_spot_light("Crowd_TopRed", location=(-0.5, -1.2, 5.2), target=(-0.2, -0.3, 0.8), energy=650.0, color=(1.0, 0.32, 0.22), spot_deg=65.0)
    pe.add_area_light("Crowd_RimCyan", location=(3.5, 4.0, 3.8), target=(0, 0.5, 1.0), energy=320.0, color=(0.16, 0.72, 1.0), size=3.0)
    pe.add_area_light("Crowd_Fill", location=(-3.5, -3.5, 2.8), target=(0, 0, 1.0), energy=120.0, color=(0.75, 0.82, 0.95), size=2.5)

    cam, tgt = pe.create_camera("Cam_12_Crowd", location=(-3.4, -4.6, 3.1), target=(0.0, -0.1, 0.95), lens=38.0, dof_fstop=3.8)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-3.3, -4.4, 3.25), loc2=(2.2, -4.2, 2.55),
        tgt1=(-0.2, -0.2, 0.90), tgt2=(0.2, 0.1, 0.95),
        lens1=38.0, lens2=42.0,
    )

    out_path = os.path.join(OUT_DIR, "12_multitud_65pct.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 12_multitud_65pct.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C2: ESPEJO MODERNO — CORREDOR CORPORATIVO + SOMBRA DE BATA (SHOT 13)
# ==============================================================================
def render_shot_13_espejo_moderno(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_HallFloor", (0.022, 0.030, 0.048, 1.0), roughness=0.20, specular=0.8)
    pillar_mat = pe.make_pbr_material("Mat_Pillar", (0.035, 0.048, 0.072, 1.0), roughness=0.45, metallic=0.35)
    cyan_strip = pe.make_emissive_material("Mat_HallCyan", pe.PALETTE["cyan"], strength=5.0)
    amber_strip = pe.make_emissive_material("Mat_HallAmber", pe.PALETTE["amber"], strength=6.5)

    pe.add_box("Floor", size=(10, 18, 0.1), location=(0, 3.0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("Ceiling", size=(10, 18, 0.1), location=(0, 3.0, 3.65), mat=pillar_mat, bevel=0.0)

    # Columnas arquitectonicas modernas creando tunel de perspectiva dramatica
    for py in (0.5, 2.2, 3.9, 5.6, 7.3):
        pe.add_box(f"PillarL_{py}", size=(0.38, 0.38, 3.6), location=(-1.65, py, 1.8), mat=pillar_mat, bevel=0.02)
        pe.add_box(f"PillarR_{py}", size=(0.38, 0.38, 3.6), location=(1.65, py, 1.8), mat=pillar_mat, bevel=0.02)
        pe.add_box(f"LightStripL_{py}", size=(0.03, 0.03, 3.4), location=(-1.44, py, 1.8), mat=cyan_strip, bevel=0.0)
        pe.add_box(f"LightStripR_{py}", size=(0.03, 0.03, 3.4), location=(1.44, py, 1.8), mat=cyan_strip, bevel=0.0)

    # Portal luminoso al fondo
    pe.add_box("BackPortal", size=(2.6, 0.08, 3.2), location=(0, 8.6, 1.6), mat=amber_strip, bevel=0.0)

    # Sujeto en primer plano enfrentando a la Autoridad imponente recortada a contraluz
    pe.create_minimal_character("ModernSubj", role="subject", location=(0.0, 0.2, 0.0), rotation_z=0.0, pose="standing", expression="doubt")
    auth = pe.create_minimal_character("ModernAuth", role="authority", location=(0.0, 4.4, 0.0), rotation_z=math.radians(180), pose="clipboard", expression="authoritative")

    # Autoridad avanza un paso ominoso hacia la camara
    auth["root"].location = Vector((0.0, 4.8, 0.0))
    auth["root"].keyframe_insert(data_path="location", frame=1)
    auth["root"].location = Vector((0.0, 3.4, 0.0))
    auth["root"].keyframe_insert(data_path="location", frame=n_frames)

    pe.add_spot_light("Hall_BackSpot", location=(0, 7.6, 2.8), target=(0, 1.8, 0.6), energy=750.0, color=(1.0, 0.72, 0.32), spot_deg=48.0)
    pe.add_area_light("Hall_FrontFill", location=(-1.2, -1.5, 2.2), target=(0, 0.4, 1.2), energy=95.0, color=(0.25, 0.65, 1.0), size=1.4)

    cam, tgt = pe.create_camera("Cam_13_Hall", location=(0.55, -1.65, 1.38), target=(0.0, 3.4, 1.25), lens=36.0, dof_fstop=2.8)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(0.58, -1.55, 1.32), loc2=(-0.35, -0.85, 1.48),
        tgt1=(0.0, 3.8, 1.25), tgt2=(0.0, 3.2, 1.32),
        lens1=36.0, lens2=48.0,
    )

    out_path = os.path.join(OUT_DIR, "13_espejo_moderno.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 13_espejo_moderno.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ORQUESTADOR PRINCIPAL
# ==============================================================================
def main():
    only_shots, force, skip_cover = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shots_by_id = {s["id"]: s for s in manifest["shots"]}
    yale_ids = [
        "01_hook_boton450v",
        "03_yale_1961_wide",
        "04_consola_voltios",
        "05_sujeto_closeup",
        "06_silueta_vidrio",
        "07_giro_cenital_cable",
        "08_autoridad_bata",
        "09_ots_orden_calma",
        "10_mano_temblando_450v",
        "14_cierre_cta_l01",
    ]

    def need_shot(sid):
        if only_shots is not None and sid not in only_shots:
            return False
        out_mp4 = os.path.join(OUT_DIR, f"{sid}.mp4")
        if (not force) and os.path.exists(out_mp4) and os.path.getsize(out_mp4) > 10_000:
            print(f"[SKIP] {sid}.mp4 ya existe ({os.path.getsize(out_mp4)} bytes)")
            return False
        return True

    t_global = time.time()

    # 1) Escenario Yale (10 planos + portada HD 9x16)
    yale_needed = [sid for sid in yale_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if yale_needed or need_cover:
        rig = build_stage_yale()
        for sid in yale_needed:
            render_yale_shot(rig, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_still_9x16(rig)

    # 2) Escenario Grafica 3D 1% vs 65%
    if need_shot("02_grafica_1_vs_65"):
        render_shot_02_grafica(shots_by_id["02_grafica_1_vs_65"]["blenderFrames24"])

    # 3) Escenario Estado Agentico 3D
    if need_shot("11_estado_agentico_3d"):
        render_shot_11_estado_agentico(shots_by_id["11_estado_agentico_3d"]["blenderFrames24"])

    # 4) Escenario Multitud 65%
    if need_shot("12_multitud_65pct"):
        render_shot_12_multitud(shots_by_id["12_multitud_65pct"]["blenderFrames24"])

    # 5) Escenario Espejo Moderno
    if need_shot("13_espejo_moderno"):
        render_shot_13_espejo_moderno(shots_by_id["13_espejo_moderno"]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-001 COMPLETADO en {(time.time() - t_global)/60.0:.2f} min ===")


if __name__ == "__main__":
    main()
