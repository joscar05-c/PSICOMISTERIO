# -*- coding: utf-8 -*-
"""
render_s004_escalonado.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE)
para el Short S-004 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"La trampa del compromiso escalonado: por qué nadie empieza en 450 voltios"

Caracteristicas:
- Lee src/shorts/s004/s004_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_450v_open
  en la Escalera Monumental de Voltaje 15V -> 450V.
- 5 escenarios Noir distintos (14 planos): Escalera de Voltaje 15V->450V, Laboratorio Yale 1961,
  Boveda "Pie en la Puerta", Cadena de Dominos Crecientes 3D y Trampa de Muros Concentricos.
- Preset Fast EEVEE: 720x1280 @ 24fps, 8 samples, SSR OFF, sombras 512.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s004", "s004_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s004")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (-1.05, -2.55, 1.32)
LOOP_CAM_TGT = (0.0, 2.25, 1.82)
LOOP_LENS = 36.0
LOOP_DOF = 3.2
LOOP_CHAR_LOC = (0.0, -0.35, 0.0)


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
    pe.configure_eevee_noir(scene, width=720, height=1280, fps=24, samples=8)
    scene.eevee.use_ssr = False
    scene.eevee.shadow_cube_size = "512"
    scene.eevee.shadow_cascade_size = "512"
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"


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
# ESCENARIO A: ESCALERA MONUMENTAL DE VOLTAJE 15V -> 450V (SHOTS 01, 05, 10, 14 + COVER)
# ==============================================================================
def build_stage_voltage_stairway():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_StairFloor", (0.014, 0.020, 0.036, 1.0), roughness=0.22, specular=0.75)
    step_mat = pe.make_pbr_material("Mat_StairObsidian", (0.04, 0.055, 0.085, 1.0), roughness=0.28, metallic=0.68)
    gate_mat = pe.make_pbr_material("Mat_SummitGate", (0.05, 0.06, 0.09, 1.0), roughness=0.22, metallic=0.82)
    red_em = pe.make_emissive_material("Mat_SummitRed", pe.PALETTE["red_alert"], strength=9.5)
    cyan_em = pe.make_emissive_material("Mat_StartCyan", pe.PALETTE["cyan"], strength=6.5)

    pe.add_box("Floor", size=(20, 24, 0.1), location=(0, 3.0, -0.05), mat=floor_mat, bevel=0.0)

    # 10 escalones monumentales ascendiendo de 15V (cian) -> ambar -> 450V (rojo critico)
    for i in range(10):
        t = i / 9.0
        # Gradiente progresivo cian -> ambar -> rojo
        if t < 0.5:
            k = t * 2.0
            col = (0.12 + 0.84 * k, 0.68 - 0.12 * k, 0.96 - 0.92 * k, 1.0)
        else:
            k = (t - 0.5) * 2.0
            col = (0.96 - 0.04 * k, 0.56 - 0.44 * k, 0.04 + 0.08 * k, 1.0)
        em = pe.make_emissive_material(f"Mat_StepGlow_{i}", col, strength=5.5 + t * 4.5)

        y = 0.65 + i * 0.58
        h = 0.26 + i * 0.28
        pe.add_box(f"VStep_{i}", size=(2.6, 0.54, h), location=(0, y, h / 2.0), mat=step_mat, bevel=0.015)
        pe.add_box(f"VStrip_{i}", size=(2.64, 0.04, 0.045), location=(0, y - 0.26, h - 0.03), mat=em, bevel=0.0)

    # Portal colosal rojo 450V en la cima (Y = 6.5, Z = 2.8)
    pe.add_box("SummitPillarL", size=(0.35, 0.45, 3.4), location=(-1.45, 6.45, 4.3), mat=gate_mat, bevel=0.02)
    pe.add_box("SummitPillarR", size=(0.35, 0.45, 3.4), location=(1.45, 6.45, 4.3), mat=gate_mat, bevel=0.02)
    pe.add_box("SummitHeader", size=(3.25, 0.45, 0.35), location=(0, 6.45, 5.95), mat=gate_mat, bevel=0.02)
    pe.add_box("SummitGlowCore", size=(2.5, 0.10, 3.1), location=(0, 6.55, 4.35), mat=red_em, bevel=0.0)

    # Barandas laterales sutiles con luz de guia
    pe.add_box("RailL", size=(0.06, 6.2, 0.06), location=(-1.40, 3.3, 1.9), rotation=(math.radians(25.5), 0, 0), mat=cyan_em, bevel=0.0)
    pe.add_box("RailR", size=(0.06, 6.2, 0.06), location=(1.40, 3.3, 1.9), rotation=(math.radians(25.5), 0, 0), mat=cyan_em, bevel=0.0)

    # Personaje protagonista al pie de la escalera (15V)
    walker = pe.create_minimal_character("StairWalker", role="subject", location=LOOP_CHAR_LOC, rotation_z=0.0, pose="standing", expression="doubt")
    pe.add_cylinder("StartPad", radius=0.45, depth=0.02, location=(0, -0.35, 0.01), mat=cyan_em)

    pe.add_spot_light("Stair_SummitRed", location=(0, 5.8, 6.2), target=(0, 2.5, 1.5), energy=900.0, color=(1.0, 0.14, 0.14), spot_deg=60.0)
    pe.add_spot_light("Stair_StartCyan", location=(-1.5, -2.0, 2.8), target=(0, -0.2, 1.0), energy=260.0, color=(0.16, 0.74, 1.0), spot_deg=50.0)
    pe.add_area_light("Stair_MidAmber", location=(2.6, 2.8, 3.6), target=(0, 2.8, 1.6), energy=280.0, color=(1.0, 0.65, 0.22), size=2.4)

    return {"scene": scene, "walker": walker}


def reset_stairway(rig):
    clear_anim(rig["walker"]["root"])
    clear_anim(rig["walker"]["head"])
    rig["walker"]["root"].location = Vector(LOOP_CHAR_LOC)
    rig["walker"]["head"].rotation_euler = Euler((math.radians(-16), 0, 0), "XYZ")


def render_stairway_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    reset_stairway(rig)
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_450v_open":
        # BUCLE INICIO: Frame 1 == EXACTAMENTE LOOP_CAM_LOC / LOOP_CAM_TGT / LOOP_LENS!
        # Luego la camara asciende rapidamente hacia la cima roja de 450V!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.25, 2.65, 3.15),
            tgt1=LOOP_CAM_TGT, tgt2=(0.0, 6.45, 4.35),
            lens1=LOOP_LENS, lens2=42.0,
        )

    elif shot_id == "05_subida_de_15_en_15":
        # Plano lateral deslizandose a lo largo de los escalones cian -> ambar -> rojo!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(2.65, 0.25, 1.15), loc2=(2.45, 4.95, 3.35),
            tgt1=(0.0, 1.10, 0.70), tgt2=(0.0, 5.20, 2.65),
            lens1=40.0, lens2=42.0,
        )

    elif shot_id == "10_cruce_de_linea_sin_notarlo":
        # Personaje arriba en el escalon 8 (banado en rojo 450V), camara mirando desde arriba la enorme altura subida!
        rig["walker"]["root"].location = Vector((0.0, 5.25, 2.52))
        rig["walker"]["head"].rotation_euler = Euler((math.radians(10), 0, 0), "XYZ")
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.55, 3.10, 4.65), loc2=(1.25, 3.80, 4.15),
            tgt1=(0.0, 5.25, 3.55), tgt2=(0.0, 5.65, 3.85),
            lens1=34.0, lens2=40.0,
        )

    elif shot_id == "14_cierre_loop_close":
        # BUCLE CIERRE: Desciende suavemente por la escalera y aterriza EXACTO en LOOP_CAM_LOC en end_f!
        end_f = max(3, n_frames - 2)
        cam.location = Vector((1.15, 0.45, 2.65))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.0, 3.60, 2.85))
        tgt.keyframe_insert(data_path="location", frame=1)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=end_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=n_frames)

        cam.data.lens = 32.0
        cam.data.keyframe_insert(data_path="lens", frame=1)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=end_f)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=n_frames)

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


def render_cover_s004_9x16(rig):
    scene = rig["scene"]
    reset_stairway(rig)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.eevee.taa_render_samples = 24
    scene.eevee.use_ssr = True
    scene.render.image_settings.file_format = "PNG"

    cam, _ = pe.create_camera("Cam_Cover_S004", location=(-0.95, -2.75, 1.25), target=(0.0, 2.65, 2.05), lens=34.0, dof_fstop=3.2)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time() - t0:.2f}s")


# ==============================================================================
# ESCENARIO B: LABORATORIO YALE 1961 (SHOTS 02, 03, 04, 08)
# ==============================================================================
def build_stage_yale_s004():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_Floor", pe.PALETTE["floor_slate"], roughness=0.30, specular=0.65, bump_scale=12.0, bump_strength=0.04)
    wall_mat = pe.make_pbr_material("Mat_Wall", pe.PALETTE["wall_noir"], roughness=0.65, bump_scale=8.0, bump_strength=0.05)
    desk_mat = pe.make_pbr_material("Mat_Desk", pe.PALETTE["desk_wood"], roughness=0.36, bump_scale=18.0, bump_strength=0.04)
    metal_mat = pe.make_pbr_material("Mat_ConsoleMetal", pe.PALETTE["metal_dark"], roughness=0.26, metallic=0.78)
    trim_mat = pe.make_pbr_material("Mat_MetalTrim", pe.PALETTE["metal_brushed"], roughness=0.22, metallic=0.90)
    cyan_em = pe.make_emissive_material("Mat_CyanGlow", pe.PALETTE["cyan"], strength=6.5)
    amber_em = pe.make_emissive_material("Mat_AmberGlow", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_RedGlow", pe.PALETTE["red_alert"], strength=9.5)

    pe.add_box("Floor", size=(14, 14, 0.1), location=(0, 0.5, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(12, 0.2, 5.2), location=(0, 2.75, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("LeftWall", size=(0.2, 12, 5.2), location=(-3.6, 0.5, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("RightWall", size=(0.2, 12, 5.2), location=(3.6, 0.5, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("ObsTopStrip", size=(3.55, 0.04, 0.035), location=(0, 2.52, 2.49), mat=cyan_em, bevel=0.0)
    pe.add_box("ObsBotStrip", size=(3.55, 0.04, 0.025), location=(0, 2.52, 1.01), mat=cyan_em, bevel=0.0)

    pe.add_box("DeskTop", size=(2.3, 1.08, 0.08), location=(0, 0.55, 0.76), mat=desk_mat, bevel=0.015)
    for lx, ly in ((-1.02, 0.10), (1.02, 0.10), (-1.02, 1.00), (1.02, 1.00)):
        pe.add_cylinder(f"DeskLeg_{lx}_{ly}", radius=0.036, depth=0.74, location=(lx, ly, 0.37), mat=metal_mat)

    pe.add_box("ChairSeat", size=(0.48, 0.46, 0.06), location=(-0.15, -0.34, 0.46), mat=metal_mat, bevel=0.015)
    pe.add_box("ChairBack", size=(0.46, 0.06, 0.52), location=(-0.15, -0.55, 0.74), mat=metal_mat, bevel=0.015)
    pe.add_cylinder("ChairPost", radius=0.04, depth=0.44, location=(-0.15, -0.34, 0.22), mat=trim_mat)

    pe.add_box("ConsoleBase", size=(1.32, 0.54, 0.26), location=(-0.08, 0.52, 0.93), mat=metal_mat, bevel=0.018)
    pe.add_box("ConsolePanel", size=(1.24, 0.46, 0.04), location=(-0.08, 0.48, 1.07), rotation=(math.radians(-18), 0, 0), mat=trim_mat, bevel=0.008)

    switches = []
    for i in range(12):
        sx = -0.58 + i * 0.086
        col = pe.PALETTE["cyan"] if i < 4 else (pe.PALETTE["amber"] if i < 8 else pe.PALETTE["red_alert"])
        led_mat = pe.make_emissive_material(f"Mat_Led_{i}", col, strength=6.5 if i < 8 else 9.5)
        sw = pe.add_box(f"Switch_{i}", size=(0.020, 0.020, 0.085), location=(sx, 0.43, 1.11), rotation=(math.radians(26), 0, 0), mat=trim_mat, bevel=0.003)
        pe.add_sphere(f"Led_{i}", radius=0.016, location=(sx, 0.535, 1.138), mat=led_mat, segments=14, rings=10)
        switches.append(sw)

    pe.add_cylinder("DialRim", radius=0.098, depth=0.032, location=(0.40, 0.575, 1.135), rotation=(math.radians(72), 0, 0), mat=trim_mat)
    pe.add_cylinder("DialFace", radius=0.080, depth=0.036, location=(0.40, 0.568, 1.135), rotation=(math.radians(72), 0, 0), mat=amber_em)
    pe.add_cylinder("DangerButtonBase", radius=0.062, depth=0.032, location=(0.40, 0.37, 1.09), rotation=(math.radians(-18), 0, 0), mat=metal_mat)
    pe.add_cylinder("DangerButtonRed", radius=0.044, depth=0.048, location=(0.40, 0.365, 1.108), rotation=(math.radians(-18), 0, 0), mat=red_em)

    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    subj = pe.create_minimal_character("Sujeto", role="subject", location=(-0.15, -0.28, 0.0), rotation_z=math.radians(4), pose="seated_console", expression="tense")
    pe.create_minimal_character("Autoridad", role="authority", location=(0.82, 0.05, 0.0), rotation_z=math.radians(65), pose="clipboard", expression="authoritative")

    pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=280.0, color=(1.0, 0.74, 0.38), spot_deg=64.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=210.0, color=(0.18, 0.72, 1.0), size=1.8)
    pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=165.0, color=(0.45, 0.82, 1.0), size=1.4)
    bounce_red = pe.add_area_light("Bounce_Red_Console", location=(0.38, 0.35, 1.25), target=(-0.10, -0.10, 1.18), energy=40.0, color=(1.0, 0.14, 0.10), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.0, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=45.0, color=(0.35, 0.50, 0.72), size=2.4)

    return {"scene": scene, "subj": subj, "switches": switches, "bounce_red": bounce_red}


def render_yale_shot_s004(rig, shot_id, n_frames):
    scene = rig["scene"]
    for obj in [rig["subj"]["head"], rig["subj"]["torso"], rig["subj"]["arm_r"], rig["switches"][0], rig["bounce_red"].data]:
        clear_anim(obj)
    rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["torso"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74), 0, math.radians(6)), "XYZ")
    rig["switches"][0].rotation_euler = Euler((math.radians(26), 0, 0), "XYZ")
    rig["bounce_red"].data.energy = 42.0

    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-1.4, -1.5, 1.4), target=(0, 0.2, 1.1), lens=44.0, dof_fstop=2.6)
    scene.camera = cam

    if shot_id == "02_si_empezara_alto_rechazo":
        # Rechazo inmediato: Sujeto echa el torso y mano hacia atras alejandose de los 450V!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.95, 0.25, 1.44), loc2=(-1.25, 0.10, 1.38),
            tgt1=(-0.05, -0.12, 1.24), tgt2=(-0.15, -0.26, 1.26),
            lens1=44.0, lens2=52.0,
        )
        rig["subj"]["torso"].rotation_euler = Euler((math.radians(10), 0, 0), "XYZ")
        rig["subj"]["torso"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["torso"].rotation_euler = Euler((math.radians(-12), 0, math.radians(14)), "XYZ")
        rig["subj"]["torso"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
        rig["subj"]["head"].rotation_euler = Euler((0, 0, math.radians(-12)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(-6), 0, math.radians(28)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.6))

    elif shot_id == "03_el_truco_de_los_15v":
        # Macro limpio sobre la PRIMERA palanca cian (15V) bajando suavemente!
        cam.data.dof.aperture_fstop = 2.2
        rig["bounce_red"].data.energy = 12.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.95, 0.08, 1.40), loc2=(-0.74, 0.22, 1.28),
            tgt1=(-0.56, 0.46, 1.12), tgt2=(-0.58, 0.45, 1.12),
            lens1=48.0, lens2=64.0,
        )
        flip_f = int(n_frames * 0.42)
        rig["switches"][0].rotation_euler = Euler((math.radians(28), 0, 0), "XYZ")
        rig["switches"][0].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["switches"][0].rotation_euler = Euler((math.radians(28), 0, 0), "XYZ")
        rig["switches"][0].keyframe_insert(data_path="rotation_euler", frame=flip_f)
        rig["switches"][0].rotation_euler = Euler((math.radians(-30), 0, 0), "XYZ")
        rig["switches"][0].keyframe_insert(data_path="rotation_euler", frame=min(n_frames, flip_f + 5))

    elif shot_id == "04_cosquilleo_inofensivo":
        # Sujeto relajado asintiendo suavemente ante la luz cian inofensiva
        rig["bounce_red"].data.energy = 10.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.54, 0.42, 1.36), loc2=(-0.36, 0.48, 1.32),
            tgt1=(-0.15, -0.22, 1.25), tgt2=(-0.15, -0.22, 1.27),
            lens1=54.0, lens2=62.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(-6)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(16), 0, math.radians(4)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.5))
        rig["subj"]["head"].rotation_euler = Euler((math.radians(6), 0, math.radians(2)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "08_justificar_el_siguiente":
        # Perfil tenso dudando en la zona ambar/roja (120V -> 135V)
        rig["bounce_red"].data.energy = 68.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.30, -0.06, 1.36), loc2=(-1.02, 0.12, 1.28),
            tgt1=(-0.10, -0.10, 1.22), tgt2=(-0.10, -0.08, 1.22),
            lens1=46.0, lens2=56.0,
        )
        for frac, rz in [(0.0, -6), (0.35, 16), (0.7, -14), (1.0, 6)]:
            fr = max(1, min(n_frames, int(frac * (n_frames - 1)) + 1))
            rig["subj"]["head"].rotation_euler = Euler((math.radians(14), 0, math.radians(rz)), "XYZ")
            rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=fr)

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C: BOVEDA "PIE EN LA PUERTA" (SHOTS 06, 12)
# ==============================================================================
def build_stage_foot_in_door():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_DoorFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    wall_mat = pe.make_pbr_material("Mat_DoorWall", (0.03, 0.042, 0.065, 1.0), roughness=0.55)
    door_mat = pe.make_pbr_material("Mat_VaultDoor", (0.055, 0.068, 0.095, 1.0), roughness=0.26, metallic=0.82)
    amber_em = pe.make_emissive_material("Mat_WedgeAmber", pe.PALETTE["amber"], strength=9.0)
    red_em = pe.make_emissive_material("Mat_InsideRed", pe.PALETTE["red_alert"], strength=8.0)

    pe.add_box("Floor", size=(16, 16, 0.1), location=(0, 1.0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("WallL", size=(4.0, 0.3, 4.5), location=(-2.75, 1.0, 2.25), mat=wall_mat, bevel=0.0)
    pe.add_box("WallR", size=(4.0, 0.3, 4.5), location=(2.75, 1.0, 2.25), mat=wall_mat, bevel=0.0)
    pe.add_box("WallTop", size=(1.6, 0.3, 1.8), location=(0.0, 1.0, 3.60), mat=wall_mat, bevel=0.0)
    pe.add_box("BackRedPanel", size=(2.6, 0.1, 3.4), location=(0, 3.8, 1.7), mat=red_em, bevel=0.0)

    # Hoja de puerta pesada con bisagra a la izquierda (-0.75, 1.0, 0)
    door_piv = bpy.data.objects.new("VaultDoorPivot", None)
    bpy.context.scene.collection.objects.link(door_piv)
    door_piv.location = (-0.75, 1.0, 0.0)
    pe.add_box("VaultDoorLeaf", size=(1.50, 0.14, 2.70), location=(0.75, 0.0, 1.35), mat=door_mat, bevel=0.015, parent=door_piv)

    # Cuna luminosa ambar ("el pequeno favor / pie en la puerta") en el umbral derecho
    wedge = pe.add_box("AmberWedge", size=(0.14, 0.36, 0.10), location=(0.68, 0.85, 0.05), rotation=(0, 0, math.radians(-12)), mat=amber_em, bevel=0.01)

    pe.add_spot_light("Vault_BackRed", location=(0, 2.8, 2.0), target=(0, -0.6, 0.6), energy=720.0, color=(1.0, 0.18, 0.14), spot_deg=55.0)
    pe.add_area_light("Vault_FrontCyan", location=(-1.8, -2.2, 2.2), target=(0.2, 1.0, 1.2), energy=140.0, color=(0.18, 0.68, 1.0), size=2.0)

    return {"scene": scene, "door_piv": door_piv, "wedge": wedge}


def render_foot_door_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["door_piv"])
    clear_anim(rig["wedge"])
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0.6, -1.8, 1.2), target=(0.2, 1.0, 1.1), lens=40.0, dof_fstop=2.8)
    scene.camera = cam

    if shot_id == "06_compromiso_escalonado_nombre":
        # Puerta entreabierta por la cuna ambar -> se abre de par en par revelando el rojo intenso!
        rig["wedge"].location = Vector((0.68, 0.96, 0.05))
        rig["door_piv"].rotation_euler = Euler((0, 0, math.radians(10)), "XYZ")
        rig["door_piv"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["door_piv"].rotation_euler = Euler((0, 0, math.radians(68)), "XYZ")
        rig["door_piv"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.95, -1.95, 1.25), loc2=(0.25, -1.15, 1.42),
            tgt1=(0.35, 1.0, 1.15), tgt2=(0.0, 2.2, 1.35),
            lens1=38.0, lens2=44.0,
        )
    elif shot_id == "12_siempre_empieza_chico":
        # Macro al nivel del suelo: la pequena cuna ambar deslizandose suavemente bajo la puerta oscura!
        cam.data.dof.aperture_fstop = 2.0
        rig["door_piv"].rotation_euler = Euler((0, 0, math.radians(12)), "XYZ")
        rig["wedge"].location = Vector((0.68, 0.35, 0.05))
        rig["wedge"].keyframe_insert(data_path="location", frame=1)
        rig["wedge"].location = Vector((0.68, 0.98, 0.05))
        rig["wedge"].keyframe_insert(data_path="location", frame=int(n_frames * 0.65))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.35, -0.35, 0.38), loc2=(1.05, 0.15, 0.28),
            tgt1=(0.68, 0.78, 0.12), tgt2=(0.68, 0.96, 0.14),
            lens1=48.0, lens2=60.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO D: CADENA DE DOMINOS CRECIENTES (SHOTS 07, 09)
# ==============================================================================
def build_stage_dominoes():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_DomFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.76)
    dom_mat = pe.make_pbr_material("Mat_DomObsidian", (0.045, 0.06, 0.09, 1.0), roughness=0.24, metallic=0.78)
    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 3.0, -0.05), mat=floor_mat, bevel=0.0)

    # 12 dominos monoliticos creciendo desde 0.6m (cian) hasta 2.8m (rojo alerta)!
    pivs = []
    y_cursor = -1.2
    for i in range(12):
        t = i / 11.0
        h = 0.65 + t * 2.20
        w = 0.32 + t * 0.55
        thick = 0.08 + t * 0.08
        if t < 0.5:
            k = t * 2.0
            col = (0.12 + 0.84 * k, 0.68 - 0.12 * k, 0.96 - 0.92 * k, 1.0)
        else:
            k = (t - 0.5) * 2.0
            col = (0.96 - 0.04 * k, 0.56 - 0.44 * k, 0.04 + 0.08 * k, 1.0)
        em = pe.make_emissive_material(f"Mat_DomEdge_{i}", col, strength=6.0 + t * 4.0)

        piv = bpy.data.objects.new(f"DomPiv_{i}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (0.0, y_cursor, 0.0)
        pe.add_box(f"DomBody_{i}", size=(w, thick, h), location=(0, 0, h / 2.0), mat=dom_mat, bevel=0.012, parent=piv)
        pe.add_box(f"DomTop_{i}", size=(w + 0.01, thick + 0.01, 0.04), location=(0, 0, h), mat=em, bevel=0.0, parent=piv)
        pivs.append(piv)
        y_cursor += 0.36 + t * 0.62

    # Personaje al final de la cadena mirando la sombra de los monolitos gigantes
    pe.create_minimal_character("DomWitness", role="subject", location=(0.0, y_cursor + 0.35, 0.0), rotation_z=math.radians(180), pose="standing", expression="shock")

    pe.add_spot_light("Dom_TopAmber", location=(-2.0, 2.0, 6.0), target=(0, 2.5, 1.2), energy=650.0, color=(1.0, 0.68, 0.28), spot_deg=65.0)
    pe.add_area_light("Dom_RimRed", location=(3.0, 6.5, 3.8), target=(0, 4.5, 1.8), energy=360.0, color=(1.0, 0.14, 0.14), size=2.4)
    pe.add_area_light("Dom_RimCyan", location=(-2.5, -2.5, 2.2), target=(0, -0.5, 0.8), energy=220.0, color=(0.14, 0.72, 1.0), size=1.8)

    return {"scene": scene, "pivs": pivs}


def render_domino_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for p in rig["pivs"]:
        clear_anim(p)
    scene.frame_start = 1
    scene.frame_end = n_frames

    # Reaccion en cadena secuencial
    for i, p in enumerate(rig["pivs"]):
        t_start = max(1, int((i / 11.0) * (n_frames * 0.72)) + 1)
        t_end = min(n_frames, t_start + 12)
        p.rotation_euler = Euler((0, 0, 0), "XYZ")
        p.keyframe_insert(data_path="rotation_euler", frame=1)
        p.rotation_euler = Euler((0, 0, 0), "XYZ")
        p.keyframe_insert(data_path="rotation_euler", frame=t_start)
        p.rotation_euler = Euler((math.radians(-62 if i < 11 else -42), 0, 0), "XYZ")
        p.keyframe_insert(data_path="rotation_euler", frame=t_end)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-2.2, -2.2, 1.4), target=(0, 1.5, 1.0), lens=36.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "07_trampa_de_la_coherencia":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.95, -2.25, 1.15), loc2=(-2.65, 2.85, 2.35),
            tgt1=(0.0, -0.20, 0.75), tgt2=(0.0, 3.60, 1.55),
            lens1=38.0, lens2=36.0,
        )
    elif shot_id == "09_parar_es_admitir_error":
        # Contrapicado tenso desde el final viendo caer los monolitos rojos gigantes hacia el Sujeto!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.85, 6.20, 1.15), loc2=(1.25, 4.90, 1.55),
            tgt1=(0.0, 3.20, 1.55), tgt2=(0.0, 4.80, 1.65),
            lens1=34.0, lens2=40.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO E: TRAMPA DE MUROS CONCENTRICOS + RUPTURA EN 15V (SHOTS 11, 13)
# ==============================================================================
def build_stage_modern_trap():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_TrapFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.75)
    wall_mat = pe.make_pbr_material("Mat_TrapWall", (0.045, 0.058, 0.088, 1.0), roughness=0.25, metallic=0.75)
    red_em = pe.make_emissive_material("Mat_TrapRed", pe.PALETTE["red_alert"], strength=7.5)
    cyan_em = pe.make_emissive_material("Mat_EscapeCyan", pe.PALETTE["cyan"], strength=8.0)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # 4 muros monoliticos rodeando al personaje que se elevan y cierran como jaula progresiva
    walls = []
    for name, loc, sz in [
        ("TrapW_N", (0.0, 1.25, 0.0), (2.4, 0.12, 2.2)),
        ("TrapW_S", (0.0, -1.25, 0.0), (2.4, 0.12, 2.2)),
        ("TrapW_W", (-1.25, 0.0, 0.0), (0.12, 2.4, 2.2)),
        ("TrapW_E", (1.25, 0.0, 0.0), (0.12, 2.4, 2.2)),
    ]:
        piv = bpy.data.objects.new(f"{name}_Piv", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = loc
        pe.add_box(name, size=sz, location=(0, 0, sz[2] / 2.0), mat=wall_mat, bevel=0.015, parent=piv)
        pe.add_box(f"{name}_Top", size=(sz[0] + 0.02, sz[1] + 0.02, 0.04), location=(0, 0, sz[2]), mat=red_em, bevel=0.0, parent=piv)
        walls.append(piv)

    subj = pe.create_minimal_character("TrapSubj", role="subject", location=(0, 0, 0), rotation_z=math.radians(180), pose="standing", expression="tense")
    pad = pe.add_cylinder("EscapePad", radius=0.52, depth=0.025, location=(0, -2.2, 0.012), mat=cyan_em)

    pe.add_spot_light("Trap_Top", location=(0, -0.5, 4.8), target=(0, 0, 1.0), energy=480.0, color=(1.0, 0.24, 0.20), spot_deg=58.0)
    esc_spot = pe.add_spot_light("Trap_EscapeCyan", location=(0, -3.5, 3.2), target=(0, -1.8, 0.9), energy=260.0, color=(0.14, 0.78, 1.0), spot_deg=42.0)

    return {"scene": scene, "walls": walls, "subj": subj, "esc_spot": esc_spot}


def render_trap_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for w in rig["walls"]:
        clear_anim(w)
    clear_anim(rig["subj"]["root"])
    clear_anim(rig["esc_spot"].data)
    scene.frame_start = 1
    scene.frame_end = n_frames

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-2.4, -3.2, 2.8), target=(0, 0, 1.0), lens=36.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "11_trampa_cotidiana_ejemplos":
        # Los 4 muros suben progresivamente atrapando al personaje en el centro!
        rig["subj"]["root"].location = Vector((0, 0, 0))
        rig["esc_spot"].data.energy = 60.0
        for idx, w in enumerate(rig["walls"]):
            t0 = max(1, int(idx * (n_frames * 0.14)) + 1)
            t1 = min(n_frames, t0 + 22)
            w.scale = (1.0, 1.0, 0.08)
            w.keyframe_insert(data_path="scale", frame=1)
            w.scale = (1.0, 1.0, 0.08)
            w.keyframe_insert(data_path="scale", frame=t0)
            w.scale = (1.0, 1.0, 1.0)
            w.keyframe_insert(data_path="scale", frame=t1)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-2.55, -2.95, 3.85), loc2=(2.25, -2.75, 4.35),
            tgt1=(0, 0, 0.85), tgt2=(0, 0, 0.95),
            lens1=34.0, lens2=38.0,
        )

    elif shot_id == "13_antidoto_cortar_en_15v":
        # Regla de oro: corta en 15V! El muro frontal queda bajo y el personaje sale decidido hacia la luz cian!
        for idx, w in enumerate(rig["walls"]):
            w.scale = (1.0, 1.0, 0.12 if idx == 1 else 0.35)
        rig["esc_spot"].data.energy = 580.0
        rig["subj"]["root"].location = Vector((0, -0.3, 0))
        rig["subj"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["subj"]["root"].location = Vector((0, -2.2, 0))
        rig["subj"]["root"].keyframe_insert(data_path="location", frame=n_frames)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.55, -3.65, 1.55), loc2=(-0.85, -4.15, 1.38),
            tgt1=(0, -0.6, 1.15), tgt2=(0, -2.0, 1.18),
            lens1=38.0, lens2=46.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ORQUESTADOR PRINCIPAL
# ==============================================================================
def main():
    only_shots, force, skip_cover = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shots_by_id = {s["id"]: s for s in manifest["shots"]}

    def need_shot(sid):
        if only_shots is not None and sid not in only_shots:
            return False
        out_mp4 = os.path.join(OUT_DIR, f"{sid}.mp4")
        if (not force) and os.path.exists(out_mp4) and os.path.getsize(out_mp4) > 10_000:
            print(f"[SKIP] {sid}.mp4 ya existe")
            return False
        return True

    t_global = time.time()

    # 1) Escenario A: Escalera 15V->450V + Bucle (01, 05, 10, 14) + Cover HD
    stair_ids = ["01_hook_450v_open", "05_subida_de_15_en_15", "10_cruce_de_linea_sin_notarlo", "14_cierre_loop_close"]
    stair_needed = [sid for sid in stair_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if stair_needed or need_cover:
        rig_st = build_stage_voltage_stairway()
        for sid in stair_needed:
            render_stairway_shot(rig_st, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s004_9x16(rig_st)

    # 2) Escenario B: Laboratorio Yale (02, 03, 04, 08)
    yale_ids = ["02_si_empezara_alto_rechazo", "03_el_truco_de_los_15v", "04_cosquilleo_inofensivo", "08_justificar_el_siguiente"]
    yale_needed = [sid for sid in yale_ids if need_shot(sid)]
    if yale_needed:
        rig_y = build_stage_yale_s004()
        for sid in yale_needed:
            render_yale_shot_s004(rig_y, sid, shots_by_id[sid]["blenderFrames24"])

    # 3) Escenario C: Boveda Pie en la Puerta (06, 12)
    door_ids = ["06_compromiso_escalonado_nombre", "12_siempre_empieza_chico"]
    door_needed = [sid for sid in door_ids if need_shot(sid)]
    if door_needed:
        rig_d = build_stage_foot_in_door()
        for sid in door_needed:
            render_foot_door_shot(rig_d, sid, shots_by_id[sid]["blenderFrames24"])

    # 4) Escenario D: Cadena de Dominos Crecientes (07, 09)
    dom_ids = ["07_trampa_de_la_coherencia", "09_parar_es_admitir_error"]
    dom_needed = [sid for sid in dom_ids if need_shot(sid)]
    if dom_needed:
        rig_dm = build_stage_dominoes()
        for sid in dom_needed:
            render_domino_shot(rig_dm, sid, shots_by_id[sid]["blenderFrames24"])

    # 5) Escenario E: Trampa de Muros Concentricos (11, 13)
    trap_ids = ["11_trampa_cotidiana_ejemplos", "13_antidoto_cortar_en_15v"]
    trap_needed = [sid for sid in trap_ids if need_shot(sid)]
    if trap_needed:
        rig_t = build_stage_modern_trap()
        for sid in trap_needed:
            render_trap_shot(rig_t, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-004 COMPLETADO en {(time.time() - t_global)/60.0:.2f} min ===")


if __name__ == "__main__":
    main()
