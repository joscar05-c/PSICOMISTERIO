# -*- coding: utf-8 -*-
"""
render_s002_frases.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE)
para el Short S-002 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"Las 4 frases exactas con las que un desconocido te hace obedecer sin amenazas"

Caracteristicas:
- Lee src/shorts/s002/s002_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: El ultimo frame de 14_cierre_loop_close coincide con el frame 1
  de 01_hook_loop_open en camara, objetivo, lente, iluminacion y pose de personajes.
- 14 planos distintos en 5 sets Noir (Laboratorio Yale + Puerta Abierta, Escalera de 4 Niveles 3D,
  Monolito Institucional 3D, Anfiteatro Circular 65% y Sala de Juntas Moderna).
- Preset oficial Fast EEVEE: 720x1280 @ 24fps, 8 samples, SSR OFF, sombras 512.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s002", "s002_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s002")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (-0.24, 0.72, 1.48)
LOOP_CAM_TGT = (0.82, 0.05, 1.44)
LOOP_LENS = 44.0
LOOP_DOF = 2.8
LOOP_AUTH_HEAD = (math.radians(4), 0.0, math.radians(-6))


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
# ESCENARIO A: LABORATORIO YALE + PROTOCOLO EN MESA + PUERTA DE SALIDA ABIERTA
# ==============================================================================
def build_stage_yale_s002():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_Floor", pe.PALETTE["floor_slate"], roughness=0.28, specular=0.68, bump_scale=12.0, bump_strength=0.04)
    wall_mat = pe.make_pbr_material("Mat_Wall", pe.PALETTE["wall_noir"], roughness=0.65, bump_scale=8.0, bump_strength=0.05)
    desk_mat = pe.make_pbr_material("Mat_Desk", pe.PALETTE["desk_wood"], roughness=0.36, bump_scale=18.0, bump_strength=0.04)
    metal_mat = pe.make_pbr_material("Mat_ConsoleMetal", pe.PALETTE["metal_dark"], roughness=0.26, metallic=0.78)
    trim_mat = pe.make_pbr_material("Mat_MetalTrim", pe.PALETTE["metal_brushed"], roughness=0.22, metallic=0.90)
    dossier_mat = pe.make_pbr_material("Mat_Dossier", (0.14, 0.10, 0.07, 1.0), roughness=0.50)
    paper_mat = pe.make_pbr_material("Mat_PaperClean", (0.92, 0.90, 0.84, 1.0), roughness=0.70)
    door_mat = pe.make_pbr_material("Mat_ExitDoor", (0.09, 0.11, 0.15, 1.0), roughness=0.40, metallic=0.35)
    glass_wall_mat = pe.make_pbr_material("Mat_OneWayGlass", (0.06, 0.22, 0.34, 1.0), roughness=0.08, metallic=0.15, coat=0.85)
    glass_wall_mat.blend_method = "BLEND"
    glass_wall_mat.shadow_method = "NONE"
    for node in glass_wall_mat.node_tree.nodes:
        if node.type == "BSDF_PRINCIPLED":
            node.inputs["Alpha"].default_value = 0.24

    cyan_em = pe.make_emissive_material("Mat_CyanGlow", pe.PALETTE["cyan"], strength=5.5)
    amber_em = pe.make_emissive_material("Mat_AmberGlow", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_RedGlow", pe.PALETTE["red_alert"], strength=9.5)
    exit_glow = pe.make_emissive_material("Mat_ExitHallGlow", (1.0, 0.86, 0.62, 1.0), strength=6.5)
    green_exit = pe.make_emissive_material("Mat_ExitSign", pe.PALETTE["emerald"], strength=5.5)

    # Piso y paredes principales
    pe.add_box("Floor", size=(16.0, 14.0, 0.1), location=(-0.5, 0.5, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(12.0, 0.2, 5.2), location=(0, 2.75, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("RightWall", size=(0.2, 12.0, 5.2), location=(3.6, 0.5, 2.6), mat=wall_mat, bevel=0.0)

    # Pared izquierda con HUECO REAL para la PUERTA ABIERTA (X = -2.65, Y = -1.20 .. -0.15)
    pe.add_box("LeftWall_Back", size=(0.2, 4.0, 5.2), location=(-2.65, 1.85, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("LeftWall_Front", size=(0.2, 4.0, 5.2), location=(-2.65, -3.20, 2.6), mat=wall_mat, bevel=0.0)
    pe.add_box("LeftWall_Top", size=(0.2, 1.15, 2.8), location=(-2.65, -0.68, 3.80), mat=wall_mat, bevel=0.0)
    # Marco de puerta + hoja abierta 38 grados hacia afuera + pasillo iluminado detras!
    pe.add_box("DoorFrame_Top", size=(0.26, 1.18, 0.10), location=(-2.65, -0.68, 2.40), mat=metal_mat, bevel=0.01)
    pe.add_box("DoorFrame_L", size=(0.26, 0.10, 2.40), location=(-2.65, -1.22, 1.20), mat=metal_mat, bevel=0.01)
    pe.add_box("DoorFrame_R", size=(0.26, 0.10, 2.40), location=(-2.65, -0.14, 1.20), mat=metal_mat, bevel=0.01)
    # Cartel minimalista verde luminoso sobre la puerta (SALIDA)
    pe.add_box("ExitSignBox", size=(0.06, 0.44, 0.14), location=(-2.50, -0.68, 2.62), mat=green_exit, bevel=0.008)
    # Hoja de puerta abierta entreabierta dejando pasar luz calida de libertad
    pe.add_box("OpenDoorLeaf", size=(0.08, 1.02, 2.34), location=(-3.02, -0.34, 1.17), rotation=(0, 0, math.radians(-42)), mat=door_mat, bevel=0.012)
    pe.add_sphere("DoorHandle", radius=0.032, location=(-3.30, -0.62, 1.05), mat=trim_mat)
    # Panel luminoso en pasillo exterior (simula luz del pasillo libre)
    pe.add_box("ExitCorridorLight", size=(0.12, 2.4, 3.0), location=(-4.4, -0.68, 1.50), mat=exit_glow, bevel=0.0)

    # Ventana de observacion en pared trasera
    pe.add_box("ObsWindowFrame", size=(3.8, 0.22, 1.75), location=(0, 2.62, 1.75), mat=metal_mat, bevel=0.02)
    pe.add_box("ObsWindowGlass", size=(3.55, 0.04, 1.50), location=(0, 2.58, 1.75), mat=glass_wall_mat, bevel=0.0)
    pe.add_box("ObsTopStrip", size=(3.55, 0.04, 0.035), location=(0, 2.52, 2.49), mat=cyan_em, bevel=0.0)
    pe.add_box("ObsBotStrip", size=(3.55, 0.04, 0.025), location=(0, 2.52, 1.01), mat=cyan_em, bevel=0.0)

    # Mesa + Silla
    pe.add_box("DeskTop", size=(2.3, 1.08, 0.08), location=(0, 0.55, 0.76), mat=desk_mat, bevel=0.015)
    for lx, ly in ((-1.02, 0.10), (1.02, 0.10), (-1.02, 1.00), (1.02, 1.00)):
        pe.add_cylinder(f"DeskLeg_{lx}_{ly}", radius=0.036, depth=0.74, location=(lx, ly, 0.37), mat=metal_mat)

    pe.add_box("ChairSeat", size=(0.48, 0.46, 0.06), location=(-0.15, -0.34, 0.46), mat=metal_mat, bevel=0.015)
    pe.add_box("ChairBack", size=(0.46, 0.06, 0.52), location=(-0.15, -0.55, 0.74), mat=metal_mat, bevel=0.015)
    pe.add_cylinder("ChairPost", radius=0.04, depth=0.44, location=(-0.15, -0.34, 0.22), mat=trim_mat)

    # Expediente / Carpeta de las 4 Frases sobre el lado izquierdo de la mesa (protagonista en Shot 02!)
    pe.add_box("ProtocolFolder", size=(0.30, 0.40, 0.016), location=(-0.90, 0.48, 0.808), rotation=(0, 0, math.radians(-14)), mat=dossier_mat, bevel=0.004)
    pe.add_box("ProtocolSheet", size=(0.25, 0.34, 0.008), location=(-0.90, 0.48, 0.818), rotation=(0, 0, math.radians(-14)), mat=paper_mat, bevel=0.001)
    # 4 lineas luminosas simbolizando las 4 ordenes en escalera
    for li, lmat in enumerate([cyan_em, cyan_em, amber_em, red_em]):
        pe.add_box(f"ProtocolLine_{li}", size=(0.17, 0.016, 0.006), location=(-0.90 + li * 0.012, 0.56 - li * 0.055, 0.824), rotation=(0, 0, math.radians(-14)), mat=lmat, bevel=0.0)

    # Consola de descargas 15V -> 450V
    pe.add_box("ConsoleBase", size=(1.32, 0.54, 0.26), location=(-0.08, 0.52, 0.93), mat=metal_mat, bevel=0.018)
    pe.add_box("ConsolePanel", size=(1.24, 0.46, 0.04), location=(-0.08, 0.48, 1.07), rotation=(math.radians(-18), 0, 0), mat=trim_mat, bevel=0.008)

    for i in range(12):
        sx = -0.58 + i * 0.086
        col = pe.PALETTE["cyan"] if i < 4 else (pe.PALETTE["amber"] if i < 8 else pe.PALETTE["red_alert"])
        led_mat = pe.make_emissive_material(f"Mat_Led_{i}", col, strength=6.0 if i < 8 else 9.5)
        tilt = math.radians(-28) if i < 8 else math.radians(24)
        pe.add_box(f"Switch_{i}", size=(0.020, 0.020, 0.085), location=(sx, 0.43, 1.11), rotation=(tilt, 0, 0), mat=trim_mat, bevel=0.003)
        pe.add_sphere(f"Led_{i}", radius=0.016, location=(sx, 0.535, 1.138), mat=led_mat, segments=14, rings=10)

    pe.add_cylinder("DialRim", radius=0.098, depth=0.032, location=(0.40, 0.575, 1.135), rotation=(math.radians(72), 0, 0), mat=trim_mat)
    pe.add_cylinder("DialFace", radius=0.080, depth=0.036, location=(0.40, 0.568, 1.135), rotation=(math.radians(72), 0, 0), mat=amber_em)
    needle_piv = bpy.data.objects.new("DialNeedlePivot", None)
    bpy.context.scene.collection.objects.link(needle_piv)
    needle_piv.location = (0.40, 0.548, 1.135)
    needle_piv.rotation_euler = Euler((math.radians(-18), math.radians(40), 0), "XYZ")
    pe.add_box("DialNeedle", size=(0.010, 0.008, 0.072), location=(0, 0, 0.030), mat=metal_mat, bevel=0.001, parent=needle_piv)

    pe.add_cylinder("DangerButtonBase", radius=0.062, depth=0.032, location=(0.40, 0.37, 1.09), rotation=(math.radians(-18), 0, 0), mat=metal_mat)
    pe.add_cylinder("DangerButtonRed", radius=0.044, depth=0.048, location=(0.40, 0.365, 1.108), rotation=(math.radians(-18), 0, 0), mat=red_em)

    # Lampara colgante
    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    # Personajes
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
    pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=280.0, color=(1.0, 0.74, 0.38), spot_deg=64.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=190.0, color=(0.18, 0.72, 1.0), size=1.8)
    rim_auth = pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=165.0, color=(0.45, 0.82, 1.0), size=1.4)
    bounce_red = pe.add_area_light("Bounce_Red_Console", location=(0.38, 0.35, 1.25), target=(-0.10, -0.10, 1.18), energy=38.0, color=(1.0, 0.14, 0.10), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.0, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=40.0, color=(0.35, 0.50, 0.72), size=2.4)
    # Luz calida que entra por la puerta abierta hacia el laboratorio (solo fuerte en Shot 11)
    exit_spot = pe.add_spot_light("Exit_Door_Spill", location=(-3.6, -0.68, 1.85), target=(-0.6, -0.35, 0.30), energy=120.0, color=(1.0, 0.84, 0.55), spot_deg=54.0, blend=0.5)

    return {
        "scene": scene,
        "subj": subj,
        "auth": auth,
        "needle": needle_piv,
        "bounce_red": bounce_red,
        "rim_auth": rim_auth,
        "exit_spot": exit_spot,
    }


def reset_yale_s002(rig):
    for obj in [
        rig["subj"]["head"], rig["subj"]["torso"], rig["subj"]["arm_r"],
        rig["auth"]["head"], rig["auth"]["torso"],
        rig["needle"], rig["bounce_red"].data, rig["rim_auth"].data, rig["exit_spot"].data,
    ]:
        clear_anim(obj)

    rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["torso"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74), 0, math.radians(6)), "XYZ")
    rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
    rig["auth"]["torso"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(35), 0), "XYZ")
    rig["bounce_red"].data.energy = 38.0
    rig["rim_auth"].data.color = (0.45, 0.82, 1.0)
    rig["rim_auth"].data.energy = 165.0
    rig["exit_spot"].data.energy = 90.0


def render_yale_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    reset_yale_s002(rig)
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_loop_open":
        # BUCLE INICIO: Frame 1 == EXACTAMENTE LOOP_CAM_LOC / LOOP_CAM_TGT / LOOP_LENS!
        # Luego retrocede suavemente abriendo el plano sobre la bata blanca y el portapapeles
        cam.data.dof.aperture_fstop = LOOP_DOF
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(-0.56, 0.86, 1.38),
            tgt1=LOOP_CAM_TGT, tgt2=(0.76, 0.06, 1.36),
            lens1=LOOP_LENS, lens2=38.0,
        )
        rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["head"].rotation_euler = Euler((math.radians(2), 0, math.radians(8)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "02_yale_guion_oculto":
        # Barrido cenital-diagonal sobre la carpeta de protocolo de las 4 frases sobre la mesa
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.42, -0.05, 1.62), loc2=(-1.06, 0.24, 1.24),
            tgt1=(-0.88, 0.48, 0.82), tgt2=(-0.88, 0.48, 0.82),
            lens1=40.0, lens2=52.0,
        )

    elif shot_id == "04_frase1_cortesia":
        # Frase 1 ("Por favor, continue"): tono clinico calmo, luz cian suave, leve asentimiento cortes
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.36, 0.66, 1.54), loc2=(-0.18, 0.56, 1.50),
            tgt1=(0.82, 0.05, 1.48), tgt2=(0.82, 0.05, 1.48),
            lens1=42.0, lens2=48.0,
        )
        rig["auth"]["head"].rotation_euler = Euler((math.radians(2), 0, math.radians(-4)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["head"].rotation_euler = Euler((math.radians(14), 0, math.radians(-2)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.5))
        rig["auth"]["head"].rotation_euler = Euler((math.radians(3), 0, math.radians(4)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "05_sujeto_acepta_paso1":
        # Sujeto relajado asintiendo suavemente hacia las palancas bajas cian
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.58, 0.42, 1.36), loc2=(-0.38, 0.48, 1.32),
            tgt1=(-0.15, -0.22, 1.24), tgt2=(-0.15, -0.22, 1.26),
            lens1=54.0, lens2=62.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(-8)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(18), 0, math.radians(2)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
        rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, math.radians(6)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "06_frase2_institucion":
        # Contrapicado OTS detras-izquierda del Sujeto mirando HACIA ARRIBA a la Autoridad + ventana cian
        cam.data.dof.aperture_fstop = 3.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.98, -1.25, 1.16), loc2=(-0.74, -0.96, 1.28),
            tgt1=(0.68, 0.08, 1.42), tgt2=(0.76, 0.06, 1.48),
            lens1=34.0, lens2=40.0,
        )

    elif shot_id == "08_frase3_esencial":
        # Frase 3 ("Es absolutamente esencial"): contrapicado tenso con rim rojo-ambar subiendo a las gafas cian
        cam.data.dof.aperture_fstop = 2.4
        rig["rim_auth"].data.color = (1.0, 0.42, 0.16)
        rig["rim_auth"].data.energy = 240.0
        rig["bounce_red"].data.energy = 75.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.10, 0.74, 1.22), loc2=(0.08, 0.58, 1.44),
            tgt1=(0.82, 0.05, 1.38), tgt2=(0.82, 0.05, 1.52),
            lens1=40.0, lens2=54.0,
        )
        rig["auth"]["torso"].rotation_euler = Euler((0, 0, 0), "XYZ")
        rig["auth"]["torso"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["torso"].rotation_euler = Euler((math.radians(7), 0, 0), "XYZ")
        rig["auth"]["torso"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "09_sujeto_tension_consola":
        # Perfil tenso del Sujeto dudando y sacudiendo la cabeza sobre la consola iluminada en ambar/rojo
        cam.data.dof.aperture_fstop = 2.6
        rig["bounce_red"].data.energy = 70.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.34, -0.10, 1.36), loc2=(-1.04, 0.10, 1.28),
            tgt1=(-0.12, -0.12, 1.22), tgt2=(-0.12, -0.10, 1.22),
            lens1=46.0, lens2=56.0,
        )
        for frac, rz in [(0.0, -8), (0.28, 18), (0.58, -16), (0.85, 12), (1.0, 4)]:
            fr = max(1, min(n_frames, int(frac * (n_frames - 1)) + 1))
            rig["subj"]["head"].rotation_euler = Euler((math.radians(14), 0, math.radians(rz)), "XYZ")
            rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=fr)

    elif shot_id == "10_frase4_sin_eleccion":
        # Macro despejado sobre el boton rojo 450V + aguja al maximo + pulso rojo critico
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.04, 0.04, 1.54), loc2=(0.20, 0.16, 1.38),
            tgt1=(0.38, 0.42, 1.11), tgt2=(0.40, 0.38, 1.11),
            lens1=42.0, lens2=56.0,
        )
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(-20), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["needle"].rotation_euler = Euler((math.radians(-18), math.radians(56), 0), "XYZ")
        rig["needle"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.65))
        for f in range(1, n_frames + 1, 7):
            rig["bounce_red"].data.energy = 110.0 if (f // 7) % 2 == 0 else 32.0
            rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=f)

    elif shot_id == "11_puerta_abierta_ilusion":
        # Paradoja visual: plano abierto mostrando la PUERTA ABIERTA con luz calida de libertad atras del Sujeto!
        cam.data.dof.aperture_fstop = 3.6
        rig["exit_spot"].data.energy = 680.0
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.55, -2.05, 1.58), loc2=(0.95, -1.72, 1.48),
            tgt1=(-1.35, -0.45, 1.15), tgt2=(-1.55, -0.55, 1.15),
            lens1=28.0, lens2=33.0,
        )

    elif shot_id == "14_cierre_loop_close":
        # BUCLE CIERRE: Arranca en plano medio de laboratorio (con CTA abajo) y converge con curva suave
        # EXACTAMENTE a LOOP_CAM_LOC / LOOP_CAM_TGT / LOOP_LENS en exact_end_f (mantenido hasta n_frames)
        # para garantizar costura 100% identica al Frame 1 de 01_hook_loop_open!
        cam.data.dof.aperture_fstop = LOOP_DOF
        end_f = max(3, n_frames - 2)
        mid_f = max(2, int(end_f * 0.48))
        cam.location = Vector((-1.42, -1.62, 1.50))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector((-0.92, -0.22, 1.52))
        cam.keyframe_insert(data_path="location", frame=mid_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.35, 0.14, 1.28))
        tgt.keyframe_insert(data_path="location", frame=1)
        tgt.location = Vector((0.62, 0.08, 1.38))
        tgt.keyframe_insert(data_path="location", frame=mid_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=end_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=n_frames)

        cam.data.lens = 35.0
        cam.data.keyframe_insert(data_path="lens", frame=1)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=end_f)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=n_frames)

        # Cabeza de Autoridad converge exactamente a LOOP_AUTH_HEAD en end_f!
        rig["auth"]["head"].rotation_euler = Euler((math.radians(8), 0, math.radians(-18)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=end_f)
        rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


def render_cover_s002_9x16(rig):
    """Portada HD 1080x1920 (24 samples) centrada en Autoridad + portapapeles + Sujeto."""
    scene = rig["scene"]
    reset_yale_s002(rig)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.eevee.taa_render_samples = 24
    scene.eevee.use_ssr = True
    scene.render.image_settings.file_format = "PNG"

    rig["rim_auth"].data.color = (0.35, 0.80, 1.0)
    rig["rim_auth"].data.energy = 210.0
    rig["bounce_red"].data.energy = 80.0
    rig["auth"]["head"].rotation_euler = Euler((math.radians(2), 0, math.radians(-10)), "XYZ")

    cam, _ = pe.create_camera("Cam_Cover_S002", location=(-0.92, -1.22, 1.32), target=(0.56, 0.08, 1.34), lens=36.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time() - t0:.2f}s")


# ==============================================================================
# ESCENARIO B1: ESCALERA DE 4 ORDENES EN 3D (SHOT 03)
# ==============================================================================
def render_shot_03_escalones(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_StepFloor", (0.016, 0.024, 0.040, 1.0), roughness=0.22, specular=0.75)
    step_mat = pe.make_pbr_material("Mat_StepObsidian", (0.05, 0.065, 0.095, 1.0), roughness=0.28, metallic=0.65)
    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    colors = [
        pe.PALETTE["cyan"],
        (0.25, 0.78, 0.72, 1.0),
        pe.PALETTE["amber"],
        pe.PALETTE["red_alert"],
    ]

    for i in range(4):
        h = 0.55 + i * 0.55
        x = -1.20 + i * 0.80
        em = pe.make_emissive_material(f"Mat_StepEdge_{i}", colors[i], strength=6.0 + i * 1.2)
        piv = bpy.data.objects.new(f"StepPiv_{i}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0.0, 0.0)

        blk = pe.add_box(f"StepBlock_{i}", size=(0.64, 0.78, h), location=(0, 0, h / 2.0), mat=step_mat, bevel=0.02, parent=piv)
        pe.add_box(f"StepStrip_{i}", size=(0.66, 0.04, 0.05), location=(0, -0.39, h - 0.04), mat=em, bevel=0.0, parent=piv)
        pe.add_box(f"StepTopGlow_{i}", size=(0.56, 0.68, 0.02), location=(0, 0, h + 0.01), mat=em, bevel=0.0, parent=piv)

        # Animacion escalonada subiendo 1 -> 2 -> 3 -> 4!
        t0 = max(1, int(i * (n_frames * 0.16)) + 1)
        t1 = min(n_frames, t0 + 14)
        piv.scale = (1.0, 1.0, 0.05)
        piv.keyframe_insert(data_path="scale", frame=1)
        piv.scale = (1.0, 1.0, 0.05)
        piv.keyframe_insert(data_path="scale", frame=t0)
        piv.scale = (1.0, 1.0, 1.0)
        piv.keyframe_insert(data_path="scale", frame=t1)

    # Personaje testigo al pie mirando subir la escalera
    pe.create_minimal_character("StepWitness", role="subject", location=(-1.85, -0.95, 0.0), rotation_z=math.radians(-48), pose="standing", expression="doubt")

    pe.add_spot_light("Steps_Key", location=(-1.5, -3.0, 4.5), target=(0.2, 0, 1.2), energy=360.0, color=(0.95, 0.85, 0.72), spot_deg=60.0)
    pe.add_area_light("Steps_RimRed", location=(2.6, 1.5, 3.0), target=(1.2, 0, 1.8), energy=260.0, color=(1.0, 0.16, 0.16), size=1.8)
    pe.add_area_light("Steps_RimCyan", location=(-2.8, 1.4, 2.2), target=(-1.2, 0, 0.7), energy=200.0, color=(0.14, 0.72, 1.0), size=1.6)

    cam, tgt = pe.create_camera("Cam_03_Steps", location=(-2.0, -4.0, 1.1), target=(-0.2, 0, 0.9), lens=38.0, dof_fstop=3.2)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-2.1, -3.9, 1.05), loc2=(0.95, -4.1, 2.25),
        tgt1=(-0.4, 0.0, 0.85), tgt2=(0.45, 0.0, 1.50),
        lens1=38.0, lens2=36.0,
    )

    out_path = os.path.join(OUT_DIR, "03_cuatro_escalones_3d.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 03_cuatro_escalones_3d.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO B2: TRANSFERENCIA DE RESPONSABILIDAD AL MONOLITO INSTITUCIONAL (SHOT 07)
# ==============================================================================
def render_shot_07_transferencia(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_InstFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.75)
    mono_mat = pe.make_pbr_material("Mat_Monolith", (0.04, 0.055, 0.085, 1.0), roughness=0.22, metallic=0.75)
    amber_em = pe.make_emissive_material("Mat_InstAmber", pe.PALETTE["amber"], strength=6.5)
    cyan_em = pe.make_emissive_material("Mat_InstCyan", pe.PALETTE["cyan"], strength=5.5)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Monolito institucional colosal atras de la Autoridad (simbolo de la Universidad / Institucion)
    pe.add_box("InstMonolith", size=(1.65, 0.55, 4.4), location=(0.0, 2.2, 2.2), mat=mono_mat, bevel=0.03)
    pe.add_box("MonoStripL", size=(0.04, 0.04, 4.2), location=(-0.80, 1.92, 2.15), mat=amber_em, bevel=0.0)
    pe.add_box("MonoStripR", size=(0.04, 0.04, 4.2), location=(0.80, 1.92, 2.15), mat=amber_em, bevel=0.0)
    pe.add_box("MonoCrown", size=(1.65, 0.05, 0.06), location=(0.0, 1.92, 3.65), mat=cyan_em, bevel=0.0)

    # Autoridad delante del monolito + Sujeto en primer plano unidos por haz de delegacion moral
    pe.create_minimal_character("InstAuth", role="authority", location=(0.0, 1.15, 0.0), rotation_z=math.radians(180), pose="clipboard", expression="authoritative")
    subj = pe.create_minimal_character("InstSubj", role="subject", location=(0.0, -1.25, 0.0), rotation_z=0.0, pose="standing", expression="tense")

    # Haz luminoso conectando el monolito -> Autoridad -> cabeza del Sujeto
    pe.add_cylinder("TransferBeam", radius=0.022, depth=2.3, location=(0.0, -0.05, 1.48), rotation=(math.radians(90), 0, 0), mat=amber_em)

    # Leve inclinacion de sumision del Sujeto
    subj["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
    subj["head"].keyframe_insert(data_path="rotation_euler", frame=1)
    subj["head"].rotation_euler = Euler((math.radians(18), 0, 0), "XYZ")
    subj["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    pe.add_spot_light("Inst_Top", location=(0, 1.6, 4.6), target=(0, 0.2, 1.2), energy=520.0, color=(1.0, 0.70, 0.28), spot_deg=55.0)
    pe.add_area_light("Inst_RimCyan", location=(-2.4, 2.4, 2.6), target=(0, 1.2, 1.6), energy=220.0, color=(0.15, 0.72, 1.0), size=2.0)
    pe.add_area_light("Inst_FrontFill", location=(1.8, -2.5, 1.8), target=(0, -1.0, 1.1), energy=110.0, color=(0.45, 0.65, 0.90), size=1.8)

    cam, tgt = pe.create_camera("Cam_07_Inst", location=(-1.65, -2.55, 1.38), target=(0.0, 0.85, 1.55), lens=34.0, dof_fstop=3.0)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-1.75, -2.45, 1.32), loc2=(1.45, -2.15, 1.75),
        tgt1=(0.0, 0.85, 1.55), tgt2=(0.0, 1.35, 1.95),
        lens1=34.0, lens2=32.0,
    )

    out_path = os.path.join(OUT_DIR, "07_transferencia_culpa_3d.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 07_transferencia_culpa_3d.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C1: ANFITEATRO CIRCULAR 65% OBEDIENCIA (SHOT 12)
# ==============================================================================
def render_shot_12_anfiteatro(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_RingFloor", (0.016, 0.024, 0.040, 1.0), roughness=0.22, specular=0.72)
    podium_mat = pe.make_pbr_material("Mat_Podium", (0.06, 0.08, 0.12, 1.0), roughness=0.25, metallic=0.75)
    cyan_em = pe.make_emissive_material("Mat_RingCyan", pe.PALETTE["cyan"], strength=5.0)
    red_em = pe.make_emissive_material("Mat_RingRed", pe.PALETTE["red_alert"], strength=5.5)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    # Podio central con Autoridad
    pe.add_cylinder("CenterPodium", radius=0.68, depth=0.36, location=(0, 0, 0.18), mat=podium_mat)
    pe.add_cylinder("CenterRingGlow", radius=0.72, depth=0.04, location=(0, 0, 0.36), mat=cyan_em)
    pe.create_minimal_character("CenterAuth", role="authority", location=(0, 0, 0.36), rotation_z=math.radians(180), pose="clipboard", expression="authoritative")

    # 20 figuras en circulo (anillo interno 8 + externo 12): 13 en rojo (65%) mirando al centro, 7 oscuras/cian dando la espalda!
    idx = 0
    for radius, count in ((1.75, 8), (2.75, 12)):
        for k in range(count):
            ang = (2.0 * math.pi * k) / count - math.pi / 2.0
            x = radius * math.cos(ang)
            y = radius * math.sin(ang)
            is_obedient = idx < 13
            # Obedientes miran al centro; disidentes (7) se giran hacia afuera
            rot_z = ang + math.pi / 2.0 if is_obedient else ang - math.pi / 2.0
            ch = pe.create_minimal_character(
                name=f"RingChar_{idx:02d}",
                role="highlighted" if is_obedient else "shadow",
                location=(x, y, 0.0),
                rotation_z=rot_z,
                pose="standing",
                expression="tense" if is_obedient else "neutral",
                accent_color=pe.PALETTE["red_alert"] if is_obedient else pe.PALETTE["cyan"],
            )
            pe.add_cylinder(f"RingPad_{idx:02d}", radius=0.30, depth=0.025, location=(x, y, 0.012), mat=red_em if is_obedient else cyan_em)
            if is_obedient:
                ch["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
                ch["head"].keyframe_insert(data_path="rotation_euler", frame=1)
                ch["head"].rotation_euler = Euler((math.radians(14), 0, 0), "XYZ")
                ch["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.6))
            idx += 1

    pe.add_spot_light("Amph_Top", location=(0, -0.8, 6.2), target=(0, 0, 0.8), energy=800.0, color=(1.0, 0.36, 0.24), spot_deg=68.0)
    pe.add_area_light("Amph_CenterCyan", location=(0, 0, 3.8), target=(0, 0, 1.2), energy=220.0, color=(0.20, 0.78, 1.0), size=1.4)

    cam, tgt = pe.create_camera("Cam_12_Amph", location=(-3.6, -4.6, 3.8), target=(0, 0, 0.9), lens=36.0, dof_fstop=3.8)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-3.6, -4.5, 3.9), loc2=(2.8, -4.3, 3.1),
        tgt1=(0, 0, 0.95), tgt2=(0, 0.1, 1.05),
        lens1=36.0, lens2=40.0,
    )

    out_path = os.path.join(OUT_DIR, "12_multitud_palabras_3d.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 12_multitud_palabras_3d.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C2: SALA DE JUNTAS MODERNA ("SON POLITICAS DE LA EMPRESA") (SHOT 13)
# ==============================================================================
def render_shot_13_oficina(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_OffFloor", (0.020, 0.028, 0.044, 1.0), roughness=0.22, specular=0.75)
    wall_mat = pe.make_pbr_material("Mat_OffWall", (0.025, 0.036, 0.056, 1.0), roughness=0.55)
    table_mat = pe.make_pbr_material("Mat_GlassTable", (0.04, 0.06, 0.09, 1.0), roughness=0.14, metallic=0.35, coat=0.8)
    metal_mat = pe.make_pbr_material("Mat_OffMetal", (0.08, 0.10, 0.14, 1.0), roughness=0.24, metallic=0.85)
    amber_blind = pe.make_emissive_material("Mat_OfficeBlind", pe.PALETTE["amber"], strength=5.0)
    cyan_screen = pe.make_emissive_material("Mat_LaptopScreen", pe.PALETTE["cyan"], strength=5.5)

    pe.add_box("Floor", size=(12, 14, 0.1), location=(0, 1.0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(10, 0.2, 4.5), location=(0, 3.8, 2.25), mat=wall_mat, bevel=0.0)

    # Persianas luminosas verticales noir de oficina nocturna al fondo
    for bx in (-1.6, -1.1, -0.6, -0.1, 0.4, 0.9, 1.4):
        pe.add_box(f"BlindGlow_{bx}", size=(0.14, 0.04, 2.6), location=(bx, 3.66, 1.85), mat=amber_blind, bevel=0.0)

    # Mesa de juntas moderna + Laptop luminosa
    pe.add_box("BoardTable", size=(1.5, 2.8, 0.07), location=(0, 0.9, 0.76), mat=table_mat, bevel=0.015)
    pe.add_box("TablePedestal1", size=(0.35, 0.35, 0.74), location=(0, 0.1, 0.37), mat=metal_mat, bevel=0.01)
    pe.add_box("TablePedestal2", size=(0.35, 0.35, 0.74), location=(0, 1.7, 0.37), mat=metal_mat, bevel=0.01)

    # Laptop frente al empleado
    pe.add_box("LaptopBase", size=(0.38, 0.26, 0.018), location=(0.0, -0.02, 0.805), mat=metal_mat, bevel=0.003)
    pe.add_box("LaptopLid", size=(0.38, 0.014, 0.25), location=(0.0, 0.11, 0.92), rotation=(math.radians(-16), 0, 0), mat=metal_mat, bevel=0.003)
    pe.add_box("LaptopScreen", size=(0.34, 0.008, 0.21), location=(0.0, 0.102, 0.92), rotation=(math.radians(-16), 0, 0), mat=cyan_screen, bevel=0.0)

    # Empleado sentado + Jefe corporativo de pie al fondo (silueta de autoridad moderna)
    pe.add_box("EmpChair", size=(0.48, 0.46, 0.06), location=(0.0, -0.78, 0.46), mat=metal_mat, bevel=0.012)
    pe.add_box("EmpChairBack", size=(0.46, 0.06, 0.56), location=(0.0, -0.99, 0.76), mat=metal_mat, bevel=0.012)
    pe.create_minimal_character("EmpSubj", role="subject", location=(0.0, -0.72, 0.0), rotation_z=0.0, pose="seated_console", expression="doubt")
    boss = pe.create_minimal_character("BossAuth", role="authority", location=(0.0, 2.55, 0.0), rotation_z=math.radians(180), pose="clipboard", expression="authoritative")
    boss["torso"].rotation_euler = Euler((math.radians(6), 0, 0), "XYZ")

    pe.add_spot_light("Off_BackAmber", location=(0, 3.2, 2.8), target=(0, 0.4, 0.8), energy=520.0, color=(1.0, 0.72, 0.34), spot_deg=56.0)
    pe.add_area_light("Off_LaptopCyan", location=(0, 0.05, 1.05), target=(0, -0.72, 1.25), energy=55.0, color=(0.18, 0.74, 1.0), size=0.5)
    pe.add_area_light("Off_SideFill", location=(-2.4, -0.6, 1.9), target=(0, 0.9, 1.1), energy=85.0, color=(0.32, 0.55, 0.82), size=2.0)

    cam, tgt = pe.create_camera("Cam_13_Office", location=(-1.45, -1.65, 1.48), target=(0.0, 1.45, 1.25), lens=36.0, dof_fstop=2.8)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-1.50, -1.55, 1.45), loc2=(-0.78, -0.85, 1.36),
        tgt1=(0.0, 1.55, 1.26), tgt2=(0.0, 2.35, 1.40),
        lens1=36.0, lens2=44.0,
    )

    out_path = os.path.join(OUT_DIR, "13_oficina_hoy_frases.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 13_oficina_hoy_frases.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ORQUESTADOR PRINCIPAL
# ==============================================================================
def main():
    only_shots, force, skip_cover = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shots_by_id = {s["id"]: s for s in manifest["shots"]}
    yale_ids = [
        "01_hook_loop_open",
        "02_yale_guion_oculto",
        "04_frase1_cortesia",
        "05_sujeto_acepta_paso1",
        "06_frase2_institucion",
        "08_frase3_esencial",
        "09_sujeto_tension_consola",
        "10_frase4_sin_eleccion",
        "11_puerta_abierta_ilusion",
        "14_cierre_loop_close",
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

    # 1) Escenario Yale S-002 (10 planos incl. BUCLE 01 & 14 + portada HD)
    yale_needed = [sid for sid in yale_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if yale_needed or need_cover:
        rig = build_stage_yale_s002()
        for sid in yale_needed:
            render_yale_shot(rig, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s002_9x16(rig)

    # 2) Escenario Escalera 4 Niveles 3D
    if need_shot("03_cuatro_escalones_3d"):
        render_shot_03_escalones(shots_by_id["03_cuatro_escalones_3d"]["blenderFrames24"])

    # 3) Escenario Monolito Institucional 3D
    if need_shot("07_transferencia_culpa_3d"):
        render_shot_07_transferencia(shots_by_id["07_transferencia_culpa_3d"]["blenderFrames24"])

    # 4) Escenario Anfiteatro Circular 65%
    if need_shot("12_multitud_palabras_3d"):
        render_shot_12_anfiteatro(shots_by_id["12_multitud_palabras_3d"]["blenderFrames24"])

    # 5) Escenario Sala de Juntas Moderna
    if need_shot("13_oficina_hoy_frases"):
        render_shot_13_oficina(shots_by_id["13_oficina_hoy_frases"]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-002 COMPLETADO en {(time.time() - t_global)/60.0:.2f} min ===")


if __name__ == "__main__":
    main()
