# -*- coding: utf-8 -*-
"""
render_s010_truco_3seg.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE 9:16)
para el Short S-010 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01 — Cierre del Bloque 2 L-02):
"El truco de 3 segundos para no caer en la presion de grupo en reuniones reales"

Caracteristicas:
- Lee src/shorts/s010/s010_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_truco_3seg_open
  en la Arena del Cronometro de 3 Segundos.
- 4 sets Noir 9:16 distintos (14 planos):
  * Set A: Arena del Cronometro 3 Segundos & Efecto Aliado (01, 09, 12, 13, 14 + Cover HD)
  * Set B: Mesa de Juntas Carmesi / Contagio en Cadena (02, 03, 04)
  * Set C: Estacion de Anclaje Privado & Escudo Cognitivo Cyan (05, 06, 08)
  * Set D: Grafica 3D -66% & Onda Calma «Otro Angulo» (07, 10, 11)
- REGLA PIVOTE: Todos los haces, barras, escudos y ondas animadas usan Empty pivote (Piv_*).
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s010", "s010_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s010")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (0.0, -4.85, 1.60)
LOOP_CAM_TGT = (0.0, -0.25, 1.32)
LOOP_LENS = 28.0
LOOP_DOF = 3.0
LOOP_HERO_LOC = (0.0, -0.55, 0.0)
LOOP_ALLY_L_BACK = (-1.42, 1.65, 0.0)
LOOP_ALLY_R_BACK = (1.42, 1.65, 0.0)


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


def make_pivot(name, location=(0.0, 0.0, 0.0)):
    piv = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(piv)
    piv.location = Vector(location)
    return piv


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
    print(f"[RENDER S-010] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# SET A: ARENA CRONOMETRO 3 SEGUNDOS & BUCLE EXACTO (01, 09, 12, 13, 14 + COVER)
# ==============================================================================
def build_stage_chrono_arena_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S10Floor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    pillar_mat = pe.make_pbr_material("Mat_S10Pillar", (0.04, 0.055, 0.085, 1.0), roughness=0.28, metallic=0.76)
    cyan_em = pe.make_emissive_material("Mat_S10Cyan", pe.PALETTE["cyan"], strength=7.2)
    amber_em = pe.make_emissive_material("Mat_S10Amber", pe.PALETTE["amber"], strength=7.4)
    em_em = pe.make_emissive_material("Mat_S10Emerald", pe.PALETTE["emerald"], strength=7.2)
    red_em = pe.make_emissive_material("Mat_S10Red", pe.PALETTE["red_alert"], strength=6.4)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo cronometro principal en el suelo
    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.48, minor_radius=0.028, major_segments=56, minor_segments=12, location=(0.0, -0.55, 0.03)
    )
    floor_ring = bpy.context.active_object
    floor_ring.name = "ChronoFloorRing"
    bpy.ops.object.shade_smooth()
    floor_ring.data.materials.append(amber_em)

    # Halo vertical de reloj detras del Heroe (simbolo visual de "3 segundos")
    piv_halo = make_pivot("Piv_ChronoHalo", (0.0, 0.42, 1.62))
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.82, minor_radius=0.026, major_segments=56, minor_segments=12, location=(0.0, 0.0, 0.0)
    )
    halo = bpy.context.active_object
    halo.name = "ChronoHaloRing"
    halo.rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
    halo.parent = piv_halo
    bpy.ops.object.shade_smooth()
    halo.data.materials.append(cyan_em)

    # 3 manecillas / pilares luminosos de los "3 SEGUNDOS" (1, 2, 3) montados en pivotes
    tick_specs = [
        ("Piv_Tick1", (-1.12, 0.78, 0.0), amber_em),
        ("Piv_Tick2", (0.0, 1.18, 0.0), cyan_em),
        ("Piv_Tick3", (1.12, 0.78, 0.0), amber_em),
    ]
    tick_pivs = []
    for pname, loc, mat in tick_specs:
        piv = make_pivot(pname, loc)
        pe.add_box(f"{pname}_Body", size=(0.24, 0.24, 2.75), location=(0.0, 0.0, 1.375), mat=pillar_mat, bevel=0.015, parent=piv)
        pe.add_box(f"{pname}_Beam", size=(0.06, 0.28, 2.55), location=(0.0, 0.0, 1.375), mat=mat, bevel=0.0, parent=piv)
        tick_pivs.append(piv)

    # Heroe central mirando al frente (-Y)
    hero = pe.create_minimal_character(
        "ChronoHero",
        role="subject",
        location=LOOP_HERO_LOC,
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    # 2 aliados que se adelantan en Shot 12 (en loop descansan atras)
    ally_l = pe.create_minimal_character(
        "AllyL",
        role="highlighted",
        location=LOOP_ALLY_L_BACK,
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["emerald"],
    )
    ally_r = pe.create_minimal_character(
        "AllyR",
        role="highlighted",
        location=LOOP_ALLY_R_BACK,
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["cyan"],
    )

    # 4 siluetas rojas detras (Y >= 2.0) — cero obstruccion frontal
    for i, (cx, cy) in enumerate([(-1.95, 2.05), (-0.72, 2.25), (0.72, 2.25), (1.95, 2.05)]):
        pe.create_minimal_character(
            f"RoomShadow_{i}",
            role="shadow",
            location=(cx, cy, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    pe.add_spot_light("Chr_HeroSpot", location=(0.0, -2.6, 4.2), target=(0.0, -0.55, 1.32), energy=380.0, color=(1.0, 0.85, 0.56), spot_deg=38.0)
    pe.add_area_light("Chr_CyanFill", location=(-2.9, -0.6, 2.5), target=(0.0, 0.2, 1.3), energy=340.0, color=(0.14, 0.88, 1.0), size=2.6)
    red_back = pe.add_area_light("Chr_RedBack", location=(2.9, 1.6, 2.4), target=(0.0, 1.4, 1.2), energy=320.0, color=(1.0, 0.16, 0.20), size=2.8)

    return {
        "scene": scene,
        "hero": hero,
        "ally_l": ally_l,
        "ally_r": ally_r,
        "floor_ring": floor_ring,
        "piv_halo": piv_halo,
        "ticks": tick_pivs,
        "amber_em": amber_em,
        "cyan_em": cyan_em,
        "em_em": em_em,
        "red_back": red_back,
    }


def render_chrono_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for obj in [rig["hero"]["root"], rig["ally_l"]["root"], rig["ally_r"]["root"], rig["piv_halo"], rig["red_back"].data]:
        clear_anim(obj)
    for t in rig["ticks"]:
        clear_anim(t)
        t.scale = (1.0, 1.0, 1.0)

    rig["hero"]["root"].location = Vector(LOOP_HERO_LOC)
    rig["ally_l"]["root"].location = Vector(LOOP_ALLY_L_BACK)
    rig["ally_r"]["root"].location = Vector(LOOP_ALLY_R_BACK)
    rig["piv_halo"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["piv_halo"].scale = (1.0, 1.0, 1.0)
    rig["red_back"].data.energy = 320.0
    rig["floor_ring"].data.materials.clear()
    rig["floor_ring"].data.materials.append(rig["amber_em"])

    cam, tgt = pe.create_camera(
        f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF
    )
    scene.camera = cam

    if shot_id == "01_hook_truco_3seg_open":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.45, -3.95, 1.54),
            tgt1=LOOP_CAM_TGT, tgt2=(0.0, -0.45, 1.38),
            lens1=LOOP_LENS, lens2=31.0,
        )
    elif shot_id == "09_paso2_pausa_3_seg":
        # Los 3 pilares de segundos se encienden/elevan secuencialmente: 1 -> 2 -> 3!
        f_steps = [int(n_frames * 0.15), int(n_frames * 0.45), int(n_frames * 0.75)]
        for idx, piv in enumerate(rig["ticks"]):
            fs = f_steps[idx]
            piv.scale = (1.0, 1.0, 0.08)
            piv.keyframe_insert(data_path="scale", frame=1)
            piv.scale = (1.0, 1.0, 0.08)
            piv.keyframe_insert(data_path="scale", frame=max(2, fs - 4))
            piv.scale = (1.0, 1.0, 1.0)
            piv.keyframe_insert(data_path="scale", frame=min(n_frames, fs + 10))

        rig["red_back"].data.energy = 320.0
        rig["red_back"].data.keyframe_insert(data_path="energy", frame=1)
        rig["red_back"].data.energy = 60.0
        rig["red_back"].data.keyframe_insert(data_path="energy", frame=n_frames)

        rig["floor_ring"].data.materials.clear()
        rig["floor_ring"].data.materials.append(rig["cyan_em"])

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.15, -4.65, 1.72), loc2=(1.05, -4.25, 1.62),
            tgt1=(0.0, 0.15, 1.35), tgt2=(0.0, 0.05, 1.38),
            lens1=27.0, lens2=30.0,
        )
    elif shot_id == "12_efecto_domino_aliados":
        # Dos aliados salen del fondo y se colocan junto al Heroe en zona esmeralda!
        rig["floor_ring"].data.materials.clear()
        rig["floor_ring"].data.materials.append(rig["em_em"])
        rig["red_back"].data.energy = 80.0

        rig["ally_l"]["root"].location = Vector(LOOP_ALLY_L_BACK)
        rig["ally_l"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["ally_l"]["root"].location = Vector((-0.78, -0.25, 0.0))
        rig["ally_l"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.62))

        rig["ally_r"]["root"].location = Vector(LOOP_ALLY_R_BACK)
        rig["ally_r"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["ally_r"]["root"].location = Vector((0.78, -0.25, 0.0))
        rig["ally_r"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.72))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.85, -4.85, 1.88), loc2=(-0.45, -4.35, 1.56),
            tgt1=(0.0, 0.15, 1.32), tgt2=(0.0, -0.35, 1.34),
            lens1=27.0, lens2=29.0,
        )
    elif shot_id == "13_probar_proxima_reunion":
        # Primer plano heroico con Heroe sereno y los 2 aliados flanqueando
        rig["ally_l"]["root"].location = Vector((-0.82, -0.20, 0.0))
        rig["ally_r"]["root"].location = Vector((0.82, -0.20, 0.0))
        rig["red_back"].data.energy = 100.0
        rig["floor_ring"].data.materials.clear()
        rig["floor_ring"].data.materials.append(rig["cyan_em"])
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.35, -3.55, 1.48), loc2=(0.25, -3.15, 1.54),
            tgt1=(0.0, -0.55, 1.38), tgt2=(0.0, -0.55, 1.44),
            lens1=31.0, lens2=35.0,
        )
    elif shot_id == "14_cierre_loop_close":
        # Retorno exacto a Frame 1 de Shot 01!
        end_f = max(3, n_frames - 2)
        clear_anim(cam)
        clear_anim(tgt)
        clear_anim(cam.data)
        cam.location = Vector((-0.65, -3.85, 1.82))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.0, -0.35, 1.38))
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


def render_cover_s010(rig):
    scene = rig["scene"]
    configure_fast_eevee_9x16(scene, samples=24, width=1080, height=1920)
    scene.render.image_settings.file_format = "PNG"

    for obj in [rig["hero"]["root"], rig["ally_l"]["root"], rig["ally_r"]["root"], rig["red_back"].data]:
        clear_anim(obj)
    for t in rig["ticks"]:
        clear_anim(t)
        t.scale = (1.0, 1.0, 1.0)
    rig["hero"]["root"].location = Vector(LOOP_HERO_LOC)
    rig["ally_l"]["root"].location = Vector(LOOP_ALLY_L_BACK)
    rig["ally_r"]["root"].location = Vector(LOOP_ALLY_R_BACK)
    rig["red_back"].data.energy = 340.0
    rig["floor_ring"].data.materials.clear()
    rig["floor_ring"].data.materials.append(rig["amber_em"])

    cam, tgt = pe.create_camera(
        "Cam_Cover_S010", location=(0.0, -4.65, 1.58), target=(0.0, -0.25, 1.34), lens=28.0, dof_fstop=2.8
    )
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_9x16(scene)


# ==============================================================================
# SET B: MESA DE JUNTAS CARMESI / CONTAGIO EN CADENA (SHOTS 02, 03, 04)
# ==============================================================================
def build_stage_boardroom_contagion_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S10BdFloor", (0.015, 0.016, 0.028, 1.0), roughness=0.22, specular=0.76)
    table_mat = pe.make_pbr_material("Mat_S10Table", (0.035, 0.042, 0.062, 1.0), roughness=0.24, metallic=0.65)
    red_em = pe.make_emissive_material("Mat_S10BdRed", pe.PALETTE["red_alert"], strength=7.5)
    amber_em = pe.make_emissive_material("Mat_S10BdAmber", pe.PALETTE["amber"], strength=6.5)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Mesa de juntas obsidiana alargada
    pe.add_box("BoardTable", size=(3.4, 1.05, 0.80), location=(0.0, 0.35, 0.40), mat=table_mat, bevel=0.02)

    # Carril rojo de contagio que corre a lo largo de la mesa (pivote en extremo izquierdo X=-1.6)
    piv_rail = make_pivot("Piv_RedWaveRail", (-1.6, 0.35, 0.82))
    pe.add_box("RedWaveRail", size=(3.2, 0.10, 0.03), location=(1.6, 0.0, 0.0), mat=red_em, bevel=0.0, parent=piv_rail)

    # Haz de "Primera Voz" detras del orador #1 (izquierda)
    pe.add_box("FirstVoicePillar", size=(0.08, 0.08, 3.2), location=(-1.45, 1.55, 1.6), mat=red_em, bevel=0.0)

    # 5 ejecutivos de la mesa mirando hacia el centro / Heroe
    for i, cx in enumerate([-1.40, -0.70, 0.0, 0.70, 1.40]):
        pe.create_minimal_character(
            f"Exec_{i}",
            role="highlighted" if i == 0 else "shadow",
            location=(cx, 1.18, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    # Heroe atrapado en el extremo frontal de la sala
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.65, minor_radius=0.028, major_segments=48, minor_segments=12, location=(0.0, -1.25, 0.03)
    )
    trap_ring = bpy.context.active_object
    trap_ring.name = "BoardTrapRing"
    bpy.ops.object.shade_smooth()
    trap_ring.data.materials.append(red_em)

    hero = pe.create_minimal_character(
        "BoardHero",
        role="subject",
        location=(0.0, -1.25, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["amber"],
    )

    pe.add_spot_light("Bd_HeroSpot", location=(0.0, -2.5, 4.0), target=(0.0, -1.25, 1.25), energy=340.0, color=(1.0, 0.76, 0.45), spot_deg=38.0)
    pe.add_area_light("Bd_RedWall", location=(-1.2, 3.2, 2.6), target=(0.0, 0.6, 1.2), energy=420.0, color=(1.0, 0.14, 0.18), size=3.4)
    pe.add_area_light("Bd_RightFill", location=(3.0, -1.0, 2.2), target=(0.0, 0.0, 1.2), energy=200.0, color=(1.0, 0.24, 0.22), size=2.0)

    return {"scene": scene, "hero": hero, "piv_rail": piv_rail, "trap_ring": trap_ring}


def render_boardroom_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["piv_rail"])
    clear_anim(rig["hero"]["root"])
    rig["hero"]["root"].rotation_euler = Euler((0, 0, 0.0), "XYZ")
    rig["piv_rail"].scale = (1.0, 1.0, 1.0)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-2.0, -3.8, 2.0), target=(0.0, 0.5, 1.2), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_trampa_primera_voz":
        # El carril rojo se propaga desde el primer orador a lo largo de toda la mesa!
        rig["piv_rail"].scale = (0.05, 1.0, 1.0)
        rig["piv_rail"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_rail"].scale = (1.0, 1.0, 1.0)
        rig["piv_rail"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.78))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-2.35, -3.45, 2.05), loc2=(1.25, -3.75, 1.82),
            tgt1=(-1.05, 0.85, 1.32), tgt2=(0.45, 0.65, 1.25),
            lens1=28.0, lens2=29.0,
        )
    elif shot_id == "03_todos_asienten":
        # Plano sobre el Heroe ante la fila unanime de 5 ejecutivos carmesi
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.75, -4.45, 2.15), loc2=(-0.35, -3.85, 1.68),
            tgt1=(0.0, 0.35, 1.25), tgt2=(0.0, 0.65, 1.32),
            lens1=27.0, lens2=30.0,
        )
    elif shot_id == "04_amigdala_secuestro":
        # Primer plano tenso frontal al Heroe bajo resplandor rojo con los ejecutivos detras
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(180)), "XYZ")
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.45, -3.95, 1.48), loc2=(0.35, -3.35, 1.54),
            tgt1=(0.0, -1.25, 1.38), tgt2=(0.0, -1.25, 1.44),
            lens1=32.0, lens2=37.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET C: ESTACION DE ANCLAJE PRIVADO & ESCUDO COGNITIVO CYAN (SHOTS 05, 06, 08)
# ==============================================================================
def build_stage_private_anchor_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S10AnFloor", (0.014, 0.024, 0.042, 1.0), roughness=0.20, specular=0.76)
    desk_mat = pe.make_pbr_material("Mat_S10AnDesk", (0.045, 0.06, 0.09, 1.0), roughness=0.28, metallic=0.72)
    shield_mat = pe.make_pbr_material("Mat_S10Shield", (0.05, 0.18, 0.28, 1.0), roughness=0.14, metallic=0.20)
    cyan_em = pe.make_emissive_material("Mat_S10AnCyan", pe.PALETTE["cyan"], strength=7.2)
    amber_em = pe.make_emissive_material("Mat_S10AnAmber", pe.PALETTE["amber"], strength=6.8)
    red_em = pe.make_emissive_material("Mat_S10AnRed", pe.PALETTE["red_alert"], strength=6.8)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    for k in range(-4, 5):
        pe.add_box(f"AGridX_{k}", size=(8.0, 0.018, 0.008), location=(0, k * 0.85, 0.005), mat=cyan_em, bevel=0.0)
        pe.add_box(f"AGridY_{k}", size=(0.018, 8.0, 0.008), location=(k * 0.85, 0, 0.005), mat=cyan_em, bevel=0.0)

    # Escritorio de anclaje + Bloc holografico de "3 palabras"
    pe.add_box("AnchorDesk", size=(1.35, 0.65, 0.90), location=(0.0, -0.25, 0.45), mat=desk_mat, bevel=0.02)
    pe.add_box("NotePadBase", size=(0.56, 0.38, 0.03), location=(0.0, -0.25, 0.92), mat=cyan_em, bevel=0.005)

    # 3 lineas flotantes de texto simbolico ("3 palabras") sobre el bloc, montadas en pivote
    piv_lines = make_pivot("Piv_NoteHolo", (0.0, -0.25, 1.05))
    pe.add_box("HoloLine1", size=(0.48, 0.03, 0.05), location=(0.0, 0.0, 0.08), mat=amber_em, bevel=0.0, parent=piv_lines)
    pe.add_box("HoloLine2", size=(0.40, 0.03, 0.05), location=(-0.04, 0.0, 0.22), mat=cyan_em, bevel=0.0, parent=piv_lines)
    pe.add_box("HoloLine3", size=(0.44, 0.03, 0.05), location=(0.02, 0.0, 0.36), mat=amber_em, bevel=0.0, parent=piv_lines)

    # Heroe frente al escritorio
    hero = pe.create_minimal_character(
        "AnchorHero",
        role="subject",
        location=(0.0, -0.95, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["cyan"],
    )

    # Escudo cognitivo vertical entre el escritorio y las siluetas rojas (Shot 08)
    piv_shield = make_pivot("Piv_CogShield", (0.0, 0.42, 0.0))
    pe.add_box("ShieldGlass", size=(2.25, 0.06, 2.35), location=(0.0, 0.0, 1.18), mat=shield_mat, bevel=0.01, parent=piv_shield)
    pe.add_box("ShieldTop", size=(2.30, 0.08, 0.06), location=(0.0, 0.0, 2.36), mat=cyan_em, bevel=0.0, parent=piv_shield)
    pe.add_box("ShieldLeft", size=(0.06, 0.08, 2.36), location=(-1.12, 0.0, 1.18), mat=cyan_em, bevel=0.0, parent=piv_shield)
    pe.add_box("ShieldRight", size=(0.06, 0.08, 2.36), location=(1.12, 0.0, 1.18), mat=cyan_em, bevel=0.0, parent=piv_shield)

    for i, cx in enumerate([-1.35, -0.45, 0.45, 1.35]):
        pe.create_minimal_character(
            f"ExtCrowd_{i}",
            role="shadow",
            location=(cx, 1.75, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    pe.add_spot_light("An_HeroSpot", location=(0.0, -2.5, 4.0), target=(0.0, -0.6, 1.2), energy=360.0, color=(0.24, 0.88, 1.0), spot_deg=42.0)
    pe.add_area_light("An_AmberGlow", location=(0.0, -0.25, 2.2), target=(0.0, -0.25, 1.0), energy=260.0, color=(1.0, 0.78, 0.35), size=1.4)
    pe.add_area_light("An_BackRed", location=(0.0, 3.2, 2.4), target=(0.0, 1.6, 1.2), energy=300.0, color=(1.0, 0.16, 0.18), size=3.0)

    return {"scene": scene, "hero": hero, "piv_lines": piv_lines, "piv_shield": piv_shield}


def render_private_anchor_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["piv_lines"])
    clear_anim(rig["piv_shield"])
    clear_anim(rig["hero"]["root"])
    rig["hero"]["root"].rotation_euler = Euler((0, 0, 0.0), "XYZ")
    rig["piv_lines"].scale = (1.0, 1.0, 1.0)
    rig["piv_shield"].scale = (0.001, 0.001, 0.001)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(1.2, -3.8, 1.8), target=(0.0, -0.4, 1.2), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "05_paso1_anota_primero":
        # Las 3 lineas holograficas emergen del bloc mientras la camara orbita suavemente!
        rig["piv_lines"].scale = (1.0, 1.0, 0.05)
        rig["piv_lines"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_lines"].scale = (1.0, 1.0, 1.0)
        rig["piv_lines"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.65))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.45, -3.55, 1.98), loc2=(-0.85, -3.35, 1.68),
            tgt1=(0.0, -0.35, 1.22), tgt2=(0.0, -0.30, 1.26),
            lens1=28.0, lens2=31.0,
        )
    elif shot_id == "06_una_palabra_basta":
        # Plano 3/4 frontal mostrando el rostro concentrado del Heroe y el bloc brillante
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(150)), "XYZ")
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.55, -3.25, 1.62), loc2=(1.25, -3.05, 1.54),
            tgt1=(0.0, -0.55, 1.32), tgt2=(0.0, -0.45, 1.28),
            lens1=30.0, lens2=34.0,
        )
    elif shot_id == "08_por_que_funciona":
        # El escudo cognitivo cyan sube bloqueando las miradas rojas del fondo!
        rig["piv_shield"].scale = (1.0, 1.0, 0.05)
        rig["piv_shield"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_shield"].scale = (1.0, 1.0, 1.0)
        rig["piv_shield"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.55))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.25, -3.85, 1.82), loc2=(1.15, -3.65, 1.62),
            tgt1=(0.0, 0.05, 1.28), tgt2=(0.0, 0.10, 1.28),
            lens1=28.0, lens2=30.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET D: GRAFICA 3D -66% & ONDA CALMA «OTRO ANGULO» (SHOTS 07, 10, 11)
# ==============================================================================
def build_stage_chart_and_wave_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S10CWFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    base_mat = pe.make_pbr_material("Mat_S10CWBase", (0.045, 0.06, 0.09, 1.0), roughness=0.28, metallic=0.72)
    red_em = pe.make_emissive_material("Mat_S10CWRed", pe.PALETTE["red_alert"], strength=7.0)
    em_em = pe.make_emissive_material("Mat_S10CWEm", pe.PALETTE["emerald"], strength=7.2)
    cyan_em = pe.make_emissive_material("Mat_S10CWCyan", pe.PALETTE["cyan"], strength=7.0)
    amber_em = pe.make_emissive_material("Mat_S10CWAmber", pe.PALETTE["amber"], strength=6.5)

    pe.add_box("Floor", size=(28, 24, 0.1), location=(4.0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # --- SUB-ESCENA 1 (X = 0): Grafica 3D de Desplome -66% (Shot 07) ---
    for k in range(-3, 4):
        pe.add_box(f"CGridX_{k}", size=(6.0, 0.018, 0.008), location=(0, k * 0.85, 0.005), mat=cyan_em, bevel=0.0)
        pe.add_box(f"CGridY_{k}", size=(0.018, 6.0, 0.008), location=(k * 0.85, 0, 0.005), mat=cyan_em, bevel=0.0)

    pe.add_box("ChartBase", size=(2.35, 0.95, 0.16), location=(0.0, 0.0, 0.08), mat=base_mat, bevel=0.02)
    for h in [0.85, 1.65, 2.45]:
        pe.add_box(f"CRef_{h}", size=(2.25, 0.02, 0.02), location=(0.0, 0.35, h + 0.16), mat=amber_em, bevel=0.0)

    piv_bar_no = make_pivot("Piv_BarNoAnchor", (-0.55, 0.0, 0.16))
    pe.add_box("BarNoAnchor", size=(0.56, 0.56, 2.55), location=(0.0, 0.0, 1.275), mat=red_em, bevel=0.02, parent=piv_bar_no)

    piv_bar_yes = make_pivot("Piv_BarAnchored", (0.55, 0.0, 0.16))
    pe.add_box("BarAnchored", size=(0.56, 0.56, 2.55), location=(0.0, 0.0, 1.275), mat=em_em, bevel=0.02, parent=piv_bar_yes)

    pe.add_spot_light("CW_ChartSpot", location=(0.0, -3.5, 4.2), target=(0.0, 0.0, 1.3), energy=340.0, color=(0.85, 0.95, 1.0), spot_deg=48.0)

    # --- SUB-ESCENA 2 (X = +9.0): Onda Calma «Otro Angulo» (Shots 10, 11) ---
    wx = 9.0
    wave_hero = pe.create_minimal_character(
        "WaveHero",
        role="subject",
        location=(wx, -0.95, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["emerald"],
    )

    # 3 ondas concentricas esmeralda-cyan que se expanden suavemente desde el Heroe
    wave_pivs = []
    for idx, mat in enumerate([em_em, cyan_em, amber_em]):
        wp = make_pivot(f"Piv_SpeechWave_{idx}", (wx, -0.95, 0.05 + idx * 0.04))
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.55, minor_radius=0.024, major_segments=52, minor_segments=10, location=(0.0, 0.0, 0.0)
        )
        wr = bpy.context.active_object
        wr.name = f"SpeechWave_{idx}"
        wr.parent = wp
        bpy.ops.object.shade_smooth()
        wr.data.materials.append(mat)
        wave_pivs.append(wp)

    # 5 siluetas en arco suave escuchando con acento cyan/esmeralda calmado (cero choque)
    arc_coords = [(-1.55, 0.85, -145), (-0.82, 1.35, -162), (0.0, 1.55, 180), (0.82, 1.35, 162), (1.55, 0.85, 145)]
    for i, (dx, cy, rz) in enumerate(arc_coords):
        pe.create_minimal_character(
            f"Listener_{i}",
            role="highlighted" if i in (1, 3) else "shadow",
            location=(wx + dx, cy, 0.0),
            rotation_z=math.radians(rz),
            pose="standing",
            expression="neutral",
            accent_color=pe.PALETTE["cyan"] if i % 2 == 0 else pe.PALETTE["emerald"],
        )

    pe.add_spot_light("CW_WaveHero", location=(wx, -2.5, 4.1), target=(wx, -0.95, 1.25), energy=360.0, color=(0.20, 0.96, 0.72), spot_deg=42.0)
    pe.add_area_light("CW_WaveBack", location=(wx, 3.0, 2.5), target=(wx, 0.8, 1.2), energy=380.0, color=(0.14, 0.88, 1.0), size=3.4)

    return {
        "scene": scene,
        "piv_bar_yes": piv_bar_yes,
        "wave_hero": wave_hero,
        "wave_pivs": wave_pivs,
        "wx": wx,
    }


def render_chart_wave_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["piv_bar_yes"])
    clear_anim(rig["wave_hero"]["root"])
    for wp in rig["wave_pivs"]:
        clear_anim(wp)
        wp.scale = (1.0, 1.0, 1.0)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0.0, -4.8, 1.9), target=(0.0, 0.0, 1.3), lens=28.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "07_ciencia_asch_privado":
        rig["piv_bar_yes"].scale = (1.0, 1.0, 1.0)
        rig["piv_bar_yes"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_bar_yes"].scale = (1.0, 1.0, 0.33)
        rig["piv_bar_yes"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.62))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.85, -4.85, 1.95), loc2=(0.55, -4.35, 1.58),
            tgt1=(0.0, 0.0, 1.35), tgt2=(0.12, 0.0, 1.18),
            lens1=28.0, lens2=31.0,
        )
    elif shot_id == "10_paso3_frase_calma":
        wx = rig["wx"]
        rig["wave_hero"]["root"].rotation_euler = Euler((0, 0, 0.0), "XYZ")
        # 3 ondas calmas se expanden progresivamente desde el Heroe hacia el grupo!
        for idx, wp in enumerate(rig["wave_pivs"]):
            start_s = 0.65 + idx * 0.25
            end_s = 2.6 + idx * 1.1
            wp.scale = (start_s, start_s, 1.0)
            wp.keyframe_insert(data_path="scale", frame=1)
            wp.scale = (end_s, end_s, 1.0)
            wp.keyframe_insert(data_path="scale", frame=n_frames)

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(wx - 0.95, -4.45, 2.25), loc2=(wx + 0.65, -3.85, 1.72),
            tgt1=(wx, 0.15, 1.22), tgt2=(wx, 0.55, 1.32),
            lens1=27.0, lens2=30.0,
        )
    elif shot_id == "11_no_atacas_abres":
        wx = rig["wx"]
        rig["wave_hero"]["root"].rotation_euler = Euler((0, 0, math.radians(180)), "XYZ")
        for idx, wp in enumerate(rig["wave_pivs"]):
            s0 = 1.2 + idx * 0.85
            s1 = 2.4 + idx * 1.05
            wp.scale = (s0, s0, 1.0)
            wp.keyframe_insert(data_path="scale", frame=1)
            wp.scale = (s1, s1, 1.0)
            wp.keyframe_insert(data_path="scale", frame=n_frames)

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(wx + 0.45, -4.15, 1.56), loc2=(wx - 0.45, -3.55, 1.58),
            tgt1=(wx, -0.85, 1.36), tgt2=(wx, -0.85, 1.40),
            lens1=29.0, lens2=33.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ORQUESTADOR PRINCIPAL S-010
# ==============================================================================
def main():
    only_shots, force, skip_cover = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shot_map = {s["id"]: s for s in manifest["shots"]}

    def should_render(sid):
        if only_shots and sid not in only_shots:
            return False
        out_p = os.path.join(OUT_DIR, f"{sid}.mp4")
        if not force and os.path.exists(out_p) and os.path.getsize(out_p) > 10_000:
            print(f"[SKIP] {sid}.mp4 ya existe", flush=True)
            return False
        return True

    t_global = time.time()

    # SET A: Arena Cronometro 3s + Cover HD
    set_a = ["01_hook_truco_3seg_open", "09_paso2_pausa_3_seg", "12_efecto_domino_aliados", "13_probar_proxima_reunion", "14_cierre_loop_close"]
    need_cover = (not skip_cover) and (force or not os.path.exists(os.path.join(OUT_DIR, "cover_raw_9x16.png")))
    if any(should_render(s) for s in set_a) or need_cover:
        rig_a = build_stage_chrono_arena_9x16()
        for sid in set_a:
            if should_render(sid):
                render_chrono_shot(rig_a, sid, shot_map[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s010(rig_a)

    # SET B: Mesa de Juntas Carmesi
    set_b = ["02_trampa_primera_voz", "03_todos_asienten", "04_amigdala_secuestro"]
    if any(should_render(s) for s in set_b):
        rig_b = build_stage_boardroom_contagion_9x16()
        for sid in set_b:
            if should_render(sid):
                render_boardroom_shot(rig_b, sid, shot_map[sid]["blenderFrames24"])

    # SET C: Estacion de Anclaje Privado & Escudo Cyan
    set_c = ["05_paso1_anota_primero", "06_una_palabra_basta", "08_por_que_funciona"]
    if any(should_render(s) for s in set_c):
        rig_c = build_stage_private_anchor_9x16()
        for sid in set_c:
            if should_render(sid):
                render_private_anchor_shot(rig_c, sid, shot_map[sid]["blenderFrames24"])

    # SET D: Grafica 3D -66% & Onda Calma
    set_d = ["07_ciencia_asch_privado", "10_paso3_frase_calma", "11_no_atacas_abres"]
    if any(should_render(s) for s in set_d):
        rig_d = build_stage_chart_and_wave_9x16()
        for sid in set_d:
            if should_render(sid):
                render_chart_wave_shot(rig_d, sid, shot_map[sid]["blenderFrames24"])

    print(f"\n[FIN S-010 BLENDER] Tiempo total: {(time.time() - t_global)/60:.2f} min", flush=True)


if __name__ == "__main__":
    main()
