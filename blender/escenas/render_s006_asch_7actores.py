# -*- coding: utf-8 -*-
"""
render_s006_asch_7actores.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE 9:16)
para el Short S-006 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"Como 7 actores hicieron que gente inteligente negara la longitud obvia de una linea"

Caracteristicas:
- Lee src/shorts/s006/s006_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_7actores_open
  en la Galeria Monumental de las Lineas de Asch (X vs A, B, C con laser ambar).
- 4 sets Noir 9:16 distintos (14 planos): Galeria de Lineas (01, 03, 14 + Cover HD),
  Sala Swarthmore 1951 (02, 04, 05, 06, 07), Grafica 3D 75% + Escaner Cerebral fMRI (08, 09, 10, 11),
  y Circulo de Unanimidad Moderno (12, 13).
- Preset Fast EEVEE verificado: 720x1280 @ 24fps, 6 samples, use_soft_shadows=False, SSR=False, sombras 512.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s006", "s006_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s006")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# En 9:16 (sensor horizontal = 20.25mm), Y=-5.45 y lens=28mm da ancho visible ~3.94m!
# ==============================================================================
LOOP_CAM_LOC = (-0.55, -5.55, 1.58)
LOOP_CAM_TGT = (0.05, 0.0, 1.38)
LOOP_LENS = 28.0
LOOP_DOF = 3.0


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


def configure_fast_eevee_9x16(scene, samples=6, width=720, height=1280):
    pe.configure_eevee_noir(scene, width=width, height=height, fps=24, samples=samples)
    scene.eevee.use_ssr = False
    scene.eevee.use_soft_shadows = False
    scene.eevee.shadow_cube_size = "512"
    scene.eevee.shadow_cascade_size = "512"
    scene.eevee.use_gtao = True
    scene.eevee.gtao_distance = 0.55
    scene.eevee.bloom_intensity = 0.14
    scene.view_settings.exposure = 0.16

    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"
    scene.render.ffmpeg.audio_codec = "NONE"


def clear_anim(obj):
    if obj and obj.animation_data:
        obj.animation_data_clear()


def set_cam_move(cam, tgt, f1, f2, loc1, loc2, tgt1, tgt2, lens1=32.0, lens2=32.0):
    clear_anim(cam)
    clear_anim(tgt)
    clear_anim(cam.data)
    cam.location = Vector(loc1)
    cam.keyframe_insert(data_path="location", frame=f1)
    cam.location = Vector(loc2)
    cam.keyframe_insert(data_path="location", frame=f2)

    tgt.location = Vector(tgt1)
    tgt.keyframe_insert(data_path="location", frame=f1)
    tgt.location = Vector(tgt2)
    tgt.keyframe_insert(data_path="location", frame=f2)

    cam.data.lens = lens1
    cam.data.keyframe_insert(data_path="lens", frame=f1)
    cam.data.lens = lens2
    cam.data.keyframe_insert(data_path="lens", frame=f2)

    for obj in (cam, tgt):
        if obj.animation_data and obj.animation_data.action:
            for fc in obj.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "BEZIER"


def render_clip(scene, shot_id, n_frames):
    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.frame_start = 1
    scene.frame_end = n_frames
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER S-006] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# SET A: GALERIA DE LINEAS DE ASCH 9:16 + BUCLE EXACTO (SHOTS 01, 03, 14 + COVER)
# ==============================================================================
def build_stage_lines_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S6LnFloor", (0.014, 0.020, 0.036, 1.0), roughness=0.18, specular=0.78)
    plinth_mat = pe.make_pbr_material("Mat_S6LnPlinth", (0.045, 0.060, 0.092, 1.0), roughness=0.25, metallic=0.80)
    grid_em = pe.make_emissive_material("Mat_S6LnGrid", pe.PALETTE["cyan"], strength=2.2)
    white_bar = pe.make_pbr_material("Mat_S6LnX", (0.96, 0.98, 1.0, 1.0), roughness=0.18, emission_color=(0.95, 0.97, 1.0, 1.0), emission_strength=3.0)
    dim_bar = pe.make_pbr_material("Mat_S6LnA", (0.35, 0.44, 0.56, 1.0), roughness=0.24, emission_color=(0.30, 0.45, 0.65, 1.0), emission_strength=1.4)
    cyan_bar = pe.make_pbr_material("Mat_S6LnB", pe.PALETTE["cyan"], roughness=0.18, emission_color=pe.PALETTE["cyan"], emission_strength=4.2)
    red_bar = pe.make_pbr_material("Mat_S6LnC", pe.PALETTE["red_alert"], roughness=0.18, emission_color=pe.PALETTE["red_alert"], emission_strength=4.6)
    laser_mat = pe.make_emissive_material("Mat_S6LnLaser", pe.PALETTE["amber"], strength=8.0)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-4, 5):
        pe.add_box(f"GX_{g}", size=(9.0, 0.012, 0.005), location=(0, g * 0.85, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 9.0, 0.005), location=(g * 0.85, 0, 0.004), mat=grid_em, bevel=0.0)

    # Compacto para encuadre vertical 9:16: X=-1.15 | A=-0.10 | B=+0.55 | C=+1.20
    pe.add_box("PlinthL", size=(0.75, 0.85, 0.16), location=(-1.15, 0, 0.08), mat=plinth_mat, bevel=0.02)
    pe.add_box("PlinthR", size=(1.95, 0.85, 0.16), location=(0.55, 0, 0.08), mat=plinth_mat, bevel=0.02)

    def make_bar(name, x, h, mat):
        piv = bpy.data.objects.new(f"Piv_{name}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.16)
        pe.add_box(name, size=(0.20, 0.20, 1.0), location=(0, 0, 0.5), mat=mat, bevel=0.015, parent=piv)
        piv.scale = (1.0, 1.0, h)
        return piv

    bar_x = make_bar("Monolith_X", -1.15, 1.85, white_bar)
    bar_a = make_bar("Monolith_A", -0.10, 1.05, dim_bar)
    bar_b = make_bar("Monolith_B", 0.55, 1.85, cyan_bar)
    bar_c = make_bar("Monolith_C", 1.20, 2.75, red_bar)

    # Haz laser montado en pivote para mantener grosor fino
    laser_piv = bpy.data.objects.new("Piv_Laser", None)
    bpy.context.scene.collection.objects.link(laser_piv)
    laser_piv.location = (0.02, -0.22, 2.01)
    pe.add_box("LaserMesh", size=(3.2, 0.024, 0.024), location=(0, 0, 0), mat=laser_mat, bevel=0.0, parent=laser_piv)

    # Observador en primer plano mirando las 4 barras gigantes
    obs = pe.create_minimal_character("ObsHero", role="subject", location=(-0.30, -2.05, 0.0), rotation_z=0.0, pose="standing", expression="neutral", accent_color=pe.PALETTE["amber"])

    pe.add_spot_light("Ln_Key", location=(-1.0, -4.0, 5.0), target=(0.0, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=60.0)
    pe.add_area_light("Ln_RimCyan", location=(0.6, 2.0, 2.8), target=(0.55, 0, 1.5), energy=260.0, color=(0.14, 0.72, 1.0), size=2.0)
    pe.add_area_light("Ln_RimRed", location=(2.6, 1.8, 2.8), target=(1.20, 0, 1.9), energy=280.0, color=(1.0, 0.16, 0.16), size=2.0)

    return {"scene": scene, "x": bar_x, "a": bar_a, "b": bar_b, "c": bar_c, "laser": laser_piv, "obs": obs}


def render_lines_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["laser"])
    rig["laser"].scale = (1.0, 1.0, 1.0)
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_7actores_open":
        # Arranca EXACTO en el ancla de bucle LOOP_* y hace push-in dramatico!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.45, -4.65, 1.82),
            tgt1=LOOP_CAM_TGT, tgt2=(0.25, 0.0, 1.58),
            lens1=LOOP_LENS, lens2=31.0,
        )
    elif shot_id == "03_lineas_obvias":
        # Laser dorado se despliega demostrando que X == B!
        rig["laser"].scale = (0.01, 1.0, 1.0)
        rig["laser"].keyframe_insert(data_path="scale", frame=1)
        rig["laser"].scale = (1.0, 1.0, 1.0)
        rig["laser"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.75, -5.35, 1.95), loc2=(-0.65, -4.95, 1.65),
            tgt1=(0.05, 0.0, 1.55), tgt2=(0.05, 0.0, 1.70),
            lens1=28.0, lens2=30.0,
        )
    elif shot_id == "14_cierre_loop_close":
        # Converge EXACTO al ancla LOOP_* en end_f = n_frames - 2 y mantiene firme hasta n_frames!
        end_f = max(3, n_frames - 2)
        clear_anim(cam)
        clear_anim(tgt)
        clear_anim(cam.data)
        cam.location = Vector((0.85, -4.65, 2.05))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.25, 0.0, 1.55))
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

    render_clip(scene, shot_id, n_frames)


def render_cover_s006(rig):
    scene = rig["scene"]
    configure_fast_eevee_9x16(scene, samples=24, width=1080, height=1920)
    scene.render.image_settings.file_format = "PNG"
    clear_anim(rig["laser"])
    rig["laser"].scale = (1.0, 1.0, 1.0)
    cam, tgt = pe.create_camera("Cam_Cover_S006", location=(-0.35, -5.45, 1.58), target=(0.05, 0.0, 1.48), lens=28.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_9x16(scene)


# ==============================================================================
# SET B: SALA SWARTHMORE 1951 (SHOTS 02, 04, 05, 06, 07)
# ==============================================================================
def build_stage_swarthmore_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_SwFloor", (0.022, 0.030, 0.048, 1.0), roughness=0.34, specular=0.55)
    wall_mat = pe.make_pbr_material("Mat_SwWall", (0.018, 0.026, 0.044, 1.0), roughness=0.65)
    wood_mat = pe.make_pbr_material("Mat_SwWood", (0.075, 0.042, 0.022, 1.0), roughness=0.36, specular=0.45)
    chair_mat = pe.make_pbr_material("Mat_SwChair", (0.035, 0.045, 0.065, 1.0), roughness=0.45, metallic=0.35)
    card_mat = pe.make_pbr_material("Mat_SwCard", (0.86, 0.88, 0.92, 1.0), roughness=0.55)
    line_dark = pe.make_pbr_material("Mat_SwLineBlack", (0.02, 0.025, 0.04, 1.0), roughness=0.25)
    line_glow_amber = pe.make_emissive_material("Mat_SwLineAmber", pe.PALETTE["amber"], strength=5.0)
    line_glow_cyan = pe.make_emissive_material("Mat_SwLineCyan", pe.PALETTE["cyan"], strength=5.5)
    line_glow_red = pe.make_emissive_material("Mat_SwLineRed", pe.PALETTE["red_alert"], strength=6.0)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(14, 0.2, 5.5), location=(0, 3.8, 2.75), mat=wall_mat, bevel=0.0)

    # Caballete frontal en Y = 2.35
    easel_root = bpy.data.objects.new("AschEasel", None)
    bpy.context.scene.collection.objects.link(easel_root)
    easel_root.location = (0.0, 2.35, 0.0)
    pe.add_box("EaselShelf", size=(2.35, 0.14, 0.06), location=(0.0, -0.06, 0.92), mat=wood_mat, parent=easel_root)
    pe.add_box("CardLeft", size=(0.74, 0.03, 1.05), location=(-0.60, -0.04, 1.48), mat=card_mat, parent=easel_root)
    pe.add_box("Line_X", size=(0.045, 0.02, 0.56), location=(-0.60, -0.065, 1.28), mat=line_dark, parent=easel_root)
    pe.add_box("CardRight", size=(1.10, 0.03, 1.05), location=(0.48, -0.04, 1.48), mat=card_mat, parent=easel_root)
    pe.add_box("Line_A", size=(0.045, 0.02, 0.34), location=(0.14, -0.065, 1.17), mat=line_dark, parent=easel_root)
    pe.add_box("Line_B", size=(0.045, 0.02, 0.56), location=(0.48, -0.065, 1.28), mat=line_glow_cyan, parent=easel_root)
    pe.add_box("Line_C", size=(0.045, 0.02, 0.84), location=(0.82, -0.065, 1.42), mat=line_glow_red, parent=easel_root)

    arc_cx, arc_cy, arc_r_table, arc_r_seat = 0.0, 2.15, 2.35, 2.95
    seats = []
    for idx, deg in enumerate([-63, -45, -27, -9, 9, 27, 45, 63]):
        rad = math.radians(deg)
        tx = arc_cx + arc_r_table * math.sin(rad)
        ty = arc_cy - arc_r_table * math.cos(rad)
        pe.add_box(f"DeskSeg_{idx+1}", size=(0.82, 0.54, 0.06), location=(tx, ty, 0.74), rotation=(0, 0, rad), mat=wood_mat)

        sx = arc_cx + arc_r_seat * math.sin(rad)
        sy = arc_cy - arc_r_seat * math.cos(rad)
        face_rot = -rad
        is_hero = (idx == 6)
        ch = pe.create_minimal_character(
            f"Seat_{idx+1}",
            role="subject" if is_hero else "shadow",
            location=(sx, sy, 0.0),
            rotation_z=face_rot,
            pose="seated",
            expression="tense" if is_hero else "neutral",
            accent_color=pe.PALETTE["amber"] if is_hero else pe.PALETTE["red_alert"],
        )
        seats.append({"pos": Vector((sx, sy, 0.0)), "char": ch})

    hp = seats[6]["pos"]
    pe.add_cylinder("Seat7Marker", radius=0.46, depth=0.015, location=(hp.x, hp.y, 0.008), mat=line_glow_amber)
    pe.create_minimal_character("SolomonAsch", role="authority", location=(-1.55, 2.05, 0.0), rotation_z=math.radians(158), pose="clipboard", expression="authoritative", accent_color=pe.PALETTE["cyan"])

    pe.add_spot_light("Sw_HeroAmber", location=(hp.x - 0.15, hp.y - 0.15, 3.2), target=(hp.x, hp.y, 1.35), energy=380.0, color=(1.0, 0.74, 0.36), spot_deg=40.0)
    pe.add_spot_light("Sw_EaselSpot", location=(0.0, 0.55, 3.4), target=(0.0, 2.35, 1.45), energy=360.0, color=(0.94, 0.96, 1.0), spot_deg=66.0)
    pe.add_area_light("Sw_ConfedRedRim", location=(-3.2, -1.8, 2.4), target=(-0.6, 0.0, 1.2), energy=260.0, color=(0.95, 0.22, 0.24), size=2.4)
    pe.add_area_light("Sw_CoolFill", location=(3.4, 2.2, 2.8), target=(0.2, 0.3, 1.2), energy=190.0, color=(0.24, 0.68, 1.0), size=2.4)

    return {"scene": scene, "seats": seats, "hero": seats[6]}


def render_swarthmore_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    hp = rig["hero"]["pos"]
    for s in rig["seats"]:
        clear_anim(s["char"]["head"])
        s["char"]["head"].rotation_euler = Euler((0, 0, 0), "XYZ")

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -4.5, 2.2), target=(0, 0.8, 1.3), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_swarthmore_1951":
        # Plano abierto hacia Solomon Asch y el caballete de lineas
        set_cam_move(cam, tgt, 1, n_frames, (-0.35, -1.55, 1.65), (0.35, -0.85, 1.55), (-0.55, 2.20, 1.42), (-0.25, 2.30, 1.44), 28.0, 32.0)
    elif shot_id == "04_la_trampa_silla7":
        # Cenital/alto mostrando la mesa semicircular y la Silla #7 iluminada en ambar!
        set_cam_move(cam, tgt, 1, n_frames, (-0.4, -2.8, 5.2), (1.1, -1.4, 3.8), (0.5, 0.3, 1.0), (hp.x - 0.3, hp.y + 0.1, 1.2), 26.0, 30.0)
    elif shot_id == "05_seis_mienten_c":
        # Asentimiento en cascada 1..6 con camara barriendo los rostros de corbata roja!
        for i in range(6):
            hd = rig["seats"][i]["char"]["head"]
            f0 = max(1, int(n_frames * (i * 0.12)))
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=f0)
            hd.rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=min(n_frames - 2, f0 + 10))
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=min(n_frames, f0 + 20))
        set_cam_move(cam, tgt, 1, n_frames, (-1.85, 1.55, 1.52), (0.65, 1.55, 1.48), (-1.45, -0.25, 1.42), (0.75, -0.55, 1.42), 34.0, 36.0)
    elif shot_id == "06_silencio_miradas":
        # Todos giran la cabeza hacia la Silla #7 (altura cabeza Z=1.46!)
        for i in range(6):
            hd = rig["seats"][i]["char"]["head"]
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=1)
            hd.rotation_euler = Euler((0, 0, math.radians(-34)), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
        hd8 = rig["seats"][7]["char"]["head"]
        hd8.rotation_euler = Euler((0, 0, 0), "XYZ")
        hd8.keyframe_insert(data_path="rotation_euler", frame=1)
        hd8.rotation_euler = Euler((0, 0, math.radians(36)), "XYZ")
        hd8.keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
        set_cam_move(cam, tgt, 1, n_frames, (0.35, 2.05, 1.56), (1.05, 1.65, 1.50), (hp.x - 0.10, hp.y, 1.44), (hp.x, hp.y, 1.46), 30.0, 35.0)
    elif shot_id == "07_sin_castigo_ni_premio":
        # Contraplano frontal-derecho tipo miniatura mostrando al Heroe rodeado por complices rojos!
        rig["hero"]["char"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(-20)), "XYZ")
        set_cam_move(cam, tgt, 1, n_frames, (2.95, 2.05, 1.50), (2.55, 1.65, 1.46), (2.05, -0.05, 1.42), (1.95, -0.10, 1.44), 30.0, 34.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET C: GRAFICA 3D 75% Y ESCANER CEREBRAL fMRI (SHOTS 08, 09, 10, 11)
# ==============================================================================
def build_stage_data_and_brain_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S6DtFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    plinth_mat = pe.make_pbr_material("Mat_S6DtPlinth", (0.05, 0.07, 0.10, 1.0), roughness=0.25, metallic=0.80)
    grid_em = pe.make_emissive_material("Mat_S6DtGrid", pe.PALETTE["cyan"], strength=2.0)
    amber_line = pe.make_emissive_material("Mat_S6DtRef", pe.PALETTE["amber"], strength=4.2)
    red_bar = pe.make_pbr_material("Mat_S6DtRed", pe.PALETTE["red_alert"], roughness=0.20, emission_color=pe.PALETTE["red_alert"], emission_strength=4.2)
    cyan_bar = pe.make_pbr_material("Mat_S6DtCyan", pe.PALETTE["cyan"], roughness=0.20, emission_color=pe.PALETTE["cyan"], emission_strength=4.0)
    amber_bar = pe.make_pbr_material("Mat_S6DtAmber", pe.PALETTE["amber"], roughness=0.20, emission_color=pe.PALETTE["amber"], emission_strength=4.0)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-4, 5):
        pe.add_box(f"GX_{g}", size=(9.0, 0.012, 0.005), location=(0, g * 0.85, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 9.0, 0.005), location=(g * 0.85, 0, 0.004), mat=grid_em, bevel=0.0)

    # Zona 1 (X=0): Grafica 3D (<1% vs 36.8% vs 75%) espaciada limpia para 9:16
    pe.add_box("Plinth", size=(3.0, 1.2, 0.14), location=(0, 0, 0.07), mat=plinth_mat, bevel=0.02)
    for lv in (0.7, 1.4, 2.1, 2.8):
        pe.add_box(f"Ref_{lv}", size=(2.8, 0.015, 0.015), location=(0, 0.55, 0.14 + lv), mat=amber_line, bevel=0.0)

    def make_b(name, x, mat):
        piv = bpy.data.objects.new(f"Piv_{name}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.14)
        pe.add_box(name, size=(0.54, 0.54, 1.0), location=(0, 0, 0.5), mat=mat, bevel=0.02, parent=piv)
        return piv

    b_ctrl = make_b("Bar_Ctrl", -0.82, cyan_bar)
    b_37 = make_b("Bar_37", 0.0, amber_bar)
    b_75 = make_b("Bar_75", 0.82, red_bar)

    # Zona 2 (X=+10.0): Escaner Cerebral Holografico fMRI (aislado en X=10 para compartir escena sin reconstruir!)
    bx = 10.0
    cortex_mat = pe.make_pbr_material("Mat_S6Cortex", (0.14, 0.22, 0.36, 1.0), roughness=0.28, metallic=0.15, coat=0.4)
    vis_mat = pe.make_pbr_material("Mat_S6Vis", pe.PALETTE["cyan"], roughness=0.18, emission_color=pe.PALETTE["cyan"], emission_strength=4.2)
    amyg_mat = pe.make_pbr_material("Mat_S6Amyg", pe.PALETTE["red_alert"], roughness=0.18, emission_color=pe.PALETTE["red_alert"], emission_strength=5.8)

    brain_root = bpy.data.objects.new("BrainRoot", None)
    bpy.context.scene.collection.objects.link(brain_root)
    brain_root.location = (bx, 0, 1.55)
    for side in (-1, 1):
        lobe = pe.add_sphere(f"BrMain_{side}", radius=0.48, location=(side * 0.26, 0.05, 0.06), mat=cortex_mat, parent=brain_root)
        lobe.scale = (0.82, 1.32, 0.94)
        vis = pe.add_sphere(f"BrVis_{side}", radius=0.33, location=(side * 0.22, 0.48, -0.02), mat=vis_mat, parent=brain_root)
        vis.scale = (0.85, 0.96, 0.90)
        pe.add_sphere(f"BrAmyg_{side}", radius=0.17, location=(side * 0.17, -0.06, -0.32), mat=amyg_mat, parent=brain_root)
    pe.add_cylinder("BrStem", radius=0.13, depth=0.48, location=(0, 0.10, -0.54), rotation=(math.radians(-14), 0, 0), mat=cortex_mat, parent=brain_root)

    rings = []
    for idx, (r, mat, rot) in enumerate([
        (1.08, grid_em, (math.radians(78), math.radians(15), 0)),
        (1.26, amber_line, (math.radians(-62), math.radians(-22), math.radians(30))),
    ]):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.018, major_segments=52, minor_segments=10, location=(bx, 0, 1.55), rotation=rot)
        rg = bpy.context.active_object
        rg.name = f"BrRing_{idx}"
        bpy.ops.object.shade_smooth()
        rg.data.materials.append(mat)
        rings.append(rg)

    pe.add_spot_light("Dt_Key", location=(-1.2, -4.0, 5.0), target=(0, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=60.0)
    pe.add_spot_light("Br_Key", location=(bx, -3.2, 4.5), target=(bx, 0, 1.55), energy=360.0, color=(0.80, 0.92, 1.0), spot_deg=56.0)
    pe.add_area_light("Br_RedRim", location=(bx - 2.4, -1.8, 1.2), target=(bx, 0, 1.3), energy=260.0, color=(1.0, 0.16, 0.16), size=1.8)

    return {"scene": scene, "b_ctrl": b_ctrl, "b_37": b_37, "b_75": b_75, "brain": brain_root, "rings": rings, "bx": bx}


def render_data_brain_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for k in ("b_ctrl", "b_37", "b_75", "brain"):
        clear_anim(rig[k])
    for r in rig["rings"]:
        clear_anim(r)
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.2, 1.8), target=(0, 0, 1.4), lens=30.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "08_el_dato_75pct":
        rig["b_ctrl"].scale = (1, 1, 0.10)
        rig["b_37"].scale = (1, 1, 0.001)
        rig["b_75"].scale = (1, 1, 0.10)
        rig["b_75"].keyframe_insert(data_path="scale", frame=1)
        rig["b_75"].scale = (1, 1, 2.85)
        rig["b_75"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
        set_cam_move(cam, tgt, 1, n_frames, (-0.75, -5.45, 1.45), (0.85, -5.10, 2.15), (0.0, 0, 1.35), (0.10, 0, 1.65), 30.0, 32.0)
    elif shot_id == "09_uno_de_cada_tres":
        rig["b_ctrl"].scale = (1, 1, 0.10)
        rig["b_75"].scale = (1, 1, 2.85)
        rig["b_37"].scale = (1, 1, 0.10)
        rig["b_37"].keyframe_insert(data_path="scale", frame=1)
        rig["b_37"].scale = (1, 1, 1.55)
        rig["b_37"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
        set_cam_move(cam, tgt, 1, n_frames, (0.95, -5.55, 1.85), (-0.85, -5.25, 1.35), (0.0, 0, 1.45), (0.0, 0, 1.25), 30.0, 32.0)
    elif shot_id in ("10_giro_fmri_2005", "11_amigdala_miedo"):
        bx = rig["bx"]
        rig["brain"].rotation_euler = Euler((0, 0, math.radians(-18)), "XYZ")
        rig["brain"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["brain"].rotation_euler = Euler((0, 0, math.radians(24)), "XYZ")
        rig["brain"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        for idx, r in enumerate(rig["rings"]):
            b_rot = r.rotation_euler.copy()
            r.keyframe_insert(data_path="rotation_euler", frame=1)
            r.rotation_euler = Euler((b_rot.x + math.radians(30), b_rot.y - math.radians(20), b_rot.z + math.radians(45)), "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=n_frames)
        if shot_id == "10_giro_fmri_2005":
            set_cam_move(cam, tgt, 1, n_frames, (bx + 2.8, 2.6, 1.85), (bx + 2.0, 3.2, 1.55), (bx, 0.15, 1.55), (bx, 0.25, 1.55), 30.0, 34.0)
        else:
            set_cam_move(cam, tgt, 1, n_frames, (bx - 1.8, -4.4, 1.25), (bx + 1.6, -4.0, 1.45), (bx, -0.05, 1.38), (bx, -0.05, 1.38), 32.0, 36.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET D: CIRCULO DE UNANIMIDAD MODERNO (SHOTS 12, 13)
# ==============================================================================
def build_stage_circle_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S6CrFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.75)
    ring_red = pe.make_emissive_material("Mat_S6CrRed", pe.PALETTE["red_alert"], strength=6.5)
    ring_em = pe.make_emissive_material("Mat_S6CrEm", pe.PALETTE["emerald"], strength=7.0)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.95, minor_radius=0.035, major_segments=56, minor_segments=12, location=(0, 0, 0.04))
    ring = bpy.context.active_object
    ring.name = "RingCrowd"
    bpy.ops.object.shade_smooth()
    ring.data.materials.append(ring_red)

    hero = pe.create_minimal_character("CircleHero", role="subject", location=(0, 0, 0), rotation_z=math.radians(180), pose="standing", expression="tense", accent_color=pe.PALETTE["amber"])
    for i in range(7):
        ang = math.radians(i * (360.0 / 7.0) - 90.0)
        x = 1.95 * math.cos(ang)
        y = 1.95 * math.sin(ang)
        pe.create_minimal_character(f"Crowd_{i}", role="shadow", location=(x, y, 0), rotation_z=math.atan2(-x, y), pose="standing", expression="authoritative", accent_color=pe.PALETTE["red_alert"])

    pe.add_spot_light("Cr_Center", location=(0, -0.5, 4.4), target=(0, 0, 1.2), energy=420.0, color=(1.0, 0.80, 0.45), spot_deg=38.0)
    pe.add_area_light("Cr_RedRim", location=(-3.2, -2.0, 2.6), target=(0, 0, 1.2), energy=260.0, color=(1.0, 0.18, 0.18), size=2.4)
    pe.add_area_light("Cr_CyanRim", location=(3.2, 2.0, 2.6), target=(0, 0, 1.2), energy=240.0, color=(0.14, 0.82, 0.72), size=2.4)

    return {"scene": scene, "ring": ring, "ring_red": ring_red, "ring_em": ring_em, "hero": hero}


def render_circle_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.8, 3.0), target=(0, 0, 1.1), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    rig["ring"].data.materials.clear()
    if shot_id == "12_hoy_redes_reuniones":
        rig["ring"].data.materials.append(rig["ring_red"])
        set_cam_move(cam, tgt, 1, n_frames, (-2.2, -5.4, 3.6), (1.8, -5.0, 2.2), (0, 0, 1.05), (0, 0, 1.18), 28.0, 30.0)
    else:
        # 13_antidoto_rapido: camara DENTRO del anillo (Y > -1.8) para retrato limpio del Heroe sin que Crowd_0 lo tape!
        rig["ring"].data.materials.append(rig["ring_em"])
        set_cam_move(cam, tgt, 1, n_frames, (0.65, -1.65, 1.52), (-0.55, -1.38, 1.46), (0, 0, 1.32), (0, 0, 1.38), 30.0, 34.0)

    render_clip(scene, shot_id, n_frames)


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
            print(f"[SKIP] {sid}.mp4 ya existe", flush=True)
            return False
        return True

    t_global = time.time()

    # Set A: Lineas + Bucle + Cover HD
    set_a_ids = ["01_hook_7actores_open", "03_lineas_obvias", "14_cierre_loop_close"]
    a_need = [sid for sid in set_a_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if a_need or need_cover:
        rig_a = build_stage_lines_9x16()
        for sid in a_need:
            render_lines_shot(rig_a, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s006(rig_a)

    # Set B: Swarthmore 1951
    set_b_ids = ["02_swarthmore_1951", "04_la_trampa_silla7", "05_seis_mienten_c", "06_silencio_miradas", "07_sin_castigo_ni_premio"]
    b_need = [sid for sid in set_b_ids if need_shot(sid)]
    if b_need:
        rig_b = build_stage_swarthmore_9x16()
        for sid in b_need:
            render_swarthmore_shot(rig_b, sid, shots_by_id[sid]["blenderFrames24"])

    # Set C: Grafica 3D 75% + Escaner fMRI
    set_c_ids = ["08_el_dato_75pct", "09_uno_de_cada_tres", "10_giro_fmri_2005", "11_amigdala_miedo"]
    c_need = [sid for sid in set_c_ids if need_shot(sid)]
    if c_need:
        rig_c = build_stage_data_and_brain_9x16()
        for sid in c_need:
            render_data_brain_shot(rig_c, sid, shots_by_id[sid]["blenderFrames24"])

    # Set D: Circulo de Unanimidad Moderno
    set_d_ids = ["12_hoy_redes_reuniones", "13_antidoto_rapido"]
    d_need = [sid for sid in set_d_ids if need_shot(sid)]
    if d_need:
        rig_d = build_stage_circle_9x16()
        for sid in d_need:
            render_circle_shot(rig_d, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-006 COMPLETADO en {(time.time()-t_global)/60.0:.2f} min ===", flush=True)


if __name__ == "__main__":
    main()
