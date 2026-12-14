# -*- coding: utf-8 -*-
"""
render_l02_asch.py — Renderizador 3D completo en Blender 3.6 LTS (16:9 Fast EEVEE)
para el Video Largo L-02 de PsicoMisterio:
"Expediente #02: El Experimento de Asch (1951) — Como 7 Extranos Te Hacen Negar Lo Que Ves Con Tus Ojos"

Caracteristicas clave:
- Lee src/largos/l02/l02_manifest.json para sincronizar frames exactos (24fps) de los 96 planos.
- 100% clips 3D animados (1280x720 @ 24fps, 8 samples, SSR OFF, sombras 512, GTAO + Bloom + Filmic)
  optimizados para escalado nitido a 1920x1080 @ 30fps en Remotion.
- 7 mundos Noir Psicologico distintos construidos una sola vez por escenario (maxima velocidad).
- Reanudable automaticamente (salta clips ya renderizados >10KB) y soporta CLI:
    --stages A_SWARTHMORE,B_LINES
    --shots 01_hook_tres_lineas,02_hook_respuesta_obvia
    --force
    --only-thumb
    --skip-thumb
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

MANIFEST_PATH = os.path.join(ROOT, "src", "largos", "l02", "l02_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "l02")
os.makedirs(OUT_DIR, exist_ok=True)


def parse_cli_args():
    argv = sys.argv
    extra = argv[argv.index("--") + 1 :] if "--" in argv else []
    only_stages = None
    only_shots = None
    force = False
    only_thumb = False
    skip_thumb = False
    preview_stages = False
    i = 0
    while i < len(extra):
        if extra[i] == "--stages" and i + 1 < len(extra):
            only_stages = set(s.strip() for s in extra[i + 1].split(",") if s.strip())
            i += 2
        elif extra[i] == "--shots" and i + 1 < len(extra):
            only_shots = set(s.strip() for s in extra[i + 1].split(",") if s.strip())
            i += 2
        elif extra[i] == "--force":
            force = True
            i += 1
        elif extra[i] == "--only-thumb":
            only_thumb = True
            i += 1
        elif extra[i] == "--skip-thumb":
            skip_thumb = True
            i += 1
        elif extra[i] == "--preview-stages":
            preview_stages = True
            i += 1
        else:
            i += 1
    return only_stages, only_shots, force, only_thumb, skip_thumb, preview_stages


def configure_fast_eevee_16x9(scene, samples=6, width=1280, height=720):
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


def set_cam_move(cam, tgt, f1, f2, loc1, loc2, tgt1, tgt2, lens1=36.0, lens2=36.0):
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
    print(f"[RENDER L-02] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


def set_material_emission(mat, color, strength):
    if not mat or not mat.use_nodes:
        return
    for n in mat.node_tree.nodes:
        if n.type == "EMISSION":
            n.inputs["Color"].default_value = color
            n.inputs["Strength"].default_value = strength
        elif n.type == "BSDF_PRINCIPLED":
            if "Emission" in n.inputs:
                n.inputs["Emission"].default_value = color
            if "Emission Strength" in n.inputs:
                n.inputs["Emission Strength"].default_value = strength


# ==============================================================================
# ESCENARIO A: SALA DE SWARTHMORE (1951) — 8 SILLAS SEMICIRCULARES + CABALLETE
# ==============================================================================
def build_stage_swarthmore():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_SwFloor", (0.022, 0.030, 0.048, 1.0), roughness=0.34, specular=0.55)
    wall_mat = pe.make_pbr_material("Mat_SwWall", (0.018, 0.026, 0.044, 1.0), roughness=0.65)
    wood_mat = pe.make_pbr_material("Mat_SwWood", (0.075, 0.042, 0.022, 1.0), roughness=0.36, specular=0.45)
    chair_mat = pe.make_pbr_material("Mat_SwChair", (0.035, 0.045, 0.065, 1.0), roughness=0.45, metallic=0.35)
    card_mat = pe.make_pbr_material("Mat_SwCard", (0.86, 0.88, 0.92, 1.0), roughness=0.55)
    line_dark = pe.make_pbr_material("Mat_SwLineBlack", (0.02, 0.025, 0.04, 1.0), roughness=0.25)
    line_glow_amber = pe.make_emissive_material("Mat_SwLineAmber", pe.PALETTE["amber"], strength=5.0)
    line_glow_cyan = pe.make_emissive_material("Mat_SwLineCyan", pe.PALETTE["cyan"], strength=5.5)
    line_glow_red = pe.make_emissive_material("Mat_SwLineRed", pe.PALETTE["red_alert"], strength=6.0)
    cyan_strip = pe.make_emissive_material("Mat_SwStrip", pe.PALETTE["cyan"], strength=2.6)

    # Suelo y pared trasera detras del caballete (Y = 3.85 — cero obstruccion a camaras!)
    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(16, 0.2, 6.0), location=(0, 3.85, 3.0), mat=wall_mat, bevel=0.0)
    for x in (-4.2, -1.8, 1.8, 4.2):
        pe.add_box(f"WallStrip_{x}", size=(0.03, 0.03, 4.4), location=(x, 3.72, 2.2), mat=cyan_strip, bevel=0.0)

    # Caballete frontal con 2 tarjetas gigantes de Asch (X a la izq, A/B/C a la der) en Y = 2.35
    easel_root = bpy.data.objects.new("AschEasel", None)
    bpy.context.scene.collection.objects.link(easel_root)
    easel_root.location = (0.0, 2.35, 0.0)
    pe.add_box("EaselLegL", size=(0.07, 0.07, 2.15), location=(-0.85, 0.08, 1.05), rotation=(math.radians(-8), 0, 0), mat=wood_mat, parent=easel_root)
    pe.add_box("EaselLegR", size=(0.07, 0.07, 2.15), location=(0.85, 0.08, 1.05), rotation=(math.radians(-8), 0, 0), mat=wood_mat, parent=easel_root)
    pe.add_box("EaselShelf", size=(2.45, 0.14, 0.06), location=(0.0, -0.06, 0.92), mat=wood_mat, parent=easel_root)

    # Tarjeta Izquierda: Linea Estandar X
    pe.add_box("CardLeft", size=(0.76, 0.03, 1.05), location=(-0.62, -0.04, 1.48), mat=card_mat, bevel=0.01, parent=easel_root)
    card_x_bar = pe.add_box("Line_X", size=(0.045, 0.02, 0.56), location=(-0.62, -0.065, 1.28), mat=line_dark, bevel=0.0, parent=easel_root)

    # Tarjeta Derecha: Lineas A (corta), B (igual a X!), C (larga - la mentira!)
    pe.add_box("CardRight", size=(1.12, 0.03, 1.05), location=(0.48, -0.04, 1.48), mat=card_mat, bevel=0.01, parent=easel_root)
    card_a_bar = pe.add_box("Line_A", size=(0.045, 0.02, 0.34), location=(0.14, -0.065, 1.17), mat=line_dark, bevel=0.0, parent=easel_root)
    card_b_bar = pe.add_box("Line_B", size=(0.045, 0.02, 0.56), location=(0.48, -0.065, 1.28), mat=line_glow_cyan, bevel=0.0, parent=easel_root)
    card_c_bar = pe.add_box("Line_C", size=(0.045, 0.02, 0.84), location=(0.82, -0.065, 1.42), mat=line_glow_red, bevel=0.0, parent=easel_root)

    # Mesa semicircular construida con 8 segmentos curvos de madera oscura alrededor de (0, 2.20, 0)
    arc_cx, arc_cy, arc_r_table, arc_r_seat = 0.0, 2.15, 2.35, 2.95
    seats = []
    angles_deg = [-63, -45, -27, -9, 9, 27, 45, 63]
    for idx, deg in enumerate(angles_deg):
        rad = math.radians(deg)
        # Segmento de mesa frente a cada asiento
        tx = arc_cx + arc_r_table * math.sin(rad)
        ty = arc_cy - arc_r_table * math.cos(rad)
        pe.add_box(f"DeskSeg_{idx+1}", size=(0.82, 0.54, 0.06), location=(tx, ty, 0.74), rotation=(0, 0, rad), mat=wood_mat, bevel=0.01)
        pe.add_box(f"DeskLeg_{idx+1}", size=(0.06, 0.06, 0.74), location=(tx, ty, 0.37), mat=chair_mat, bevel=0.0)

        # Silla y personaje
        sx = arc_cx + arc_r_seat * math.sin(rad)
        sy = arc_cy - arc_r_seat * math.cos(rad)
        # Mirando hacia el centro del arco (+Y rotado por rad)
        face_rot = -rad

        pe.add_box(f"ChairSeat_{idx+1}", size=(0.46, 0.44, 0.05), location=(sx, sy, 0.45), rotation=(0, 0, face_rot), mat=chair_mat)
        back_x = sx + 0.22 * math.sin(rad)
        back_y = sy - 0.22 * math.cos(rad)
        pe.add_box(f"ChairBack_{idx+1}", size=(0.46, 0.05, 0.56), location=(back_x, back_y, 0.73), rotation=(0, 0, face_rot), mat=chair_mat)

        is_hero = (idx == 6)  # SILLA #7 = SUJETO REAL!
        role = "subject" if is_hero else "shadow"
        expr = "tense" if is_hero else "neutral"
        accent = pe.PALETTE["amber"] if is_hero else pe.PALETTE["red_alert"]
        ch = pe.create_minimal_character(
            f"Seat_{idx+1}",
            role=role,
            location=(sx, sy, 0.0),
            rotation_z=face_rot,
            pose="seated",
            expression=expr,
            accent_color=accent,
        )
        seats.append({"idx": idx + 1, "deg": deg, "pos": Vector((sx, sy, 0.0)), "face_rot": face_rot, "char": ch})

    # Anillo luminoso ambar sutil bajo la Silla #7 para que el espectador lo identifique al instante
    hero_pos = seats[6]["pos"]
    pe.add_cylinder("Seat7Marker", radius=0.46, depth=0.015, location=(hero_pos.x, hero_pos.y, 0.008), mat=line_glow_amber)

    # Experimentador (Solomon Asch) de pie junto al caballete
    exp_char = pe.create_minimal_character(
        "SolomonAsch",
        role="authority",
        location=(-1.65, 2.05, 0.0),
        rotation_z=math.radians(158),
        pose="clipboard",
        expression="authoritative",
        accent_color=pe.PALETTE["cyan"],
    )

    # Iluminacion Noir equilibrada (4 luces limpias -> render super rapido!)
    pe.add_spot_light("Sw_HeroAmber", location=(hero_pos.x - 0.15, hero_pos.y - 0.15, 3.2), target=(hero_pos.x, hero_pos.y, 1.05), energy=360.0, color=(1.0, 0.74, 0.36), spot_deg=38.0)
    pe.add_spot_light("Sw_EaselSpot", location=(0.0, 0.55, 3.4), target=(0.0, 2.35, 1.45), energy=360.0, color=(0.94, 0.96, 1.0), spot_deg=66.0)
    pe.add_area_light("Sw_ConfedRedRim", location=(-3.4, -1.8, 2.4), target=(-0.6, 0.0, 1.1), energy=260.0, color=(0.95, 0.22, 0.24), size=2.4)
    pe.add_area_light("Sw_CoolFill", location=(3.6, 2.2, 2.8), target=(0.2, 0.3, 1.1), energy=180.0, color=(0.24, 0.68, 1.0), size=2.6)

    return {
        "scene": scene,
        "seats": seats,
        "hero": seats[6],
        "exp": exp_char,
        "card_b": card_b_bar,
        "card_c": card_c_bar,
        "card_x": card_x_bar,
        "mat_b": line_glow_cyan,
        "mat_c": line_glow_red,
    }


def animate_swarthmore_turn(rig, n_frames, mode="stare_at_hero"):
    for s in rig["seats"]:
        clear_anim(s["char"]["head"])
        clear_anim(s["char"]["torso"])
        s["char"]["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
        s["char"]["torso"].rotation_euler = Euler((0, 0, 0), "XYZ")

    hero = rig["hero"]["char"]
    if mode == "stare_at_hero":
        # Los 6 complices (1..6) y el #8 giran lentamente la cabeza hacia la Silla #7!
        for i in range(6):
            hd = rig["seats"][i]["char"]["head"]
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=1)
            turn_f = int(n_frames * (0.12 + i * 0.08))
            hd.rotation_euler = Euler((0, 0, math.radians(-28 - i * 4)), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=min(n_frames - 2, turn_f + 16))
        hd8 = rig["seats"][7]["char"]["head"]
        hd8.rotation_euler = Euler((0, 0, 0), "XYZ")
        hd8.keyframe_insert(data_path="rotation_euler", frame=1)
        hd8.rotation_euler = Euler((0, 0, math.radians(34)), "XYZ")
        hd8.keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.55))
        # Heroe duda y mira de izquierda a derecha
        hero["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(14)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        hero["head"].rotation_euler = Euler((math.radians(10), 0, math.radians(-18)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.52))
        hero["head"].rotation_euler = Euler((math.radians(14), 0, math.radians(6)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    elif mode == "cascade_nod":
        # Asentimiento en domino 1 -> 2 -> 3 -> 4 -> 5 -> 6!
        for i in range(6):
            hd = rig["seats"][i]["char"]["head"]
            f0 = max(1, int(n_frames * (i * 0.13)))
            f1 = min(n_frames - 2, f0 + 10)
            f2 = min(n_frames, f1 + 10)
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=f0)
            hd.rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=f1)
            hd.rotation_euler = Euler((0, 0, 0), "XYZ")
            hd.keyframe_insert(data_path="rotation_euler", frame=f2)
    elif mode == "hero_lean_squint":
        hero["torso"].rotation_euler = Euler((0, 0, 0), "XYZ")
        hero["torso"].keyframe_insert(data_path="rotation_euler", frame=1)
        hero["torso"].rotation_euler = Euler((math.radians(14), 0, 0), "XYZ")
        hero["torso"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.45))
        hero["torso"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
        hero["torso"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        hero["head"].rotation_euler = Euler((0, 0, math.radians(-12)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        hero["head"].rotation_euler = Euler((math.radians(-6), 0, math.radians(16)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    else:
        # Calma sutil
        hero["head"].rotation_euler = Euler((0, 0, math.radians(-4)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        hero["head"].rotation_euler = Euler((0, 0, math.radians(4)), "XYZ")
        hero["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)


def render_swarthmore_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -3.5, 2.0), target=(0, 0.5, 1.1), lens=35.0, dof_fstop=3.2)
    scene.camera = cam
    hp = rig["hero"]["pos"]

    # Planos variados sin repeticion para cada shot asignado a Swarthmore
    presets = {
        "03_hook_sala_1951": (("calm",), (-2.4, -3.3, 2.15), (2.0, -3.1, 1.85), (0.0, 0.85, 1.15), (0.3, 0.85, 1.15), 32.0, 34.0),
        "04_hook_siete_extranos": (("stare_at_hero",), (-0.4, 1.75, 1.48), (1.3, 1.45, 1.38), (-0.6, -0.3, 1.12), (hp.x, hp.y, 1.18), 34.0, 38.0),
        "07_hook_promesa": (("stare_at_hero",), (0.0, -3.85, 2.85), (0.0, -2.95, 2.10), (0.0, 0.65, 1.10), (0.0, 1.10, 1.25), 30.0, 34.0),
        "08_c1_contexto_asch": (("calm",), (-0.3, -0.2, 1.55), (-0.8, 0.6, 1.48), (-1.65, 2.05, 1.38), (-1.65, 2.05, 1.42), 42.0, 48.0),
        "12_c1_la_invitacion": (("calm",), (3.6, -2.2, 1.95), (2.2, -3.0, 1.75), (0.2, 0.5, 1.05), (0.0, 0.7, 1.10), 32.0, 34.0),
        "13_c1_siete_actores": (("cascade_nod",), (-2.6, 1.4, 1.45), (0.8, 1.55, 1.42), (-1.2, -0.35, 1.12), (0.6, -0.55, 1.12), 36.0, 38.0),
        "14_c1_silla_numero_siete": (("hero_lean_squint",), (0.35, 1.95, 1.62), (0.95, 1.55, 1.52), (hp.x, hp.y, 1.42), (hp.x, hp.y, 1.45), 32.0, 38.0),
        "15_c1_por_que_silla_7": (("cascade_nod",), (0.2, -0.8, 4.95), (0.6, -0.3, 4.25), (0.2, 0.35, 0.80), (0.8, 0.15, 0.85), 30.0, 34.0),
        "16_c1_ensayo_uno_calma": (("calm",), (2.55, -0.55, 1.58), (2.15, -0.35, 1.52), (0.0, 2.35, 1.38), (0.15, 2.35, 1.42), 36.0, 40.0),
        "17_c1_ensayo_dos_confianza": (("calm",), (0.55, 1.85, 1.54), (1.25, 1.65, 1.52), (hp.x, hp.y, 1.42), (hp.x, hp.y, 1.44), 34.0, 38.0),
        "18_c1_ensayo_tres_trampa": (("cascade_nod",), (-1.45, 1.15, 1.38), (-0.85, 0.85, 1.34), (0.48, 2.35, 1.42), (0.68, 2.35, 1.45), 38.0, 48.0),
        "19_c1_efecto_domino_voces": (("cascade_nod",), (-2.15, 1.45, 1.35), (0.65, 1.45, 1.35), (-1.8, -0.1, 1.18), (0.9, -0.5, 1.18), 40.0, 42.0),
        "20_c1_cinco_y_seis": (("cascade_nod",), (0.15, 1.35, 1.30), (1.25, 1.25, 1.28), (0.55, -0.65, 1.18), (1.35, -0.45, 1.18), 44.0, 48.0),
        "21_c1_silencio_silla_7": (("stare_at_hero",), (0.45, 1.85, 1.52), (1.15, 1.45, 1.48), (hp.x, hp.y, 1.44), (hp.x, hp.y, 1.46), 34.0, 40.0),
        "22_c1_pregunta_espectador": (("stare_at_hero",), (1.05, 1.55, 1.48), (1.45, 1.28, 1.50), (hp.x, hp.y, 1.45), (hp.x, hp.y, 1.48), 36.0, 44.0),
        "23_c2_reacciones_fisicas": (("hero_lean_squint",), (0.55, 1.78, 1.58), (1.15, 1.48, 1.48), (hp.x, hp.y, 1.42), (hp.x, hp.y, 1.46), 34.0, 40.0),
        "24_c2_sudor_y_duda": (("hero_lean_squint",), (2.75, -0.55, 1.55), (2.45, -0.35, 1.45), (0.35, 2.25, 1.42), (0.48, 2.35, 1.42), 38.0, 46.0),
        "31_c2_costo_de_resistir": (("stare_at_hero",), (0.15, 2.05, 1.66), (0.95, 1.65, 1.52), (hp.x - 0.15, hp.y, 1.42), (hp.x, hp.y, 1.46), 32.0, 38.0),
        "50_c3_entrevista_post": (("calm",), (-0.25, 0.35, 1.42), (-0.75, 0.95, 1.38), (-1.65, 2.05, 1.38), (-1.65, 2.05, 1.44), 42.0, 50.0),
        "53_c4_normativa": (("stare_at_hero",), (-0.85, 1.55, 1.35), (0.85, 1.35, 1.30), (hp.x, hp.y, 1.20), (hp.x, hp.y, 1.22), 36.0, 42.0),
        "75_c5_pregunta_de_milgram": (("stare_at_hero",), (-2.8, -2.6, 2.2), (1.6, -2.9, 1.8), (0.0, 1.2, 1.25), (0.2, 1.8, 1.35), 34.0, 38.0),
        "91_c6_sintesis_espejo": (("calm",), (2.4, -3.1, 2.15), (-1.8, -3.2, 2.35), (0.4, 0.6, 1.15), (0.0, 0.8, 1.20), 32.0, 34.0),
        "92_c6_pregunta_debate": (("calm",), (0.55, 1.85, 1.55), (1.25, 1.52, 1.50), (hp.x, hp.y, 1.44), (hp.x, hp.y, 1.46), 34.0, 40.0),
    }

    p = presets[shot_id]
    animate_swarthmore_turn(rig, n_frames, mode=p[0][0])
    set_cam_move(cam, tgt, 1, n_frames, p[1], p[2], p[3], p[4], p[5], p[6])
    render_clip(scene, shot_id, n_frames)


def render_thumbnail_l02(rig):
    scene = rig["scene"]
    configure_fast_eevee_16x9(scene, samples=24, width=1920, height=1080)
    scene.render.image_settings.file_format = "PNG"
    animate_swarthmore_turn(rig, 30, mode="stare_at_hero")
    scene.frame_set(28)

    # Girar ligeramente el rostro del Heroe hacia la camara frontal-derecha para mirada tensa de alto CTR!
    rig["hero"]["char"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(-22)), "XYZ")

    # Encuadre epico 16:9: Heroe Silla #7 iluminado en mitad derecha mirando de frente/3/4,
    # complices rojos detras mirandolo fijamente, y espacio oscuro limpio a la izquierda para "75% NEGO SUS PROPIOS OJOS"!
    cam, tgt = pe.create_camera(
        "Cam_Thumb_L02",
        location=(2.85, 1.85, 1.42),
        target=(2.35, -0.35, 1.22),
        lens=32.0,
        dof_fstop=2.8,
    )
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "thumb_raw_16x9.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[THUMB HD] thumb_raw_16x9.png (1920x1080) -> {time.time()-t0:.2f}s", flush=True)
    # Restaurar FFMPEG fast preset por si siguen clips
    configure_fast_eevee_16x9(scene)


# ==============================================================================
# ESCENARIO B: GALERIA MONUMENTAL DE LAS LINEAS (X vs A, B, C)
# ==============================================================================
def build_stage_line_gallery():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_LnFloor", (0.014, 0.020, 0.036, 1.0), roughness=0.18, specular=0.78)
    plinth_mat = pe.make_pbr_material("Mat_LnPlinth", (0.045, 0.060, 0.092, 1.0), roughness=0.25, metallic=0.80)
    grid_em = pe.make_emissive_material("Mat_LnGrid", pe.PALETTE["cyan"], strength=2.2)
    white_bar = pe.make_pbr_material("Mat_LnX", (0.95, 0.97, 1.0, 1.0), roughness=0.18, emission_color=(0.95, 0.97, 1.0, 1.0), emission_strength=3.2)
    dim_bar = pe.make_pbr_material("Mat_LnA", (0.35, 0.44, 0.56, 1.0), roughness=0.24, emission_color=(0.30, 0.45, 0.65, 1.0), emission_strength=1.4)
    cyan_bar = pe.make_pbr_material("Mat_LnB", pe.PALETTE["cyan"], roughness=0.18, emission_color=pe.PALETTE["cyan"], emission_strength=4.5)
    red_bar = pe.make_pbr_material("Mat_LnC", pe.PALETTE["red_alert"], roughness=0.18, emission_color=pe.PALETTE["red_alert"], emission_strength=4.8)
    laser_mat = pe.make_emissive_material("Mat_LnLaser", pe.PALETTE["amber"], strength=8.5)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-5, 6):
        pe.add_box(f"GX_{g}", size=(12.0, 0.012, 0.005), location=(0, g * 0.9, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 12.0, 0.005), location=(g * 0.9, 0, 0.004), mat=grid_em, bevel=0.0)

    # Pedestal Izquierdo (X) y Derecho (A, B, C)
    pe.add_box("PlinthL", size=(1.35, 1.1, 0.16), location=(-2.05, 0, 0.08), mat=plinth_mat, bevel=0.02)
    pe.add_box("PlinthR", size=(3.45, 1.1, 0.16), location=(1.15, 0, 0.08), mat=plinth_mat, bevel=0.02)

    def make_bar(name, x, mat):
        piv = bpy.data.objects.new(f"Piv_{name}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.16)
        pe.add_box(name, size=(0.24, 0.24, 1.0), location=(0, 0, 0.5), mat=mat, bevel=0.015, parent=piv)
        return piv

    bar_x = make_bar("Monolith_X", -2.05, white_bar)
    bar_a = make_bar("Monolith_A", 0.05, dim_bar)
    bar_b = make_bar("Monolith_B", 1.15, cyan_bar)
    bar_c = make_bar("Monolith_C", 2.25, red_bar)

    # Haz laser horizontal de calibracion montado en pivote para escalar limpio en X sin engrosar Y/Z!
    laser_piv = bpy.data.objects.new("Piv_CalibLaser", None)
    bpy.context.scene.collection.objects.link(laser_piv)
    laser_piv.location = (0.1, -0.22, 2.01)
    pe.add_box("CalibLaserMesh", size=(5.6, 0.025, 0.025), location=(0.0, 0.0, 0.0), mat=laser_mat, bevel=0.0, parent=laser_piv)

    # Figura observadora minuscula frente a los monolitos para escala dramatica
    obs = pe.create_minimal_character("LineObserver", role="subject", location=(-0.45, -2.35, 0.0), rotation_z=0.0, pose="standing", expression="neutral")

    pe.add_spot_light("Ln_Key", location=(-1.2, -4.5, 5.2), target=(0.2, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=60.0)
    pe.add_area_light("Ln_RimCyan", location=(1.2, 2.2, 2.8), target=(1.15, 0, 1.4), energy=260.0, color=(0.14, 0.72, 1.0), size=2.2)
    pe.add_area_light("Ln_RimRed", location=(3.4, 2.0, 2.8), target=(2.25, 0, 1.8), energy=280.0, color=(1.0, 0.16, 0.16), size=2.0)

    return {"scene": scene, "x": bar_x, "a": bar_a, "b": bar_b, "c": bar_c, "laser": laser_piv, "obs": obs}


def render_lines_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for k in ("x", "a", "b", "c", "laser"):
        clear_anim(rig[k])
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.8, 1.8), target=(0, 0, 1.4), lens=34.0, dof_fstop=3.2)
    scene.camera = cam

    # Alturas estandar: X=1.85, A=1.08, B=1.85 (exacta!), C=2.72 (obviamente falsa!)
    rig["x"].scale = (1, 1, 1.85)
    rig["a"].scale = (1, 1, 1.08)
    rig["b"].scale = (1, 1, 1.85)
    rig["c"].scale = (1, 1, 2.72)
    rig["laser"].scale = (1, 1, 1)
    rig["laser"].location = Vector((0.1, -0.22, 2.01))
    rig["obs"]["root"].scale = (1, 1, 1)

    if shot_id == "01_hook_tres_lineas":
        # Monolitos emergen desde el suelo con impacto cinematografico!
        for obj, h in ((rig["x"], 1.85), (rig["a"], 1.08), (rig["b"], 1.85), (rig["c"], 2.72)):
            obj.scale = (1, 1, 0.05)
            obj.keyframe_insert(data_path="scale", frame=1)
            obj.scale = (1, 1, h)
            obj.keyframe_insert(data_path="scale", frame=int(n_frames * 0.45))
        rig["laser"].scale = (0.001, 1, 1)
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -6.2, 1.55), (1.4, -5.6, 1.95), (0.1, 0, 1.35), (0.2, 0, 1.48), 32.0, 35.0)
    elif shot_id == "02_hook_respuesta_obvia":
        # El laser ambar barre desde X hasta B demostrando igualdad exacta!
        rig["laser"].scale = (0.01, 1, 1)
        rig["laser"].keyframe_insert(data_path="scale", frame=1)
        rig["laser"].scale = (1.0, 1, 1)
        rig["laser"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))
        set_cam_move(cam, tgt, 1, n_frames, (-0.8, -5.5, 2.15), (0.8, -4.8, 1.95), (-0.3, 0, 1.65), (0.4, 0, 1.85), 34.0, 38.0)
    elif shot_id == "09_c1_hipotesis_original":
        set_cam_move(cam, tgt, 1, n_frames, (2.2, -5.6, 1.45), (-1.4, -5.4, 1.75), (0.1, 0, 1.35), (-0.2, 0, 1.45), 34.0, 36.0)
    elif shot_id == "10_c1_critica_sherif":
        rig["laser"].scale = (0.001, 1, 1)
        set_cam_move(cam, tgt, 1, n_frames, (-2.8, -4.4, 2.65), (-0.6, -5.8, 1.45), (0.0, 0, 1.45), (0.4, 0, 1.35), 36.0, 34.0)
    elif shot_id == "11_c1_diseno_brutal":
        rig["laser"].location = Vector((0.1, -0.22, 0.35))
        rig["laser"].keyframe_insert(data_path="location", frame=1)
        rig["laser"].location = Vector((0.1, -0.22, 2.01))
        rig["laser"].keyframe_insert(data_path="location", frame=int(n_frames * 0.7))
        set_cam_move(cam, tgt, 1, n_frames, (0.0, -6.4, 1.65), (0.0, -5.3, 1.85), (0.1, 0, 1.45), (0.1, 0, 1.55), 32.0, 36.0)
    elif shot_id == "26_c2_doce_ensayos_criticos":
        # Pulso de la barra roja C frente a la observadora
        rig["c"].scale = (1, 1, 2.45)
        rig["c"].keyframe_insert(data_path="scale", frame=1)
        rig["c"].scale = (1, 1, 2.90)
        rig["c"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.5))
        rig["c"].scale = (1, 1, 2.72)
        rig["c"].keyframe_insert(data_path="scale", frame=n_frames)
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -4.6, 1.15), (2.4, -4.4, 1.85), (0.8, 0, 1.50), (1.4, 0, 1.75), 35.0, 38.0)
    elif shot_id == "54_c4_informativa":
        # Camara dubitativa inclinandose alrededor de B vs C
        set_cam_move(cam, tgt, 1, n_frames, (0.3, -4.6, 1.25), (2.6, -4.2, 2.25), (1.2, 0, 1.55), (1.7, 0, 1.85), 38.0, 44.0)
    elif shot_id == "90_c6_sintesis_visual":
        rig["laser"].scale = (0.001, 1, 1)
        set_cam_move(cam, tgt, 1, n_frames, (0.2, -5.2, 1.35), (0.2, -7.2, 2.45), (0.0, 0, 1.45), (0.0, 0, 1.45), 36.0, 32.0)
    elif shot_id == "96_c6_cierre_final":
        # Gran retroceso epico dejando al observador firme frente a la verdad iluminada (X y B)
        set_cam_move(cam, tgt, 1, n_frames, (-0.45, -4.2, 1.35), (0.0, -7.4, 2.15), (0.2, 0, 1.45), (0.1, 0, 1.50), 38.0, 32.0)
    else:
        set_cam_move(cam, tgt, 1, n_frames, (-1.5, -5.8, 1.6), (1.5, -5.8, 1.8), (0.1, 0, 1.4), (0.1, 0, 1.4), 34.0, 34.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ESCENARIO C: LABORATORIO DE DATOS 3D (BARRAS ESTADISTICAS & CURVA 1->15)
# ==============================================================================
def build_stage_data_monolith():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_DtFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    plinth_mat = pe.make_pbr_material("Mat_DtPlinth", (0.048, 0.062, 0.095, 1.0), roughness=0.25, metallic=0.78)
    grid_em = pe.make_emissive_material("Mat_DtGrid", pe.PALETTE["cyan"], strength=2.0)
    amber_line = pe.make_emissive_material("Mat_DtRef", pe.PALETTE["amber"], strength=4.2)

    mat_cyan = pe.make_pbr_material("Mat_DtCyan", pe.PALETTE["cyan"], roughness=0.20, emission_color=pe.PALETTE["cyan"], emission_strength=3.8)
    mat_amber = pe.make_pbr_material("Mat_DtAmber", pe.PALETTE["amber"], roughness=0.20, emission_color=pe.PALETTE["amber"], emission_strength=4.0)
    mat_red = pe.make_pbr_material("Mat_DtRed", pe.PALETTE["red_alert"], roughness=0.20, emission_color=pe.PALETTE["red_alert"], emission_strength=4.5)
    mat_em = pe.make_pbr_material("Mat_DtEmerald", pe.PALETTE["emerald"], roughness=0.20, emission_color=pe.PALETTE["emerald"], emission_strength=4.2)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-5, 6):
        pe.add_box(f"GX_{g}", size=(12.0, 0.012, 0.005), location=(0, g * 0.9, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 12.0, 0.005), location=(g * 0.9, 0, 0.004), mat=grid_em, bevel=0.0)

    pe.add_box("Plinth", size=(6.4, 1.6, 0.16), location=(0, 0, 0.08), mat=plinth_mat, bevel=0.02)
    for lv in (0.7, 1.4, 2.1, 2.8):
        pe.add_box(f"RefRail_{lv}", size=(6.2, 0.016, 0.016), location=(0, 0.72, 0.16 + lv), mat=amber_line, bevel=0.0)

    # 6 barras animables (x = -2.25, -1.35, -0.45, +0.45, +1.35, +2.25)
    bars = []
    bar_xs = [-2.25, -1.35, -0.45, 0.45, 1.35, 2.25]
    default_mats = [mat_cyan, mat_amber, mat_red, mat_red, mat_red, mat_em]
    for i, (x, m) in enumerate(zip(bar_xs, default_mats)):
        piv = bpy.data.objects.new(f"Piv_Bar_{i}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (x, 0, 0.16)
        mesh_obj = pe.add_box(f"DataBar_{i}", size=(0.56, 0.56, 1.0), location=(0, 0, 0.5), mat=m, bevel=0.02, parent=piv)
        bars.append({"piv": piv, "mesh": mesh_obj})

    pe.add_spot_light("Dt_Key", location=(-1.5, -4.8, 5.2), target=(0, 0, 1.5), energy=360.0, color=(0.95, 0.90, 0.80), spot_deg=62.0)
    pe.add_area_light("Dt_RimRed", location=(-3.4, 2.0, 2.8), target=(-0.6, 0, 1.6), energy=260.0, color=(1.0, 0.18, 0.18), size=2.4)
    pe.add_area_light("Dt_RimCyan", location=(3.4, 2.0, 2.8), target=(0.8, 0, 1.4), energy=260.0, color=(0.12, 0.76, 1.0), size=2.4)

    return {"scene": scene, "bars": bars, "mats": {"cyan": mat_cyan, "amber": mat_amber, "red": mat_red, "emerald": mat_em}}


def set_bar_spec(rig, idx, h1, h2, mat_key, n_frames, rise_pct=0.55):
    b = rig["bars"][idx]
    clear_anim(b["piv"])
    b["mesh"].data.materials.clear()
    b["mesh"].data.materials.append(rig["mats"][mat_key])
    b["piv"].scale = (1.0, 1.0, max(0.001, h1))
    b["piv"].keyframe_insert(data_path="scale", frame=1)
    b["piv"].scale = (1.0, 1.0, max(0.001, h2))
    b["piv"].keyframe_insert(data_path="scale", frame=int(n_frames * rise_pct))
    b["piv"].scale = (1.0, 1.0, max(0.001, h2))
    b["piv"].keyframe_insert(data_path="scale", frame=n_frames)


def render_data_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -6.2, 2.0), target=(0, 0, 1.4), lens=34.0, dof_fstop=3.2)
    scene.camera = cam

    # Por defecto ocultar las 6 barras salvo las usadas
    for i in range(6):
        set_bar_spec(rig, i, 0.001, 0.001, "cyan", n_frames)

    if shot_id == "05_hook_75_por_ciento":
        set_bar_spec(rig, 1, 0.08, 0.08, "cyan", n_frames)     # <1% control
        set_bar_spec(rig, 3, 0.10, 2.95, "red", n_frames, 0.5) # 75% cedio!
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -5.6, 1.55), (1.2, -5.2, 2.25), (-0.4, 0, 1.4), (0.2, 0, 1.75), 34.0, 36.0)
    elif shot_id == "25_c2_grupo_control":
        set_bar_spec(rig, 1, 0.06, 0.08, "cyan", n_frames)
        set_bar_spec(rig, 4, 0.05, 2.95, "emerald", n_frames, 0.55) # 99.3% acierto!
        set_cam_move(cam, tgt, 1, n_frames, (-2.0, -5.8, 1.85), (1.5, -5.4, 1.65), (0.2, 0, 1.4), (0.4, 0, 1.55), 34.0, 36.0)
    elif shot_id == "27_c2_cifra_37_pct":
        set_bar_spec(rig, 1, 0.08, 0.08, "cyan", n_frames)
        set_bar_spec(rig, 3, 0.08, 1.95, "amber", n_frames, 0.52) # 36.8%
        set_cam_move(cam, tgt, 1, n_frames, (-1.2, -5.4, 1.75), (1.8, -5.2, 1.35), (0.0, 0, 1.15), (0.3, 0, 1.25), 35.0, 38.0)
    elif shot_id == "28_c2_cifra_75_pct":
        set_bar_spec(rig, 1, 0.08, 0.08, "cyan", n_frames)
        set_bar_spec(rig, 2, 1.95, 1.95, "amber", n_frames)
        set_bar_spec(rig, 4, 0.12, 3.05, "red", n_frames, 0.50) # 75%!
        set_cam_move(cam, tgt, 1, n_frames, (1.8, -5.8, 1.35), (-1.4, -5.6, 2.35), (0.2, 0, 1.55), (0.4, 0, 1.85), 34.0, 36.0)
    elif shot_id in ("32_c2_sorpresa_de_asch", "34_c2_pregunta_mecanica", "36_c2_transicion_c3"):
        vals = [(0.08, "cyan"), (0.35, "cyan"), (1.10, "amber"), (2.15, "red"), (2.35, "red"), (2.95, "red")]
        for i, (h, m) in enumerate(vals):
            set_bar_spec(rig, i, h * 0.4, h, m, n_frames, 0.6)
        set_cam_move(cam, tgt, 1, n_frames, (-2.8, -6.2, 2.25), (2.6, -5.8, 1.65), (0.0, 0, 1.45), (0.0, 0, 1.55), 32.0, 34.0)
    elif shot_id == "37_c3_pregunta_tamano":
        for i in range(6):
            set_bar_spec(rig, i, 0.12, 0.45 + i * 0.35, "amber", n_frames, 0.65)
        set_cam_move(cam, tgt, 1, n_frames, (-3.0, -6.5, 1.85), (2.8, -6.2, 2.35), (0.0, 0, 1.35), (0.0, 0, 1.45), 32.0, 34.0)
    elif shot_id == "38_c3_un_complice":
        set_bar_spec(rig, 0, 0.05, 0.24, "cyan", n_frames, 0.5) # 1 complice = 3%
        set_cam_move(cam, tgt, 1, n_frames, (-3.2, -4.4, 1.35), (-1.4, -4.2, 1.15), (-2.25, 0, 0.55), (-2.25, 0, 0.45), 38.0, 42.0)
    elif shot_id == "39_c3_dos_complices":
        set_bar_spec(rig, 0, 0.24, 0.24, "cyan", n_frames)
        set_bar_spec(rig, 1, 0.08, 0.92, "amber", n_frames, 0.5) # 2 complices = 13%
        set_cam_move(cam, tgt, 1, n_frames, (-2.4, -4.8, 1.45), (-0.4, -4.6, 1.25), (-1.8, 0, 0.75), (-1.35, 0, 0.85), 36.0, 40.0)
    elif shot_id == "40_c3_tres_numero_magico":
        set_bar_spec(rig, 0, 0.24, 0.24, "cyan", n_frames)
        set_bar_spec(rig, 1, 0.92, 0.92, "amber", n_frames)
        set_bar_spec(rig, 2, 0.12, 2.48, "red", n_frames, 0.45) # 3 complices = 32% EXPLOSION!
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -5.4, 1.25), (0.8, -5.0, 2.15), (-1.0, 0, 1.20), (-0.45, 0, 1.65), 35.0, 38.0)
    elif shot_id == "41_c3_meseta_15":
        # Curva completa 1, 2, 3, 4, 7, 15 -> meseta!
        set_bar_spec(rig, 0, 0.24, 0.24, "cyan", n_frames)
        set_bar_spec(rig, 1, 0.92, 0.92, "amber", n_frames)
        set_bar_spec(rig, 2, 2.48, 2.48, "red", n_frames)
        set_bar_spec(rig, 3, 0.15, 2.66, "red", n_frames, 0.35)
        set_bar_spec(rig, 4, 0.15, 2.82, "red", n_frames, 0.55)
        set_bar_spec(rig, 5, 0.15, 2.74, "red", n_frames, 0.72)
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -6.8, 2.15), (2.4, -6.6, 2.05), (0.0, 0, 1.55), (0.4, 0, 1.65), 32.0, 34.0)
    elif shot_id == "44_c3_desplome_5_5":
        # Barra izquierda fija 37% (2.82m), barra derecha SE DESPLOMA hasta 5.5% (0.42m esmeralda)!
        set_bar_spec(rig, 1, 2.82, 2.82, "red", n_frames)
        set_bar_spec(rig, 4, 2.82, 0.42, "emerald", n_frames, 0.52)
        set_cam_move(cam, tgt, 1, n_frames, (-1.6, -5.8, 2.25), (1.8, -5.4, 1.25), (0.0, 0, 1.65), (0.6, 0, 1.05), 34.0, 36.0)
    elif shot_id == "49_c3_caida_en_papel":
        set_bar_spec(rig, 1, 2.82, 2.82, "red", n_frames)
        set_bar_spec(rig, 4, 2.82, 0.94, "emerald", n_frames, 0.55) # -66%!
        set_cam_move(cam, tgt, 1, n_frames, (1.8, -5.8, 2.15), (-1.4, -5.4, 1.45), (0.0, 0, 1.55), (0.0, 0, 1.25), 34.0, 36.0)
    elif shot_id == "78_c5_replicacion_moderna":
        # 6 barras de paises (metaanalisis 17 paises)
        for i, h in enumerate((2.4, 1.9, 2.7, 2.1, 2.5, 2.2)):
            set_bar_spec(rig, i, 0.15, h, "amber" if i % 2 == 0 else "cyan", n_frames, 0.55)
        set_cam_move(cam, tgt, 1, n_frames, (-2.6, -6.5, 2.15), (2.6, -6.3, 1.85), (0.0, 0, 1.45), (0.0, 0, 1.50), 32.0, 34.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ESCENARIO D: EL CIRCULO DE LA UNANIMIDAD Y EL ALIADO SOLITARIO
# ==============================================================================
def build_stage_ally_circle():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_AlFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.22, specular=0.72)
    ring_red = pe.make_emissive_material("Mat_AlRingRed", pe.PALETTE["red_alert"], strength=6.5)
    ring_em = pe.make_emissive_material("Mat_AlRingEm", pe.PALETTE["emerald"], strength=7.0)
    shield_mat = pe.make_pbr_material("Mat_AlShield", (0.14, 0.72, 1.0, 1.0), roughness=0.12, emission_color=pe.PALETTE["cyan"], emission_strength=2.2)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo luminoso en el suelo (rojo de presion / esmeralda al romperse)
    bpy.ops.mesh.primitive_torus_add(major_radius=2.25, minor_radius=0.035, major_segments=64, minor_segments=12, location=(0, 0, 0.04))
    ring = bpy.context.active_object
    ring.name = "UnanimityRing"
    bpy.ops.object.shade_smooth()
    ring.data.materials.append(ring_red)

    # Heroe en el centro
    hero = pe.create_minimal_character("CenterHero", role="subject", location=(0, 0, 0), rotation_z=math.radians(180), pose="standing", expression="tense", accent_color=pe.PALETTE["amber"])

    # 7 figuras en circulo alrededor (R = 2.25) mirando hacia el centro!
    circle_chars = []
    for i in range(7):
        ang = math.radians(i * (360.0 / 7.0) - 90.0)
        x = 2.25 * math.cos(ang)
        y = 2.25 * math.sin(ang)
        # Mirar al centro (0,0)
        rot_z = math.atan2(-x, y)
        is_ally_slot = (i == 1)
        ch = pe.create_minimal_character(
            f"RingChar_{i}",
            role="highlighted" if is_ally_slot else "shadow",
            location=(x, y, 0),
            rotation_z=rot_z,
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["emerald"] if is_ally_slot else pe.PALETTE["red_alert"],
        )
        circle_chars.append({"char": ch, "base_loc": Vector((x, y, 0)), "ang": ang})

    # Escudo/atril de respuesta privada (oculto por defecto, visible en Shot 48)
    priv_shield = pe.add_box("PrivateDesk", size=(0.95, 0.06, 0.72), location=(0, -0.78, 1.02), rotation=(math.radians(18), 0, 0), mat=shield_mat, bevel=0.02)

    pe.add_spot_light("Al_CenterSpot", location=(0, -0.5, 4.4), target=(0, 0, 1.1), energy=420.0, color=(1.0, 0.80, 0.45), spot_deg=38.0)
    pe.add_area_light("Al_RedRim", location=(-3.6, -2.2, 2.8), target=(0, 0, 1.2), energy=280.0, color=(1.0, 0.16, 0.18), size=2.6)
    pe.add_area_light("Al_CoolRim", location=(3.6, 2.2, 2.8), target=(0, 0, 1.2), energy=260.0, color=(0.14, 0.85, 0.62), size=2.6)

    return {
        "scene": scene,
        "hero": hero,
        "ring": ring,
        "ring_red": ring_red,
        "ring_em": ring_em,
        "chars": circle_chars,
        "ally": circle_chars[1],
        "shield": priv_shield,
    }


def render_ally_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["ally"]["char"]["root"])
    clear_anim(rig["shield"])
    rig["ally"]["char"]["root"].location = rig["ally"]["base_loc"].copy()
    rig["shield"].scale = (0.001, 0.001, 0.001)
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["ring_red"])

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -5.6, 2.2), target=(0, 0, 1.1), lens=34.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id in ("29_c2_extremos_conformistas", "33_c2_sin_autoridad", "35_c2_rehook_variaciones", "42_c3_leccion_tres", "62_c4_origen_evolutivo", "63_c4_destierro_muerte"):
        # Unanimidad opresiva alrededor del heroe (variando alturas y orbitas!)
        moves = {
            "29_c2_extremos_conformistas": ((-3.6, -4.4, 2.35), (2.4, -4.8, 1.55), (0, 0, 1.1), (0, 0, 1.15), 34.0, 38.0),
            "33_c2_sin_autoridad": ((0.0, -5.2, 4.6), (2.2, -4.2, 2.2), (0, 0, 0.9), (0, 0, 1.15), 32.0, 36.0),
            "35_c2_rehook_variaciones": ((3.8, -4.2, 2.1), (-2.6, -4.8, 1.8), (0, 0, 1.1), (0, 0, 1.2), 34.0, 36.0),
            "42_c3_leccion_tres": ((-2.4, -4.5, 1.35), (1.8, -4.2, 1.65), (0, 0, 1.15), (0, 0, 1.25), 36.0, 40.0),
            "62_c4_origen_evolutivo": ((0.0, -6.2, 3.85), (0.0, -4.8, 1.65), (0, 0, 1.0), (0, 0, 1.18), 30.0, 36.0),
            "63_c4_destierro_muerte": ((2.6, -4.8, 1.45), (-2.8, -4.6, 2.65), (0, 0, 1.1), (0, 0, 1.1), 34.0, 32.0),
        }
        m = moves[shot_id]
        set_cam_move(cam, tgt, 1, n_frames, m[0], m[1], m[2], m[3], m[4], m[5])
    elif shot_id in ("30_c2_el_25_independiente",):
        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["ring_em"])
        set_cam_move(cam, tgt, 1, n_frames, (-1.2, -3.6, 1.15), (1.2, -3.2, 1.45), (0, 0, 1.20), (0, 0, 1.28), 40.0, 46.0)
    elif shot_id in ("43_c3_experimento_aliado", "45_c3_aliado_equivocado", "46_c3_unanimidad_clave", "86_c6_regla_3_titulo", "88_c6_regla_3_liberar_otros"):
        # El aliado esmeralda da un paso hacia el centro rompiendo la unanimidad!
        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["ring_em"])
        ally_root = rig["ally"]["char"]["root"]
        base = rig["ally"]["base_loc"]
        inner = base * 0.42
        ally_root.location = base
        ally_root.keyframe_insert(data_path="location", frame=1)
        ally_root.location = inner
        ally_root.keyframe_insert(data_path="location", frame=int(n_frames * 0.55))
        if shot_id in ("43_c3_experimento_aliado", "86_c6_regla_3_titulo"):
            set_cam_move(cam, tgt, 1, n_frames, (3.2, -4.4, 2.05), (0.6, -4.2, 1.45), (0.6, 0, 1.15), (0.3, 0, 1.20), 34.0, 38.0)
        else:
            set_cam_move(cam, tgt, 1, n_frames, (-2.4, -4.6, 1.65), (2.2, -4.4, 2.25), (0.4, 0, 1.15), (0.2, 0, 1.20), 34.0, 36.0)
    elif shot_id == "47_c3_aliado_se_va":
        # El aliado se aleja hacia la oscuridad y el anillo rojo vuelve!
        ally_root = rig["ally"]["char"]["root"]
        base = rig["ally"]["base_loc"]
        ally_root.location = base * 0.45
        ally_root.keyframe_insert(data_path="location", frame=1)
        ally_root.location = base * 1.95
        ally_root.keyframe_insert(data_path="location", frame=n_frames)
        set_cam_move(cam, tgt, 1, n_frames, (1.8, -4.6, 1.65), (-1.4, -5.2, 2.15), (0.6, 0, 1.15), (0.0, 0, 1.15), 34.0, 36.0)
    elif shot_id == "48_c3_respuesta_privada":
        # Escudo privado luminoso se eleva frente al Heroe protegiendo su veredicto!
        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["ring_em"])
        rig["shield"].scale = (0.01, 0.01, 0.01)
        rig["shield"].keyframe_insert(data_path="scale", frame=1)
        rig["shield"].scale = (1.0, 1.0, 1.0)
        rig["shield"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.45))
        set_cam_move(cam, tgt, 1, n_frames, (-1.8, -3.8, 1.55), (1.6, -3.6, 1.48), (0, -0.3, 1.15), (0, -0.4, 1.18), 38.0, 42.0)

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ESCENARIO E: ESCANER CEREBRAL 3D fMRI (BERNS 2005 — VISUAL VS AMIGDALA)
# ==============================================================================
def build_stage_brain_fmri():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_BrFloor", (0.012, 0.018, 0.032, 1.0), roughness=0.22, specular=0.75)
    cortex_mat = pe.make_pbr_material("Mat_BrCortex", (0.14, 0.22, 0.36, 1.0), roughness=0.28, metallic=0.15, coat=0.4)
    prefrontal_mat = pe.make_pbr_material("Mat_BrPre", (0.20, 0.45, 0.80, 1.0), roughness=0.22, emission_color=pe.PALETTE["amber"], emission_strength=2.2)
    visual_mat = pe.make_pbr_material("Mat_BrVisual", pe.PALETTE["cyan"], roughness=0.18, emission_color=pe.PALETTE["cyan"], emission_strength=5.5)
    amygdala_mat = pe.make_pbr_material("Mat_BrAmyg", pe.PALETTE["red_alert"], roughness=0.18, emission_color=pe.PALETTE["red_alert"], emission_strength=7.5)
    ring_cyan = pe.make_emissive_material("Mat_BrRingC", pe.PALETTE["cyan"], strength=4.5)
    ring_amber = pe.make_emissive_material("Mat_BrRingA", pe.PALETTE["amber"], strength=4.8)

    pe.add_box("Floor", size=(22, 22, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_cylinder("ScannerBase", radius=1.45, depth=0.18, location=(0, 0, 0.09), mat=pe.make_pbr_material("Mat_BrBase", (0.05, 0.065, 0.095, 1.0), roughness=0.25, metallic=0.85))

    brain_root = bpy.data.objects.new("HolographicBrain", None)
    bpy.context.scene.collection.objects.link(brain_root)
    brain_root.location = (0, 0, 1.55)

    # Hemisferios escultoricos (compuestos por lobulos suaves superpuestos)
    for side in (-1, 1):
        # Lobulo principal parietal-temporal
        lobe = pe.add_sphere(f"LobeMain_{side}", radius=0.52, location=(side * 0.28, 0.05, 0.08), mat=cortex_mat, parent=brain_root)
        lobe.scale = (0.82, 1.38, 0.96)
        # Lobulo prefrontal (frente: -Y)
        pre = pe.add_sphere(f"LobePre_{side}", radius=0.34, location=(side * 0.24, -0.46, 0.02), mat=prefrontal_mat, parent=brain_root)
        pre.scale = (0.88, 1.05, 0.92)
        # Corteza Visual Occipital-Parietal (atras: +Y) — protagonista de Berns 2005!
        vis = pe.add_sphere(f"LobeVis_{side}", radius=0.36, location=(side * 0.23, 0.52, -0.04), mat=visual_mat, parent=brain_root)
        vis.scale = (0.85, 0.98, 0.90)
        # Amigdala profunda (nucleos rojos brillantes visibles en el centro-bajo!)
        amyg = pe.add_sphere(f"Amygdala_{side}", radius=0.17, location=(side * 0.18, -0.06, -0.34), mat=amygdala_mat, parent=brain_root)

    # Tallo cerebral estilizado
    pe.add_cylinder("BrainStem", radius=0.14, depth=0.52, location=(0, 0.12, -0.58), rotation=(math.radians(-14), 0, 0), mat=cortex_mat, parent=brain_root)

    # 3 anillos giroscopicos de escaner fMRI
    rings = []
    for idx, (r, mat, rot) in enumerate([
        (1.18, ring_cyan, (math.radians(78), math.radians(15), 0)),
        (1.38, ring_amber, (math.radians(-62), math.radians(-22), math.radians(30))),
        (1.56, ring_cyan, (math.radians(12), math.radians(75), math.radians(-20))),
    ]):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.018, major_segments=56, minor_segments=10, location=(0, 0, 1.55), rotation=rot)
        rg = bpy.context.active_object
        rg.name = f"FMRI_Ring_{idx}"
        bpy.ops.object.shade_smooth()
        rg.data.materials.append(mat)
        rings.append(rg)

    pe.add_spot_light("Br_Top", location=(0, -2.5, 4.5), target=(0, 0, 1.55), energy=340.0, color=(0.75, 0.90, 1.0), spot_deg=52.0)
    pe.add_area_light("Br_RimCyan", location=(2.8, 2.0, 2.2), target=(0, 0.4, 1.55), energy=260.0, color=(0.14, 0.78, 1.0), size=2.0)
    pe.add_area_light("Br_RimRed", location=(-2.6, -1.8, 1.2), target=(0, -0.1, 1.25), energy=240.0, color=(1.0, 0.16, 0.16), size=1.8)

    return {
        "scene": scene,
        "brain": brain_root,
        "rings": rings,
        "mat_pre": prefrontal_mat,
        "mat_vis": visual_mat,
        "mat_amyg": amygdala_mat,
    }


def render_brain_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["brain"])
    for r in rig["rings"]:
        clear_anim(r)

    # Rotacion suave del cerebro y anillos giroscopicos en cada plano
    rig["brain"].rotation_euler = Euler((0, 0, math.radians(-15)), "XYZ")
    rig["brain"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["brain"].rotation_euler = Euler((0, 0, math.radians(22)), "XYZ")
    rig["brain"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    for idx, r in enumerate(rig["rings"]):
        base = r.rotation_euler.copy()
        r.keyframe_insert(data_path="rotation_euler", frame=1)
        r.rotation_euler = Euler((base.x + math.radians(25 * (idx + 1)), base.y + math.radians(-20), base.z + math.radians(40)), "XYZ")
        r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    # Activar foco neural segun el shot (visual vs prefrontal vs amigdala, colores saturados sin quemar bloom!)
    if shot_id in ("58_c4_bomba_corteza_visual", "59_c4_que_significa_visual"):
        set_material_emission(rig["mat_vis"], pe.PALETTE["cyan"], 4.2)
        set_material_emission(rig["mat_pre"], pe.PALETTE["amber"], 0.4)
        set_material_emission(rig["mat_amyg"], pe.PALETTE["red_alert"], 1.2)
    elif shot_id in ("60_c4_amigdala_resistir", "61_c4_fuego_amigdala", "84_c6_regla_2_titulo", "85_c6_regla_2_dialogo"):
        set_material_emission(rig["mat_vis"], pe.PALETTE["cyan"], 0.9)
        set_material_emission(rig["mat_pre"], pe.PALETTE["amber"], 0.7)
        set_material_emission(rig["mat_amyg"], pe.PALETTE["red_alert"], 5.8)
    elif shot_id == "57_c4_hipotesis_prefrontal":
        set_material_emission(rig["mat_pre"], pe.PALETTE["amber"], 4.4)
        set_material_emission(rig["mat_vis"], pe.PALETTE["cyan"], 0.8)
        set_material_emission(rig["mat_amyg"], pe.PALETTE["red_alert"], 0.8)
    else:
        set_material_emission(rig["mat_pre"], pe.PALETTE["amber"], 2.2)
        set_material_emission(rig["mat_vis"], pe.PALETTE["cyan"], 3.0)
        set_material_emission(rig["mat_amyg"], pe.PALETTE["red_alert"], 3.6)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -4.6, 1.7), target=(0, 0, 1.55), lens=36.0, dof_fstop=3.2)
    scene.camera = cam

    moves = {
        "06_hook_giro_neuro": ((-3.2, -4.2, 2.05), (2.8, -4.0, 1.55), (0, 0, 1.55), (0, 0, 1.55), 34.0, 38.0),
        "51_c3_rehook_cerebro": ((0.0, -5.2, 2.35), (0.0, -4.0, 1.65), (0, 0, 1.55), (0, 0, 1.55), 34.0, 38.0),
        "52_c4_dos_motores": ((-3.4, -4.0, 1.75), (3.2, -4.0, 1.95), (0, 0, 1.55), (0, 0, 1.55), 34.0, 36.0),
        "55_c4_berns_2005": ((3.4, -3.8, 2.25), (1.8, -4.4, 1.65), (0, 0, 1.55), (0, 0, 1.55), 34.0, 38.0),
        "56_c4_diseno_fmri": ((-2.4, -4.4, 2.85), (2.4, -4.4, 1.35), (0, 0, 1.55), (0, 0, 1.55), 34.0, 38.0),
        "57_c4_hipotesis_prefrontal": ((-1.2, -4.1, 1.72), (1.2, -3.6, 1.62), (0, -0.35, 1.55), (0, -0.38, 1.55), 36.0, 42.0),
        "58_c4_bomba_corteza_visual": ((3.6, 2.8, 1.95), (2.8, 3.4, 1.65), (0, 0.20, 1.55), (0, 0.25, 1.55), 34.0, 40.0),
        "59_c4_que_significa_visual": ((-3.4, 3.0, 1.95), (2.6, 3.4, 1.58), (0, 0.20, 1.55), (0, 0.25, 1.55), 34.0, 38.0),
        "60_c4_amigdala_resistir": ((1.2, -4.2, 1.25), (-1.2, -3.6, 1.28), (0, -0.06, 1.35), (0, -0.06, 1.35), 36.0, 42.0),
        "61_c4_fuego_amigdala": ((-1.8, -3.6, 1.18), (1.6, -3.4, 1.32), (0, -0.06, 1.35), (0, -0.06, 1.35), 38.0, 44.0),
        "64_c4_hardware_antiguo": ((3.4, -4.4, 2.25), (-3.2, -4.4, 1.75), (0, 0, 1.55), (0, 0, 1.55), 34.0, 36.0),
        "84_c6_regla_2_titulo": ((-2.2, -4.0, 1.28), (2.0, -3.8, 1.42), (0, -0.06, 1.38), (0, -0.06, 1.38), 36.0, 42.0),
        "85_c6_regla_2_dialogo": ((0.0, -4.2, 1.45), (0.0, -5.2, 2.25), (0, 0, 1.48), (0, 0, 1.55), 38.0, 34.0),
    }
    m = moves[shot_id]
    set_cam_move(cam, tgt, 1, n_frames, m[0], m[1], m[2], m[3], m[4], m[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ESCENARIO F: LA SALA MODERNA (JUNTAS CORPORATIVAS + MURO ALGORITMICO REDES)
# ==============================================================================
def build_stage_modern_boardroom():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_ModFloor", (0.015, 0.022, 0.036, 1.0), roughness=0.18, specular=0.78)
    table_mat = pe.make_pbr_material("Mat_ModTable", (0.03, 0.04, 0.06, 1.0), roughness=0.15, metallic=0.65)
    wall_mat = pe.make_pbr_material("Mat_ModWall", (0.018, 0.024, 0.040, 1.0), roughness=0.5)
    amber_em = pe.make_emissive_material("Mat_ModAmber", pe.PALETTE["amber"], strength=6.0)
    cyan_em = pe.make_emissive_material("Mat_ModCyan", pe.PALETTE["cyan"], strength=5.5)
    red_em = pe.make_emissive_material("Mat_ModRed", pe.PALETTE["red_alert"], strength=6.0)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackScreenWall", size=(12, 0.15, 5.2), location=(0, 3.4, 2.6), mat=wall_mat, bevel=0.0)

    # Muro de bloques "Me Gusta / Consenso Algoritmico" brillando en el fondo
    algo_blocks = []
    for r in range(3):
        for c in range(7):
            bx = -3.0 + c * 1.0
            bz = 1.45 + r * 0.85
            mat = amber_em if (r + c) % 3 == 0 else (red_em if (r + c) % 3 == 1 else cyan_em)
            blk = pe.add_box(f"AlgoTile_{r}_{c}", size=(0.74, 0.08, 0.44), location=(bx, 3.28, bz), mat=mat, bevel=0.02)
            algo_blocks.append(blk)

    # Mesa ejecutiva alargada
    pe.add_box("BoardTable", size=(4.6, 1.35, 0.08), location=(0, 0.35, 0.74), mat=table_mat, bevel=0.02)
    pe.add_box("TablePedL", size=(0.25, 0.8, 0.74), location=(-1.6, 0.35, 0.37), mat=table_mat)
    pe.add_box("TablePedR", size=(0.25, 0.8, 0.74), location=(1.6, 0.35, 0.37), mat=table_mat)

    # 6 ejecutivos alineados detras de la mesa asintiendo en bloque (Y = 1.25)
    execs = []
    for i in range(6):
        ex = -1.95 + i * 0.78
        ch = pe.create_minimal_character(f"Exec_{i}", role="shadow", location=(ex, 1.32, 0.0), rotation_z=math.radians(180), pose="seated", expression="authoritative", accent_color=pe.PALETTE["red_alert"])
        execs.append(ch)

    # Heroe solo al frente en la Silla #7 corporativa (Y = -0.72) mirando a los 6 ejecutivos y al muro algoritmico!
    hero = pe.create_minimal_character("ModHero", role="subject", location=(0.0, -0.78, 0.0), rotation_z=0.0, pose="seated", expression="tense", accent_color=pe.PALETTE["amber"])

    pe.add_spot_light("Mod_HeroSpot", location=(0, -1.6, 3.6), target=(0, -0.78, 1.15), energy=380.0, color=(1.0, 0.78, 0.40), spot_deg=38.0)
    pe.add_area_light("Mod_ScreenGlow", location=(0, 2.8, 2.4), target=(0, 0.3, 1.1), energy=280.0, color=(0.24, 0.72, 1.0), size=3.5)
    pe.add_area_light("Mod_RedSide", location=(-3.8, 0.2, 2.2), target=(0, 1.2, 1.2), energy=240.0, color=(1.0, 0.20, 0.20), size=2.2)

    return {"scene": scene, "execs": execs, "hero": hero, "tiles": algo_blocks}


def render_modern_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for idx, ex in enumerate(rig["execs"]):
        clear_anim(ex["head"])
        # Asentimiento sincronizado de los 6 ejecutivos!
        ex["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
        ex["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        ex["head"].rotation_euler = Euler((math.radians(16), 0, 0), "XYZ")
        ex["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.38))
        ex["head"].rotation_euler = Euler((0, 0, 0), "XYZ")
        ex["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.70))
        ex["head"].rotation_euler = Euler((math.radians(14), 0, 0), "XYZ")
        ex["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -3.5, 1.8), target=(0, 0.8, 1.2), lens=34.0, dof_fstop=3.0)
    scene.camera = cam

    moves = {
        "65_c4_transicion_c5": ((-3.2, -3.2, 2.25), (2.2, -3.4, 1.65), (0, 0.6, 1.25), (0, 0.9, 1.35), 32.0, 36.0),
        "66_c5_reunion_oficina": ((2.6, -2.6, 1.65), (-2.4, -2.6, 1.55), (0, 1.1, 1.20), (0, 1.1, 1.22), 34.0, 38.0),
        "67_c5_silla_7_corporativa": ((-1.3, 0.45, 1.32), (1.3, 0.45, 1.28), (0, -0.78, 1.20), (0, -0.78, 1.24), 40.0, 46.0),
        "68_c5_pensamiento_grupal": ((0.0, -3.8, 3.65), (0.0, -2.8, 1.95), (0, 0.8, 1.05), (0, 1.2, 1.25), 32.0, 36.0),
        "69_c5_redes_sociales": ((-2.2, -1.6, 1.65), (2.2, -1.6, 2.15), (0, 3.2, 2.25), (0, 3.2, 2.35), 34.0, 38.0),
        "70_c5_algoritmo_silla_7": ((0.65, -1.95, 1.48), (-0.65, -2.15, 1.55), (0, 2.8, 2.05), (0, 3.2, 2.20), 34.0, 38.0),
        "71_c5_burbujas_eco": ((2.8, -0.4, 2.25), (-2.8, -0.6, 2.45), (0, 3.2, 2.25), (0, 3.2, 2.25), 36.0, 40.0),
        "72_c5_prueba_social_marketing": ((-1.6, -2.8, 1.55), (1.8, -2.6, 2.15), (0, 2.2, 1.85), (0, 2.6, 2.05), 34.0, 36.0),
        "77_c5_dos_fuerzas_juntas": ((-2.8, -3.4, 2.35), (2.8, -3.4, 2.15), (0, 1.2, 1.45), (0, 1.6, 1.55), 32.0, 34.0),
        "79_c5_nadie_inmune": ((1.4, 0.55, 1.38), (-1.4, 0.55, 1.32), (0, -0.78, 1.22), (0, -0.78, 1.24), 40.0, 48.0),
        "87_c6_regla_3_efecto_social": ((1.2, -2.2, 1.42), (-1.0, -2.4, 1.48), (0, 0.6, 1.22), (0, 0.9, 1.25), 36.0, 40.0),
        "89_c6_regla_lideres": ((-2.6, -2.8, 1.95), (2.4, -2.8, 1.85), (0, 0.5, 1.20), (0, 0.5, 1.22), 34.0, 36.0),
    }
    m = moves[shot_id]
    set_cam_move(cam, tgt, 1, n_frames, m[0], m[1], m[2], m[3], m[4], m[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ESCENARIO G: BOVEDA DEL ANTIDOTO (RELOJ 3s + CORREDOR EXP. #01 / #02 / #03)
# ==============================================================================
def build_stage_antidote():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_AnFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.18, specular=0.80)
    ped_mat = pe.make_pbr_material("Mat_AnPed", (0.048, 0.064, 0.095, 1.0), roughness=0.24, metallic=0.82)
    amber_em = pe.make_emissive_material("Mat_AnAmber", pe.PALETTE["amber"], strength=7.0)
    cyan_em = pe.make_emissive_material("Mat_AnCyan", pe.PALETTE["cyan"], strength=6.8)
    em_em = pe.make_emissive_material("Mat_AnEmerald", pe.PALETTE["emerald"], strength=7.2)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # 3 Pedestales del Corredor de Expedientes:
    # Izq (-2.3): EXP #01 MILGRAM (Autoridad bata blanca)
    pe.add_box("Ped_Exp1", size=(1.3, 1.3, 0.28), location=(-2.35, 0, 0.14), mat=ped_mat, bevel=0.02)
    pe.add_box("Trim_Exp1", size=(1.34, 1.34, 0.03), location=(-2.35, 0, 0.28), mat=amber_em)
    pe.create_minimal_character("Exp1_Milgram", role="authority", location=(-2.35, 0, 0.28), rotation_z=math.radians(180), pose="clipboard", expression="authoritative", accent_color=pe.PALETTE["amber"])

    # Centro (0.0): EXP #02 ASCH + Anillo Cronometro 3 Segundos + Tablilla de Anclaje Privado
    pe.add_box("Ped_Exp2", size=(1.45, 1.45, 0.28), location=(0.0, 0, 0.14), mat=ped_mat, bevel=0.02)
    pe.add_box("Trim_Exp2", size=(1.49, 1.49, 0.03), location=(0.0, 0, 0.28), mat=em_em)
    pe.create_minimal_character("Exp2_AschHero", role="subject", location=(0.0, 0, 0.28), rotation_z=math.radians(180), pose="standing", expression="neutral", accent_color=pe.PALETTE["emerald"])

    # Anillo cronometro dorado detras del Heroe central
    bpy.ops.mesh.primitive_torus_add(major_radius=1.05, minor_radius=0.032, major_segments=56, minor_segments=12, location=(0.0, 0.45, 1.48), rotation=(math.radians(90), 0, 0))
    chrono_ring = bpy.context.active_object
    chrono_ring.name = "ChronoRing3s"
    bpy.ops.object.shade_smooth()
    chrono_ring.data.materials.append(em_em)

    # Derecha (+2.35): EXP #03 (7 BUGS INVISIBLES — Prisma/Cerebro Dorado flotante!)
    pe.add_box("Ped_Exp3", size=(1.3, 1.3, 0.28), location=(2.35, 0, 0.14), mat=ped_mat, bevel=0.02)
    pe.add_box("Trim_Exp3", size=(1.34, 1.34, 0.03), location=(2.35, 0, 0.28), mat=cyan_em)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.42, location=(2.35, 0, 1.42))
    exp3_prism = bpy.context.active_object
    exp3_prism.name = "Exp3_BrainPrism"
    exp3_prism.data.materials.append(pe.make_pbr_material("Mat_Prism3", pe.PALETTE["cyan"], roughness=0.14, metallic=0.65, emission_color=pe.PALETTE["cyan"], emission_strength=3.6))

    pe.add_spot_light("An_Spot1", location=(-2.35, -2.5, 4.2), target=(-2.35, 0, 1.3), energy=360.0, color=(1.0, 0.72, 0.28), spot_deg=42.0)
    pe.add_spot_light("An_Spot2", location=(0.0, -2.5, 4.2), target=(0.0, 0, 1.3), energy=400.0, color=(0.24, 0.95, 0.65), spot_deg=42.0)
    pe.add_spot_light("An_Spot3", location=(2.35, -2.5, 4.2), target=(2.35, 0, 1.3), energy=380.0, color=(0.20, 0.78, 1.0), spot_deg=42.0)

    return {"scene": scene, "chrono": chrono_ring, "prism": exp3_prism}


def render_antidote_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["chrono"])
    clear_anim(rig["prism"])
    rig["chrono"].rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
    rig["chrono"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["chrono"].rotation_euler = Euler((math.radians(90), math.radians(120), 0), "XYZ")
    rig["chrono"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    rig["prism"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["prism"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["prism"].rotation_euler = Euler((math.radians(25), math.radians(65), math.radians(90)), "XYZ")
    rig["prism"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -4.6, 1.6), target=(0, 0, 1.35), lens=36.0, dof_fstop=2.8)
    scene.camera = cam

    moves = {
        "73_c5_revelacion_milgram": ((0.2, -4.8, 1.65), (-2.2, -3.6, 1.55), (-0.8, 0, 1.35), (-2.35, 0, 1.42), 34.0, 42.0),
        "74_c5_milgram_alumno_asch": ((-3.2, -3.4, 1.48), (-1.4, -3.2, 1.58), (-2.35, 0, 1.40), (-2.35, 0, 1.46), 40.0, 46.0),
        "76_c5_diferencia_clave": ((-2.4, -4.6, 1.65), (0.4, -4.4, 1.55), (-1.4, 0, 1.35), (-0.9, 0, 1.35), 32.0, 34.0),
        "80_c5_transicion_antidoto": ((-1.4, -4.4, 1.55), (0.8, -3.6, 1.48), (0.0, 0, 1.35), (0.0, 0, 1.42), 34.0, 40.0),
        "81_c6_regla_1_titulo": ((-1.2, -3.6, 1.42), (1.2, -3.4, 1.52), (0.0, 0, 1.38), (0.0, 0, 1.44), 38.0, 44.0),
        "82_c6_regla_1_aplicacion": ((1.4, -3.2, 1.65), (-0.8, -2.9, 1.42), (0.0, 0, 1.42), (0.0, 0, 1.46), 40.0, 46.0),
        "83_c6_regla_1_efecto": ((0.0, -3.8, 1.35), (0.0, -3.0, 1.68), (0.0, 0, 1.38), (0.0, 0, 1.45), 36.0, 44.0),
        "93_c6_puente_l01": ((-0.8, -4.2, 1.55), (-2.35, -3.2, 1.52), (-2.0, 0, 1.38), (-2.35, 0, 1.45), 36.0, 44.0),
        "94_c6_teaser_l03": ((0.8, -4.2, 1.55), (2.35, -3.1, 1.52), (2.0, 0, 1.38), (2.35, 0, 1.42), 36.0, 46.0),
        "95_c6_suscripcion": ((-2.4, -5.8, 1.85), (2.4, -5.8, 1.95), (0.0, 0, 1.35), (0.0, 0, 1.38), 32.0, 32.0),
    }
    m = moves[shot_id]
    set_cam_move(cam, tgt, 1, n_frames, m[0], m[1], m[2], m[3], m[4], m[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ORQUESTADOR PRINCIPAL (RESUMIBLE POR ESCENARIO Y POR SHOT)
# ==============================================================================
STAGE_ORDER = [
    ("A_SWARTHMORE", build_stage_swarthmore, render_swarthmore_shot),
    ("B_LINES", build_stage_line_gallery, render_lines_shot),
    ("C_DATA", build_stage_data_monolith, render_data_shot),
    ("D_ALLY", build_stage_ally_circle, render_ally_shot),
    ("E_BRAIN", build_stage_brain_fmri, render_brain_shot),
    ("F_MODERN", build_stage_modern_boardroom, render_modern_shot),
    ("G_ANTIDOTE", build_stage_antidote, render_antidote_shot),
]


def main():
    only_stages, only_shots, force, only_thumb, skip_thumb, preview_stages = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shots = manifest["shots"]
    t_global = time.time()

    if preview_stages:
        preview_dir = os.path.join(OUT_DIR, "_stage_previews")
        os.makedirs(preview_dir, exist_ok=True)
        # Renderizar 1 fotograma representativo de cada uno de los 7 escenarios + thumb HD en <45s!
        sample_ids = {
            "A_SWARTHMORE": "03_hook_sala_1951",
            "B_LINES": "02_hook_respuesta_obvia",
            "C_DATA": "41_c3_meseta_15",
            "D_ALLY": "43_c3_experimento_aliado",
            "E_BRAIN": "58_c4_bomba_corteza_visual",
            "F_MODERN": "66_c5_reunion_oficina",
            "G_ANTIDOTE": "95_c6_suscripcion",
        }
        for stage_name, builder, renderer in STAGE_ORDER:
            if only_stages is not None and stage_name not in only_stages:
                continue
            rig = builder()
            if stage_name == "A_SWARTHMORE":
                render_thumbnail_l02(rig)
            sid = sample_ids[stage_name]
            # Configurar animacion del shot sin renderizar video, solo frame medio como PNG!
            scene = rig["scene"]
            configure_fast_eevee_16x9(scene, samples=8, width=1280, height=720)
            scene.render.image_settings.file_format = "PNG"
            # Interceptar render_clip temporalmente para sacar 1 frame
            orig_render_clip = globals()["render_clip"]
            def _preview_one(sc, _sid, nf):
                sc.frame_set(max(1, nf // 2))
                out_p = os.path.join(preview_dir, f"preview_{stage_name}.png")
                sc.render.filepath = out_p
                bpy.ops.render.render(write_still=True)
                print(f"[PREVIEW] {out_p}", flush=True)
            globals()["render_clip"] = _preview_one
            try:
                renderer(rig, sid, 48)
            finally:
                globals()["render_clip"] = orig_render_clip
        print(f"\n=== PREVIEWS DE 7 ESCENARIOS COMPLETADOS en {(time.time()-t_global):.1f}s ===", flush=True)
        return

    def need_shot(s):
        if only_thumb:
            return False
        if only_stages is not None and s["stage"] not in only_stages:
            return False
        if only_shots is not None and s["id"] not in only_shots:
            return False
        out_mp4 = os.path.join(OUT_DIR, f"{s['id']}.mp4")
        if (not force) and os.path.exists(out_mp4) and os.path.getsize(out_mp4) > 10_000:
            print(f"[SKIP] {s['id']}.mp4 ya existe", flush=True)
            return False
        return True

    thumb_png = os.path.join(OUT_DIR, "thumb_raw_16x9.png")
    need_thumb = (not skip_thumb) and (only_thumb or force or not os.path.exists(thumb_png))
    if only_stages is not None and "A_SWARTHMORE" not in only_stages and not only_thumb:
        need_thumb = False

    for stage_name, builder, renderer in STAGE_ORDER:
        stage_shots = [s for s in shots if s["stage"] == stage_name and need_shot(s)]
        do_thumb_here = (stage_name == "A_SWARTHMORE") and need_thumb
        if not stage_shots and not do_thumb_here:
            continue

        print(f"\n=== [STAGE {stage_name}] Construyendo escenario 3D ({len(stage_shots)} clips) ===", flush=True)
        rig = builder()
        if do_thumb_here:
            render_thumbnail_l02(rig)
        for s in stage_shots:
            renderer(rig, s["id"], s["blenderFrames24"])

    total_min = (time.time() - t_global) / 60.0
    print(f"\n=== RENDER 3D L-02 COMPLETADO en {total_min:.2f} min ===", flush=True)


if __name__ == "__main__":
    main()
