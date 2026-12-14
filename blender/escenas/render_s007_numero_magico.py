# -*- coding: utf-8 -*-
"""
render_s007_numero_magico.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE 9:16)
para el Short S-007 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"El numero magico de personas que necesita un grupo para doblegar tu criterio"

Caracteristicas:
- Lee src/shorts/s007/s007_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_numero_magico_open
  en la Plataforma de la Curva 3D (1 -> 2 -> 3 EXPLOSION -> meseta 15).
- 4 sets Noir 9:16 distintos (14 planos):
  * Set A: Curva 3D de Tamano de Grupo (01, 05, 06, 14 + Cover HD)
  * Set B: Arena de Escala de Grupo 1 vs 1 / 1 vs 2 / 1 vs 15 (02, 03, 04)
  * Set C: Trio de Unanimidad & Muro Social/Oficina (07, 08, 11, 12, 13)
  * Set D: Escaner Cerebral fMRI de Consenso Tribal (09, 10)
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s007", "s007_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s007")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# En 9:16 (sensor horizontal 20.25mm), Y=-5.85 lens=27mm da 4.38m horizontales limpios!
# ==============================================================================
LOOP_CAM_LOC = (-0.85, -5.85, 1.75)
LOOP_CAM_TGT = (0.0, 0.0, 1.48)
LOOP_LENS = 27.0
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
    print(f"[RENDER S-007] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# SET A: CURVA 3D DE TAMANO DE GRUPO (1, 2, 3 EXPLOSION, 4, 7, 15) + BUCLE + COVER
# ==============================================================================
def build_stage_curve_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S7CurFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    plinth_mat = pe.make_pbr_material("Mat_S7CurPlinth", (0.048, 0.064, 0.096, 1.0), roughness=0.25, metallic=0.80)
    grid_em = pe.make_emissive_material("Mat_S7CurGrid", pe.PALETTE["cyan"], strength=2.0)
    amber_line = pe.make_emissive_material("Mat_S7CurRef", pe.PALETTE["amber"], strength=4.2)

    mat_cyan = pe.make_pbr_material("Mat_S7Cyan", pe.PALETTE["cyan"], roughness=0.20, emission_color=pe.PALETTE["cyan"], emission_strength=3.8)
    mat_amber = pe.make_pbr_material("Mat_S7Amber", pe.PALETTE["amber"], roughness=0.20, emission_color=pe.PALETTE["amber"], emission_strength=4.0)
    mat_red = pe.make_pbr_material("Mat_S7Red", pe.PALETTE["red_alert"], roughness=0.20, emission_color=pe.PALETTE["red_alert"], emission_strength=4.6)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-4, 5):
        pe.add_box(f"GX_{g}", size=(10.0, 0.012, 0.005), location=(0, g * 0.85, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 10.0, 0.005), location=(g * 0.85, 0, 0.004), mat=grid_em, bevel=0.0)

    # 6 barras compactas en X = [-1.25, -0.75, -0.25, +0.25, +0.75, +1.25] -> ancho total 2.86m perfecto en 9:16!
    pe.add_box("Plinth", size=(3.15, 1.15, 0.14), location=(0, 0, 0.07), mat=plinth_mat, bevel=0.02)
    for lv in (0.7, 1.4, 2.1, 2.8):
        pe.add_box(f"Ref_{lv}", size=(3.05, 0.015, 0.015), location=(0, 0.52, 0.14 + lv), mat=amber_line, bevel=0.0)

    xs = [-1.25, -0.75, -0.25, 0.25, 0.75, 1.25]
    mats = [mat_cyan, mat_amber, mat_red, mat_red, mat_red, mat_red]
    heights = [0.26, 0.96, 2.48, 2.66, 2.82, 2.74]
    bars = []
    for i, (x, m, h) in enumerate(zip(xs, mats, heights)):
        piv = bpy.data.objects.new(f"Piv_Curve_{i}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.14)
        pe.add_box(f"CurveBar_{i}", size=(0.34, 0.34, 1.0), location=(0, 0, 0.5), mat=m, bevel=0.015, parent=piv)
        piv.scale = (1.0, 1.0, h)
        bars.append({"piv": piv, "h": h})

    # Halo vertical brillante rodeando la Barra #3 (index 2, x = -0.25) — el Numero Magico!
    bpy.ops.mesh.primitive_torus_add(major_radius=0.38, minor_radius=0.022, major_segments=48, minor_segments=12, location=(-0.25, 0, 2.62), rotation=(0, 0, 0))
    halo3 = bpy.context.active_object
    halo3.name = "MagicThreeHalo"
    bpy.ops.object.shade_smooth()
    halo3.data.materials.append(amber_line)

    pe.add_spot_light("Cv_Key", location=(-1.2, -4.4, 5.2), target=(0, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=60.0)
    pe.add_area_light("Cv_RimRed", location=(2.8, 2.0, 2.8), target=(0.4, 0, 1.7), energy=280.0, color=(1.0, 0.16, 0.16), size=2.2)
    pe.add_area_light("Cv_RimCyan", location=(-2.8, 2.0, 2.4), target=(-0.9, 0, 1.1), energy=240.0, color=(0.14, 0.76, 1.0), size=2.0)

    return {"scene": scene, "bars": bars, "halo3": halo3}


def render_curve_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for b in rig["bars"]:
        clear_anim(b["piv"])
        b["piv"].scale = (1.0, 1.0, b["h"])
    clear_anim(rig["halo3"])
    rig["halo3"].scale = (1.0, 1.0, 1.0)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_numero_magico_open":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.65, -5.05, 1.95),
            tgt1=LOOP_CAM_TGT, tgt2=(-0.15, 0.0, 1.65),
            lens1=LOOP_LENS, lens2=30.0,
        )
    elif shot_id == "05_tres_actores_32pct":
        # Solo barras 1, 2 y la explosiva 3 (32%) subiendo con impacto!
        for i in (3, 4, 5):
            rig["bars"][i]["piv"].scale = (1.0, 1.0, 0.001)
        b3 = rig["bars"][2]["piv"]
        b3.scale = (1.0, 1.0, 0.12)
        b3.keyframe_insert(data_path="scale", frame=1)
        b3.scale = (1.0, 1.0, 2.48)
        b3.keyframe_insert(data_path="scale", frame=int(n_frames * 0.50))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.25, -5.25, 1.35), loc2=(0.45, -4.85, 2.05),
            tgt1=(-0.65, 0.0, 1.25), tgt2=(-0.35, 0.0, 1.60),
            lens1=28.0, lens2=31.0,
        )
    elif shot_id == "06_meseta_4_a_15":
        # Barras 4, 7 y 15 emergen formando la meseta perfecta!
        for idx, frac in ((3, 0.35), (4, 0.55), (5, 0.72)):
            p = rig["bars"][idx]["piv"]
            p.scale = (1.0, 1.0, 0.12)
            p.keyframe_insert(data_path="scale", frame=1)
            p.scale = (1.0, 1.0, rig["bars"][idx]["h"])
            p.keyframe_insert(data_path="scale", frame=int(n_frames * frac))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.95, -5.95, 2.05), loc2=(1.05, -5.65, 1.85),
            tgt1=(0.0, 0.0, 1.55), tgt2=(0.20, 0.0, 1.65),
            lens1=27.0, lens2=28.0,
        )
    elif shot_id == "14_cierre_loop_close":
        end_f = max(3, n_frames - 2)
        clear_anim(cam)
        clear_anim(tgt)
        clear_anim(cam.data)
        cam.location = Vector((0.95, -4.95, 2.15))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.20, 0.0, 1.60))
        tgt.keyframe_insert(data_path="location", frame=1)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=end_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=n_frames)

        cam.data.lens = 30.0
        cam.data.keyframe_insert(data_path="lens", frame=1)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=end_f)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=n_frames)

    render_clip(scene, shot_id, n_frames)


def render_cover_s007(rig):
    scene = rig["scene"]
    configure_fast_eevee_9x16(scene, samples=24, width=1080, height=1920)
    scene.render.image_settings.file_format = "PNG"
    for b in rig["bars"]:
        clear_anim(b["piv"])
        b["piv"].scale = (1.0, 1.0, b["h"])
    cam, tgt = pe.create_camera("Cam_Cover_S007", location=(-0.55, -5.85, 1.72), target=(0.0, 0.0, 1.48), lens=27.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_9x16(scene)


# ==============================================================================
# SET B: ARENA DE ESCALA DE GRUPO 1 -> 2 -> 15 (SHOTS 02, 03, 04)
# ==============================================================================
def build_stage_scale_arena_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S7ArFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.75)
    amber_em = pe.make_emissive_material("Mat_S7ArAmber", pe.PALETTE["amber"], strength=6.8)
    red_em = pe.make_emissive_material("Mat_S7ArRed", pe.PALETTE["red_alert"], strength=6.5)
    cyan_em = pe.make_emissive_material("Mat_S7ArCyan", pe.PALETTE["cyan"], strength=6.5)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Heroe a la izquierda-frente (0, -1.65) mirando hacia el abanico de actores en +Y
    pe.add_cylinder("HeroDisc", radius=0.52, depth=0.02, location=(0.0, -1.65, 0.01), mat=amber_em)
    hero = pe.create_minimal_character("ScaleHero", role="subject", location=(0.0, -1.65, 0.0), rotation_z=0.0, pose="standing", expression="neutral", accent_color=pe.PALETTE["amber"])

    # 15 actores organizados en 2 arcos frontales detras de Y >= 0.45 (nunca tapan al Heroe!)
    actors = []
    # Fila 1 (5 actores frontales): centro (idx 0), izq/der (idx 1..4)
    row1_coords = [(0.0, 0.65), (-0.85, 0.85), (0.85, 0.85), (-1.65, 1.25), (1.65, 1.25)]
    # Fila 2 (10 actores detras para el plano 1 -> 15)
    row2_coords = [(-2.0 + i * 0.44, 2.25 + (i % 2) * 0.35) for i in range(10)]
    for i, (ax, ay) in enumerate(row1_coords + row2_coords):
        rot_z = math.atan2(-ax, -1.65 - ay)
        ch = pe.create_minimal_character(f"Act_{i}", role="shadow", location=(ax, ay, 0.0), rotation_z=rot_z, pose="standing", expression="authoritative", accent_color=pe.PALETTE["red_alert"])
        actors.append(ch)

    pe.add_spot_light("Ar_HeroSpot", location=(0, -2.5, 4.0), target=(0, -1.65, 1.2), energy=400.0, color=(1.0, 0.78, 0.40), spot_deg=38.0)
    pe.add_area_light("Ar_CrowdRed", location=(0, 3.6, 3.2), target=(0, 1.1, 1.2), energy=320.0, color=(1.0, 0.18, 0.18), size=3.4)
    pe.add_area_light("Ar_CoolFill", location=(-3.2, -0.5, 2.6), target=(0, 0.5, 1.2), energy=220.0, color=(0.20, 0.72, 1.0), size=2.4)

    return {"scene": scene, "hero": hero, "actors": actors, "cyan_em": cyan_em, "red_em": red_em}


def set_actor_vis(actors, count):
    for i, ch in enumerate(actors):
        sc = (1.0, 1.0, 1.0) if i < count else (0.0001, 0.0001, 0.0001)
        ch["root"].scale = sc


def render_scale_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.2, 2.0), target=(0, 0.5, 1.2), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_asch_escala_1_a_15":
        # Todos los 15 actores visibles en un abanico imponente frente al Heroe!
        set_actor_vis(rig["actors"], 15)
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -4.8, 3.45), (1.6, -4.4, 2.25), (0.0, 0.65, 1.05), (0.0, 1.25, 1.15), 26.0, 28.0)
    elif shot_id == "03_un_actor_3pct":
        # Solo 1 actor frente al Heroe (1 vs 1 tranquilo en plano 3/4 limpio sin cortes!)
        set_actor_vis(rig["actors"], 1)
        set_cam_move(cam, tgt, 1, n_frames, (-1.15, -4.35, 1.75), (1.05, -4.15, 1.60), (0.0, -0.35, 1.25), (0.0, -0.25, 1.28), 28.0, 30.0)
    elif shot_id == "04_dos_actores_13pct":
        # Exactamente 2 actores frente al Heroe (idx 1 y idx 2 simetricos)!
        set_actor_vis(rig["actors"], 0)
        rig["actors"][1]["root"].scale = (1.0, 1.0, 1.0)
        rig["actors"][2]["root"].scale = (1.0, 1.0, 1.0)
        set_cam_move(cam, tgt, 1, n_frames, (0.95, -4.45, 1.85), (-0.95, -4.15, 1.65), (0.0, 0.35, 1.25), (0.0, 0.55, 1.28), 28.0, 30.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET C: TRIO DE UNANIMIDAD, MURO SOCIAL & ANTIDOTO (SHOTS 07, 08, 11, 12, 13)
# ==============================================================================
def build_stage_trio_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S7TrFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    red_em = pe.make_emissive_material("Mat_S7TrRed", pe.PALETTE["red_alert"], strength=6.5)
    amber_em = pe.make_emissive_material("Mat_S7TrAmber", pe.PALETTE["amber"], strength=6.5)
    em_em = pe.make_emissive_material("Mat_S7TrEm", pe.PALETTE["emerald"], strength=7.0)
    cyan_em = pe.make_emissive_material("Mat_S7TrCyan", pe.PALETTE["cyan"], strength=6.0)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo luminoso bajo el Trio + Heroe
    bpy.ops.mesh.primitive_torus_add(major_radius=1.65, minor_radius=0.032, major_segments=56, minor_segments=12, location=(0, 0, 0.04))
    ring = bpy.context.active_object
    ring.name = "TrioRing"
    bpy.ops.object.shade_smooth()
    ring.data.materials.append(red_em)

    # Heroe en el centro-frente (0, -0.85) mirando hacia el trio en +Y (nunca tapado desde -Y!)
    hero = pe.create_minimal_character("TrioHero", role="subject", location=(0, -0.85, 0), rotation_z=math.radians(180), pose="standing", expression="tense", accent_color=pe.PALETTE["amber"])

    # Exactamente 3 figuras carmesi formando el muro de consenso en +Y: (-1.05, 0.95), (0, 1.15), (+1.05, 0.95)
    trio = []
    for i, (tx, ty) in enumerate([(-1.05, 0.95), (0.0, 1.15), (1.05, 0.95)]):
        ch = pe.create_minimal_character(f"Trio_{i}", role="shadow", location=(tx, ty, 0), rotation_z=math.atan2(-tx, -0.85 - ty), pose="standing", expression="authoritative", accent_color=pe.PALETTE["red_alert"])
        trio.append(ch)

    # 3 paneles luminosos "3 Comentarios Virales" flotando detras del trio (Y = 2.45)
    tiles = []
    for i, (tx, m) in enumerate([(-1.05, red_em), (0.0, amber_em), (1.05, cyan_em)]):
        t = pe.add_box(f"SocialTile_{i}", size=(0.76, 0.08, 0.52), location=(tx, 2.45, 2.15), mat=m, bevel=0.02)
        tiles.append(t)

    pe.add_spot_light("Tr_HeroSpot", location=(0, -2.2, 4.0), target=(0, -0.85, 1.25), energy=400.0, color=(1.0, 0.78, 0.42), spot_deg=38.0)
    pe.add_area_light("Tr_RedBack", location=(0, 3.0, 2.8), target=(0, 1.0, 1.3), energy=300.0, color=(1.0, 0.18, 0.18), size=3.0)
    pe.add_area_light("Tr_EmFill", location=(2.6, -1.8, 2.4), target=(0, 0, 1.2), energy=220.0, color=(0.14, 0.85, 0.65), size=2.2)

    return {"scene": scene, "ring": ring, "red_em": red_em, "em_em": em_em, "hero": hero, "trio": trio, "tiles": tiles}


def render_trio_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for ch in rig["trio"]:
        clear_anim(ch["head"])
        ch["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["em_em"] if shot_id == "13_pausa_volumen_no_verdad" else rig["red_em"])

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -4.6, 2.2), target=(0, 0.4, 1.25), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "07_tres_voces_bastan":
        # Plano abierto frontal mostrando los 3 gigantes rojos frente al Heroe!
        set_cam_move(cam, tgt, 1, n_frames, (-1.15, -4.85, 2.65), (1.15, -4.45, 1.85), (0.0, 0.45, 1.15), (0.0, 0.85, 1.30), 28.0, 30.0)
    elif shot_id == "08_uno_error_dos_azar":
        # Paneo cercano sobre las 3 figuras del trio formando el patron
        set_cam_move(cam, tgt, 1, n_frames, (-1.45, -2.65, 1.55), (1.45, -2.65, 1.55), (-0.65, 1.0, 1.32), (0.65, 1.0, 1.32), 30.0, 30.0)
    elif shot_id == "11_tres_comentarios_redes":
        # Enfoque dramatico en los 3 bloques luminosos virales detras del trio!
        set_cam_move(cam, tgt, 1, n_frames, (-0.85, -3.55, 1.45), (0.85, -3.15, 2.05), (0.0, 1.85, 1.85), (0.0, 2.25, 2.05), 28.0, 30.0)
    elif shot_id == "12_tres_colegas_reunion":
        # Los 3 asienten al unisono!
        for ch in rig["trio"]:
            hd = ch["head"]
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=1)
            hd.rotation_euler = Euler((math.radians(18), 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.40))
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.72))
            hd.rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=n_frames)
        set_cam_move(cam, tgt, 1, n_frames, (0.95, -3.85, 1.65), (-0.85, -3.55, 1.55), (0.0, 0.85, 1.32), (0.0, 1.05, 1.36), 28.0, 32.0)
    elif shot_id == "13_pausa_volumen_no_verdad":
        # Camara limpia frente al Heroe (Y = -2.65 mirando a (0, -0.85)) con anillo esmeralda brillando!
        set_cam_move(cam, tgt, 1, n_frames, (0.65, -2.95, 1.50), (-0.55, -2.55, 1.46), (0.0, -0.85, 1.34), (0.0, -0.85, 1.38), 32.0, 36.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET D: ESCANER CEREBRAL fMRI — CONSENSO TRIBAL (SHOTS 09, 10)
# ==============================================================================
def build_stage_brain_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S7BrFloor", (0.012, 0.018, 0.032, 1.0), roughness=0.22, specular=0.75)
    cortex_mat = pe.make_pbr_material("Mat_S7BrCortex", (0.14, 0.22, 0.36, 1.0), roughness=0.28, metallic=0.15, coat=0.4)
    vis_mat = pe.make_pbr_material("Mat_S7BrVis", pe.PALETTE["cyan"], roughness=0.18, emission_color=pe.PALETTE["cyan"], emission_strength=4.2)
    amyg_mat = pe.make_pbr_material("Mat_S7BrAmyg", pe.PALETTE["red_alert"], roughness=0.18, emission_color=pe.PALETTE["red_alert"], emission_strength=5.8)
    ring_c = pe.make_emissive_material("Mat_S7BrRingC", pe.PALETTE["cyan"], strength=4.2)
    ring_a = pe.make_emissive_material("Mat_S7BrRingA", pe.PALETTE["amber"], strength=4.5)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    brain_root = bpy.data.objects.new("BrainRoot", None)
    bpy.context.scene.collection.objects.link(brain_root)
    brain_root.location = (0, 0, 1.55)
    for side in (-1, 1):
        lobe = pe.add_sphere(f"Lobe_{side}", radius=0.48, location=(side * 0.26, 0.05, 0.06), mat=cortex_mat, parent=brain_root)
        lobe.scale = (0.82, 1.32, 0.94)
        vis = pe.add_sphere(f"Vis_{side}", radius=0.33, location=(side * 0.22, 0.48, -0.02), mat=vis_mat, parent=brain_root)
        vis.scale = (0.85, 0.96, 0.90)
        pe.add_sphere(f"Amyg_{side}", radius=0.17, location=(side * 0.17, -0.06, -0.32), mat=amyg_mat, parent=brain_root)
    pe.add_cylinder("Stem", radius=0.13, depth=0.48, location=(0, 0.10, -0.54), rotation=(math.radians(-14), 0, 0), mat=cortex_mat, parent=brain_root)

    rings = []
    for idx, (r, mat, rot) in enumerate([
        (1.08, ring_c, (math.radians(78), math.radians(15), 0)),
        (1.28, ring_a, (math.radians(-62), math.radians(-22), math.radians(30))),
    ]):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.018, major_segments=52, minor_segments=10, location=(0, 0, 1.55), rotation=rot)
        rg = bpy.context.active_object
        rg.name = f"BrRing_{idx}"
        bpy.ops.object.shade_smooth()
        rg.data.materials.append(mat)
        rings.append(rg)

    pe.add_spot_light("Br_Top", location=(0, -3.2, 4.5), target=(0, 0, 1.55), energy=360.0, color=(0.80, 0.92, 1.0), spot_deg=56.0)
    pe.add_area_light("Br_Red", location=(-2.4, -1.8, 1.2), target=(0, 0, 1.3), energy=260.0, color=(1.0, 0.16, 0.16), size=1.8)

    return {"scene": scene, "brain": brain_root, "rings": rings}


def render_brain_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["brain"])
    rig["brain"].rotation_euler = Euler((0, 0, math.radians(-20)), "XYZ")
    rig["brain"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["brain"].rotation_euler = Euler((0, 0, math.radians(24)), "XYZ")
    rig["brain"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    for r in rig["rings"]:
        clear_anim(r)
        b_rot = r.rotation_euler.copy()
        r.keyframe_insert(data_path="rotation_euler", frame=1)
        r.rotation_euler = Euler((b_rot.x + math.radians(28), b_rot.y - math.radians(20), b_rot.z + math.radians(42)), "XYZ")
        r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -4.4, 1.55), target=(0, 0, 1.5), lens=32.0, dof_fstop=3.0)
    scene.camera = cam
    if shot_id == "09_senal_consenso_tribal":
        set_cam_move(cam, tgt, 1, n_frames, (-1.9, -4.3, 1.35), (1.7, -3.9, 1.55), (0, -0.05, 1.38), (0, -0.05, 1.42), 30.0, 34.0)
    else:
        set_cam_move(cam, tgt, 1, n_frames, (2.6, 2.5, 1.80), (1.9, 3.1, 1.50), (0, 0.15, 1.52), (0, 0.25, 1.52), 30.0, 34.0)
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

    # Set A: Curva 3D + Bucle + Cover HD
    a_ids = ["01_hook_numero_magico_open", "05_tres_actores_32pct", "06_meseta_4_a_15", "14_cierre_loop_close"]
    a_need = [sid for sid in a_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if a_need or need_cover:
        rig_a = build_stage_curve_9x16()
        for sid in a_need:
            render_curve_shot(rig_a, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s007(rig_a)

    # Set B: Arena de Escala 1 -> 15
    b_ids = ["02_asch_escala_1_a_15", "03_un_actor_3pct", "04_dos_actores_13pct"]
    b_need = [sid for sid in b_ids if need_shot(sid)]
    if b_need:
        rig_b = build_stage_scale_arena_9x16()
        for sid in b_need:
            render_scale_shot(rig_b, sid, shots_by_id[sid]["blenderFrames24"])

    # Set C: Trio de Unanimidad + Muro Social + Antidoto
    c_ids = ["07_tres_voces_bastan", "08_uno_error_dos_azar", "11_tres_comentarios_redes", "12_tres_colegas_reunion", "13_pausa_volumen_no_verdad"]
    c_need = [sid for sid in c_ids if need_shot(sid)]
    if c_need:
        rig_c = build_stage_trio_9x16()
        for sid in c_need:
            render_trio_shot(rig_c, sid, shots_by_id[sid]["blenderFrames24"])

    # Set D: Escaner Cerebral fMRI
    d_ids = ["09_senal_consenso_tribal", "10_dudar_ojos_antes_grupo"]
    d_need = [sid for sid in d_ids if need_shot(sid)]
    if d_need:
        rig_d = build_stage_brain_9x16()
        for sid in d_need:
            render_brain_shot(rig_d, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-007 COMPLETADO en {(time.time()-t_global)/60.0:.2f} min ===", flush=True)


if __name__ == "__main__":
    main()
