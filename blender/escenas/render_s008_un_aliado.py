# -*- coding: utf-8 -*-
"""
render_s008_un_aliado.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE 9:16)
para el Short S-008 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"Por que UN solo aliado rompe casi por completo la presion social (Asch 1951)"

Caracteristicas:
- Lee src/shorts/s008/s008_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_un_aliado_open
  en la Arena del Aliado Esmeralda (Heroe + Aliado Esmeralda rompiendo el muro de 6 complices rojos).
- 4 sets Noir 9:16 distintos (14 planos):
  * Set A: Arena del Aliado Esmeralda & Bucle (01, 04, 10, 12, 13, 14 + Cover HD)
  * Set B: Muro de Unanimidad & La Grieta Luminosa (02, 09, 11)
  * Set C: Grafica 3D de Desplome 37% -> 5.5% -> 9% (03, 05, 08)
  * Set D: Pedestal de las 3 Respuestas / Disidente Erroneo (06, 07)
- Preset Fast EEVEE optimizado: 720x1280 @ 24fps, 6 samples, use_soft_shadows=False, SSR=False, sombras 512.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s008", "s008_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s008")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (-0.45, -4.55, 1.62)
LOOP_CAM_TGT = (0.05, -0.35, 1.24)
LOOP_LENS = 28.0
LOOP_DOF = 3.0
LOOP_ALLY_LOC = (0.58, -0.55, 0.0)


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


def set_cam_move(cam, tgt, f1, f2, loc1, loc2, tgt1, tgt2, lens1=30.0, lens2=30.0):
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
    print(f"[RENDER S-008] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# SET A: ARENA DEL ALIADO ESMERALDA + BUCLE EXACTO (01, 04, 10, 12, 13, 14 + COVER)
# ==============================================================================
def build_stage_ally_arena_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S8AlFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    red_em = pe.make_emissive_material("Mat_S8AlRed", pe.PALETTE["red_alert"], strength=6.5)
    em_em = pe.make_emissive_material("Mat_S8AlEm", pe.PALETTE["emerald"], strength=7.5)
    amber_em = pe.make_emissive_material("Mat_S8AlAmber", pe.PALETTE["amber"], strength=6.5)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo luminoso bajo Heroe + Aliado
    bpy.ops.mesh.primitive_torus_add(major_radius=1.55, minor_radius=0.032, major_segments=56, minor_segments=12, location=(0.05, -0.45, 0.04))
    ring = bpy.context.active_object
    ring.name = "AllyRing"
    bpy.ops.object.shade_smooth()
    ring.data.materials.append(em_em)

    # Haz vertical esmeralda montado en pivote para escalar limpio sin deformar grosor!
    beacon_piv = bpy.data.objects.new("Piv_AllyBeacon", None)
    bpy.context.scene.collection.objects.link(beacon_piv)
    beacon_piv.location = (0.58, 0.25, 0.0)
    pe.add_box("AllyBeacon", size=(0.055, 0.055, 4.2), location=(0.0, 0.0, 2.1), mat=em_em, bevel=0.0, parent=beacon_piv)

    # Heroe a la izquierda-frente (-0.48, -0.55), mirando al frente (-Y) para lectura limpia de rostro!
    hero = pe.create_minimal_character("AllyHero", role="subject", location=(-0.48, -0.55, 0.0), rotation_z=math.radians(180), pose="standing", expression="neutral", accent_color=pe.PALETTE["amber"])

    # El Aliado Esmeralda (+0.58, -0.55) junto al Heroe!
    ally = pe.create_minimal_character("EmeraldAlly", role="highlighted", location=LOOP_ALLY_LOC, rotation_z=math.radians(180), pose="standing", expression="authoritative", accent_color=pe.PALETTE["emerald"])

    # 6 complices en semiciruclo TRASERO (Y >= +1.15) -> CERO obstruccion frontal!
    crowd_coords = [(-2.1, 1.25), (-1.25, 1.65), (-0.42, 1.88), (0.42, 1.88), (1.25, 1.65), (2.1, 1.25)]
    for i, (cx, cy) in enumerate(crowd_coords):
        pe.create_minimal_character(f"Confed_{i}", role="shadow", location=(cx, cy, 0.0), rotation_z=math.radians(180), pose="standing", expression="authoritative", accent_color=pe.PALETTE["red_alert"])

    pe.add_spot_light("Al_HeroSpot", location=(-0.55, -2.4, 4.0), target=(-0.48, -0.55, 1.25), energy=360.0, color=(1.0, 0.80, 0.45), spot_deg=38.0)
    pe.add_spot_light("Al_AllySpot", location=(0.65, -2.4, 4.0), target=(0.58, -0.55, 1.25), energy=420.0, color=(0.18, 0.96, 0.68), spot_deg=40.0)
    pe.add_area_light("Al_CrowdRed", location=(0, 3.6, 2.8), target=(0, 1.4, 1.2), energy=320.0, color=(1.0, 0.16, 0.18), size=3.4)

    return {"scene": scene, "ring": ring, "red_em": red_em, "em_em": em_em, "amber_em": amber_em, "beacon": beacon_piv, "hero": hero, "ally": ally}


def render_ally_arena_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["ally"]["root"])
    clear_anim(rig["beacon"])
    rig["ally"]["root"].location = Vector(LOOP_ALLY_LOC)
    rig["beacon"].scale = (1.0, 1.0, 1.0)
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["em_em"])

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_un_aliado_open":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.55, -3.75, 1.52),
            tgt1=LOOP_CAM_TGT, tgt2=(0.10, -0.45, 1.32),
            lens1=LOOP_LENS, lens2=31.0,
        )
    elif shot_id == "04_un_solo_verdad":
        # El aliado da un paso decidido desde la fila trasera (+1.35, +0.95) hasta el lado del Heroe!
        rig["ally"]["root"].location = Vector((1.35, 0.95, 0.0))
        rig["ally"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["ally"]["root"].location = Vector(LOOP_ALLY_LOC)
        rig["ally"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.65))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.25, -4.65, 2.05), loc2=(-0.35, -4.15, 1.55),
            tgt1=(0.45, 0.25, 1.25), tgt2=(0.10, -0.45, 1.28),
            lens1=28.0, lens2=30.0,
        )
    elif shot_id == "10_aliado_sale_sala":
        # El aliado se aleja hacia la oscuridad trasera y el anillo vuelve a rojo intenso!
        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["red_em"])
        rig["beacon"].scale = (0.001, 0.001, 0.001)
        rig["ally"]["root"].location = Vector(LOOP_ALLY_LOC)
        rig["ally"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["ally"]["root"].location = Vector((2.65, 2.65, 0.0))
        rig["ally"]["root"].keyframe_insert(data_path="location", frame=n_frames)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.55, -4.25, 1.65), loc2=(-1.05, -4.85, 2.15),
            tgt1=(0.15, -0.35, 1.25), tgt2=(-0.35, -0.45, 1.22),
            lens1=28.0, lens2=30.0,
        )
    elif shot_id == "12_frase_que_libera":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.15, -3.95, 1.48), loc2=(0.95, -3.65, 1.58),
            tgt1=(0.05, -0.45, 1.32), tgt2=(0.05, -0.45, 1.36),
            lens1=30.0, lens2=33.0,
        )
    elif shot_id == "13_primera_grieta":
        # Retrato heroico limpio centrado en Heroe + Aliado esmeralda!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.25, -3.35, 1.45), loc2=(-0.25, -2.95, 1.52),
            tgt1=(-0.05, -0.55, 1.34), tgt2=(0.05, -0.55, 1.38),
            lens1=32.0, lens2=36.0,
        )
    elif shot_id == "14_cierre_loop_close":
        end_f = max(3, n_frames - 2)
        clear_anim(cam)
        clear_anim(tgt)
        clear_anim(cam.data)
        cam.location = Vector((0.85, -3.85, 1.92))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.15, -0.25, 1.38))
        tgt.keyframe_insert(data_path="location", frame=1)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=end_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=n_frames)

        cam.data.lens = 31.0
        cam.data.keyframe_insert(data_path="lens", frame=1)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=end_f)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=n_frames)

    render_clip(scene, shot_id, n_frames)


def render_cover_s008(rig):
    scene = rig["scene"]
    configure_fast_eevee_9x16(scene, samples=24, width=1080, height=1920)
    scene.render.image_settings.file_format = "PNG"
    clear_anim(rig["ally"]["root"])
    rig["ally"]["root"].location = Vector(LOOP_ALLY_LOC)
    rig["beacon"].scale = (1.0, 1.0, 1.0)
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["em_em"])
    cam, tgt = pe.create_camera("Cam_Cover_S008", location=(-0.35, -4.35, 1.58), target=(0.05, -0.45, 1.28), lens=28.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_9x16(scene)


# ==============================================================================
# SET B: MURO DE UNANIMIDAD & GRIETA LUMINOSA (SHOTS 02, 09, 11)
# ==============================================================================
def build_stage_wall_crack_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S8WlFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.72)
    wall_mat = pe.make_pbr_material("Mat_S8WlBlock", (0.04, 0.05, 0.075, 1.0), roughness=0.30, metallic=0.72)
    red_em = pe.make_emissive_material("Mat_S8WlRed", pe.PALETTE["red_alert"], strength=6.0)
    em_em = pe.make_emissive_material("Mat_S8WlEm", pe.PALETTE["emerald"], strength=8.5)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Dos mitades de muro monolitico oscuro que se abren dejando pasar una grieta esmeralda brillante!
    wall_l = pe.add_box("WallLeft", size=(2.6, 0.35, 3.6), location=(-1.32, 1.65, 1.8), mat=wall_mat, bevel=0.02)
    wall_r = pe.add_box("WallRight", size=(2.6, 0.35, 3.6), location=(1.32, 1.65, 1.8), mat=wall_mat, bevel=0.02)
    crack_beam = pe.add_box("CrackLight", size=(0.12, 0.12, 3.8), location=(0.0, 1.85, 1.9), mat=em_em, bevel=0.0)

    # 7 figuras rojas en fila frente al muro + Heroe solo frente a ellas
    pe.add_cylinder("SoloSpotDisc", radius=0.48, depth=0.02, location=(0.0, -1.55, 0.01), mat=red_em)
    pe.create_minimal_character("WallHero", role="subject", location=(0.0, -1.55, 0.0), rotation_z=0.0, pose="standing", expression="tense", accent_color=pe.PALETTE["amber"])
    for i in range(7):
        x = -1.95 + i * 0.65
        pe.create_minimal_character(f"WallCrowd_{i}", role="shadow", location=(x, 0.65, 0.0), rotation_z=math.radians(180), pose="standing", expression="authoritative", accent_color=pe.PALETTE["red_alert"])

    pe.add_spot_light("Wl_Hero", location=(0, -2.5, 4.0), target=(0, -1.55, 1.2), energy=360.0, color=(1.0, 0.78, 0.42), spot_deg=40.0)
    pe.add_area_light("Wl_Red", location=(-2.8, -0.2, 2.4), target=(0, 0.65, 1.2), energy=280.0, color=(1.0, 0.16, 0.18), size=2.6)
    pe.add_area_light("Wl_Em", location=(0, 2.6, 2.0), target=(0, 0.8, 1.4), energy=340.0, color=(0.14, 0.96, 0.64), size=2.0)

    return {"scene": scene, "wl": wall_l, "wr": wall_r, "beam": crack_beam}


def render_wall_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["wl"])
    clear_anim(rig["wr"])
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.0, 2.0), target=(0, 0.5, 1.3), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_muro_siete_actores":
        rig["wl"].location = Vector((-1.30, 1.65, 1.8))
        rig["wr"].location = Vector((1.30, 1.65, 1.8))
        set_cam_move(cam, tgt, 1, n_frames, (-1.45, -4.75, 2.65), (1.35, -4.45, 1.85), (0.0, 0.45, 1.20), (0.0, 0.65, 1.28), 27.0, 29.0)
    elif shot_id == "09_clave_unanimidad":
        # El muro se parte por la mitad revelando la grieta esmeralda!
        rig["wl"].location = Vector((-1.31, 1.65, 1.8))
        rig["wl"].keyframe_insert(data_path="location", frame=1)
        rig["wl"].location = Vector((-1.95, 1.65, 1.8))
        rig["wl"].keyframe_insert(data_path="location", frame=int(n_frames * 0.6))
        rig["wr"].location = Vector((1.31, 1.65, 1.8))
        rig["wr"].keyframe_insert(data_path="location", frame=1)
        rig["wr"].location = Vector((1.95, 1.65, 1.8))
        rig["wr"].keyframe_insert(data_path="location", frame=int(n_frames * 0.6))
        set_cam_move(cam, tgt, 1, n_frames, (0.0, -4.65, 1.55), (0.0, -3.55, 1.78), (0.0, 1.55, 1.65), (0.0, 1.65, 1.80), 28.0, 32.0)
    elif shot_id == "11_silencio_en_trabajo":
        rig["wl"].location = Vector((-1.32, 1.65, 1.8))
        rig["wr"].location = Vector((1.32, 1.65, 1.8))
        set_cam_move(cam, tgt, 1, n_frames, (1.65, -3.85, 1.75), (-1.45, -3.65, 1.65), (0.0, 0.45, 1.25), (0.0, 0.55, 1.28), 28.0, 30.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET C: GRAFICA 3D DE DESPLOME 37% -> 5.5% -> 9% (SHOTS 03, 05, 08)
# ==============================================================================
def build_stage_drop_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S8DtFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    plinth_mat = pe.make_pbr_material("Mat_S8DtPlinth", (0.05, 0.07, 0.10, 1.0), roughness=0.25, metallic=0.80)
    grid_em = pe.make_emissive_material("Mat_S8DtGrid", pe.PALETTE["cyan"], strength=2.0)
    amber_line = pe.make_emissive_material("Mat_S8DtRef", pe.PALETTE["amber"], strength=4.2)
    red_bar = pe.make_pbr_material("Mat_S8DtRed", pe.PALETTE["red_alert"], roughness=0.20, emission_color=pe.PALETTE["red_alert"], emission_strength=4.4)
    em_bar = pe.make_pbr_material("Mat_S8DtEm", pe.PALETTE["emerald"], roughness=0.20, emission_color=pe.PALETTE["emerald"], emission_strength=4.4)
    cyan_bar = pe.make_pbr_material("Mat_S8DtCyan", pe.PALETTE["cyan"], roughness=0.20, emission_color=pe.PALETTE["cyan"], emission_strength=4.2)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-4, 5):
        pe.add_box(f"GX_{g}", size=(9.0, 0.012, 0.005), location=(0, g * 0.85, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 9.0, 0.005), location=(g * 0.85, 0, 0.004), mat=grid_em, bevel=0.0)

    pe.add_box("Plinth", size=(3.0, 1.2, 0.14), location=(0, 0, 0.07), mat=plinth_mat, bevel=0.02)
    for lv in (0.7, 1.4, 2.1, 2.8):
        pe.add_box(f"Ref_{lv}", size=(2.8, 0.015, 0.015), location=(0, 0.55, 0.14 + lv), mat=amber_line, bevel=0.0)

    def make_b(name, x, mat):
        piv = bpy.data.objects.new(f"Piv_{name}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.14)
        pe.add_box(name, size=(0.56, 0.56, 1.0), location=(0, 0, 0.5), mat=mat, bevel=0.02, parent=piv)
        return piv

    b37 = make_b("Bar_37", -0.80, red_bar)
    b5 = make_b("Bar_5_5", 0.0, em_bar)
    b9 = make_b("Bar_9", 0.80, cyan_bar)

    pe.add_spot_light("Dt_Key", location=(-1.2, -4.2, 5.0), target=(0, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=60.0)
    pe.add_area_light("Dt_RimRed", location=(-2.8, 2.0, 2.6), target=(-0.8, 0, 1.6), energy=260.0, color=(1.0, 0.16, 0.16), size=2.0)
    pe.add_area_light("Dt_RimEm", location=(2.6, 2.0, 2.4), target=(0.4, 0, 1.2), energy=260.0, color=(0.14, 0.95, 0.64), size=2.0)

    return {"scene": scene, "b37": b37, "b5": b5, "b9": b9}


def render_drop_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for k in ("b37", "b5", "b9"):
        clear_anim(rig[k])
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.4, 1.8), target=(0, 0, 1.4), lens=30.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "03_tasa_37_pct":
        rig["b5"].scale = (1, 1, 0.001)
        rig["b9"].scale = (1, 1, 0.001)
        rig["b37"].scale = (1, 1, 0.12)
        rig["b37"].keyframe_insert(data_path="scale", frame=1)
        rig["b37"].scale = (1, 1, 2.75)
        rig["b37"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.52))
        set_cam_move(cam, tgt, 1, n_frames, (-1.15, -5.25, 1.35), (0.65, -4.85, 2.05), (-0.55, 0, 1.30), (-0.45, 0, 1.60), 30.0, 32.0)
    elif shot_id == "05_desplome_5_5_pct":
        # Barra 37% fija, Barra 5.5% SE DESPLOMA desde 2.75m hasta 0.42m esmeralda!
        rig["b37"].scale = (1, 1, 2.75)
        rig["b9"].scale = (1, 1, 0.001)
        rig["b5"].scale = (1, 1, 2.75)
        rig["b5"].keyframe_insert(data_path="scale", frame=1)
        rig["b5"].scale = (1, 1, 0.42)
        rig["b5"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.52))
        set_cam_move(cam, tgt, 1, n_frames, (-0.85, -5.35, 2.15), (0.85, -5.05, 1.25), (-0.30, 0, 1.55), (-0.15, 0, 1.15), 30.0, 32.0)
    elif shot_id == "08_caida_9_pct":
        # Barra 37% + 5.5% + Barra 9% (disidente equivocado) desplomandose hasta 0.68m cian!
        rig["b37"].scale = (1, 1, 2.75)
        rig["b5"].scale = (1, 1, 0.42)
        rig["b9"].scale = (1, 1, 2.75)
        rig["b9"].keyframe_insert(data_path="scale", frame=1)
        rig["b9"].scale = (1, 1, 0.68)
        rig["b9"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
        set_cam_move(cam, tgt, 1, n_frames, (0.95, -5.55, 2.05), (-0.75, -5.25, 1.35), (0.10, 0, 1.50), (0.05, 0, 1.20), 29.0, 31.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET D: PEDESTAL DE LAS 3 RESPUESTAS / DISIDENTE ERRONEO (SHOTS 06, 07)
# ==============================================================================
def build_stage_three_choices_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S8ChFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    ped_mat = pe.make_pbr_material("Mat_S8ChPed", (0.05, 0.068, 0.098, 1.0), roughness=0.25, metallic=0.80)
    amber_em = pe.make_emissive_material("Mat_S8ChAmber", pe.PALETTE["amber"], strength=6.8)
    cyan_em = pe.make_emissive_material("Mat_S8ChCyan", pe.PALETTE["cyan"], strength=6.8)
    red_em = pe.make_emissive_material("Mat_S8ChRed", pe.PALETTE["red_alert"], strength=6.8)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    # 3 monolitos de respuesta A (ambar - 3a respuesta), B (cian - correcta), C (rojo - mayoria)
    for idx, (x, h, mat) in enumerate([(-0.95, 1.15, amber_em), (0.0, 1.85, cyan_em), (0.95, 2.65, red_em)]):
        pe.add_box(f"ChPed_{idx}", size=(0.72, 0.72, 0.16), location=(x, 0, 0.08), mat=ped_mat, bevel=0.02)
        pe.add_box(f"ChBar_{idx}", size=(0.24, 0.24, h), location=(x, 0, 0.16 + h * 0.5), mat=mat, bevel=0.015)

    # Disidente frente a la barra ambar (-0.95)
    diss = pe.create_minimal_character("WrongDissenter", role="highlighted", location=(-0.95, -1.35, 0.0), rotation_z=0.0, pose="standing", expression="authoritative", accent_color=pe.PALETTE["amber"])

    pe.add_spot_light("Ch_SpotL", location=(-0.95, -2.5, 4.2), target=(-0.95, -0.5, 1.3), energy=380.0, color=(1.0, 0.75, 0.30), spot_deg=44.0)
    pe.add_spot_light("Ch_SpotR", location=(0.95, -2.5, 4.2), target=(0.5, 0, 1.5), energy=340.0, color=(0.24, 0.78, 1.0), spot_deg=50.0)

    return {"scene": scene, "diss": diss}


def render_choices_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.2, 1.7), target=(0, 0, 1.35), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "06_giro_mas_loco":
        set_cam_move(cam, tgt, 1, n_frames, (0.95, -5.45, 2.05), (-0.85, -4.95, 1.55), (0.0, -0.2, 1.35), (-0.25, -0.4, 1.38), 28.0, 30.0)
    else:
        set_cam_move(cam, tgt, 1, n_frames, (-1.45, -4.65, 1.55), (0.45, -4.35, 1.75), (-0.55, -0.5, 1.30), (-0.35, -0.3, 1.38), 29.0, 32.0)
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

    # Set A: Arena Aliado Esmeralda + Bucle + Cover HD
    a_ids = ["01_hook_un_aliado_open", "04_un_solo_verdad", "10_aliado_sale_sala", "12_frase_que_libera", "13_primera_grieta", "14_cierre_loop_close"]
    a_need = [sid for sid in a_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if a_need or need_cover:
        rig_a = build_stage_ally_arena_9x16()
        for sid in a_need:
            render_ally_arena_shot(rig_a, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s008(rig_a)

    # Set B: Muro de Unanimidad & Grieta
    b_ids = ["02_muro_siete_actores", "09_clave_unanimidad", "11_silencio_en_trabajo"]
    b_need = [sid for sid in b_ids if need_shot(sid)]
    if b_need:
        rig_b = build_stage_wall_crack_9x16()
        for sid in b_need:
            render_wall_shot(rig_b, sid, shots_by_id[sid]["blenderFrames24"])

    # Set C: Grafica 3D Desplome 37% -> 5.5% -> 9%
    c_ids = ["03_tasa_37_pct", "05_desplome_5_5_pct", "08_caida_9_pct"]
    c_need = [sid for sid in c_ids if need_shot(sid)]
    if c_need:
        rig_c = build_stage_drop_9x16()
        for sid in c_need:
            render_drop_shot(rig_c, sid, shots_by_id[sid]["blenderFrames24"])

    # Set D: Pedestal 3 Respuestas (Disidente Erroneo)
    d_ids = ["06_giro_mas_loco", "07_aliado_equivocado"]
    d_need = [sid for sid in d_ids if need_shot(sid)]
    if d_need:
        rig_d = build_stage_three_choices_9x16()
        for sid in d_need:
            render_choices_shot(rig_d, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-008 COMPLETADO en {(time.time()-t_global)/60.0:.2f} min ===", flush=True)


if __name__ == "__main__":
    main()
