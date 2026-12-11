# -*- coding: utf-8 -*-
"""
render_s005_bata_blanca.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE)
para el Short S-005 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"El truco de la bata blanca que duplicó la obediencia (y sigue activo hoy)"

Caracteristicas:
- Lee src/shorts/s005/s005_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_bata_open
  en la Galeria del Pedestal de la Bata Blanca.
- 5 escenarios Noir distintos (14 planos): Pedestal de la Bata Blanca, Laboratorio Yale 1961,
  Comparativa Bata vs Ropa Comun, Grafica 3D de Desplome 65% -> 20% y Galeria de Simbolos Modernos.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s005", "s005_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s005")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (-1.12, -2.18, 1.38)
LOOP_CAM_TGT = (0.0, 0.0, 1.24)
LOOP_LENS = 44.0
LOOP_DOF = 2.8
LOOP_AUTH_HEAD = (math.radians(3), 0.0, math.radians(-10))
LOOP_RING_ROT = (0.0, 0.0, 0.0)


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
# ESCENARIO A: PEDESTAL DE LA BATA BLANCA (SHOTS 01, 07, 08, 14 + COVER)
# ==============================================================================
def build_stage_white_coat_gallery():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_GalFloor", (0.014, 0.020, 0.036, 1.0), roughness=0.20, specular=0.78)
    ped_mat = pe.make_pbr_material("Mat_GalPed", (0.05, 0.065, 0.095, 1.0), roughness=0.24, metallic=0.80)
    cyan_em = pe.make_emissive_material("Mat_GalCyan", pe.PALETTE["cyan"], strength=7.0)
    amber_em = pe.make_emissive_material("Mat_GalAmber", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_GalRed", pe.PALETTE["red_alert"], strength=6.5)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Pedestal circular escalonado con anillos luminosos
    pe.add_cylinder("PedBase1", radius=1.10, depth=0.12, location=(0, 0, 0.06), mat=ped_mat)
    pe.add_cylinder("PedBase2", radius=0.76, depth=0.24, location=(0, 0, 0.18), mat=ped_mat)
    pe.add_cylinder("PedGlowRing", radius=0.80, depth=0.03, location=(0, 0, 0.30), mat=cyan_em)

    # Arco luminoso detras del pedestal
    for side, sx in (("L", -1.45), ("R", 1.45)):
        pe.add_box(f"GalPillar_{side}", size=(0.18, 0.18, 3.8), location=(sx, 1.4, 1.9), mat=ped_mat, bevel=0.015)
        pe.add_box(f"GalStrip_{side}", size=(0.035, 0.035, 3.6), location=(sx * 0.92, 1.32, 1.85), mat=amber_em, bevel=0.0)

    # Figura heroica de Autoridad en Bata Blanca sobre el pedestal (Z=0.30)
    auth = pe.create_minimal_character(
        name="HeroCoatAuth",
        role="authority",
        location=(0.0, 0.0, 0.30),
        rotation_z=math.radians(180),
        pose="clipboard",
        expression="authoritative",
    )

    # Anillo flotante de sesgo de autoridad alrededor del pedestal
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.92,
        minor_radius=0.016,
        major_segments=48,
        minor_segments=12,
        location=(0, 0, 1.35),
        rotation=(math.radians(16), math.radians(-12), 0),
    )
    halo = bpy.context.active_object
    halo.name = "AuthorityHalo"
    bpy.ops.object.shade_smooth()
    halo.data.materials.append(cyan_em)

    # Haz vertical clinico sobre la bata
    pe.add_cylinder("CrownBeam", radius=0.032, depth=2.6, location=(0, 0, 3.15), mat=cyan_em)

    spot_top = pe.add_spot_light("Gal_TopClinical", location=(0, -0.5, 4.4), target=(0, 0, 1.3), energy=480.0, color=(0.82, 0.94, 1.0), spot_deg=44.0)
    rim_amber = pe.add_area_light("Gal_RimAmber", location=(-2.4, 1.5, 2.2), target=(0, 0, 1.3), energy=220.0, color=(1.0, 0.68, 0.24), size=1.8)
    rim_red = pe.add_area_light("Gal_RimRed", location=(2.4, 1.2, 1.8), target=(0, 0, 1.2), energy=190.0, color=(1.0, 0.16, 0.14), size=1.6)
    pe.add_area_light("Gal_FrontFill", location=(0, -2.8, 1.6), target=(0, 0, 1.3), energy=85.0, color=(0.45, 0.72, 1.0), size=2.0)

    return {"scene": scene, "auth": auth, "halo": halo, "spot_top": spot_top, "rim_amber": rim_amber, "rim_red": rim_red}


def reset_white_coat_rig(rig):
    for obj in [rig["auth"]["head"], rig["halo"], rig["spot_top"].data]:
        clear_anim(obj)
    rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
    rig["halo"].rotation_euler = Euler((math.radians(16), math.radians(-12), 0), "XYZ")
    rig["spot_top"].data.energy = 480.0


def render_white_coat_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    reset_white_coat_rig(rig)
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_bata_open":
        # BUCLE INICIO: Frame 1 == EXACTAMENTE LOOP_CAM_LOC / LOOP_AUTH_HEAD / LOOP_RING_ROT!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.45, -1.78, 1.62),
            tgt1=LOOP_CAM_TGT, tgt2=(0.0, 0.0, 1.56),
            lens1=LOOP_LENS, lens2=52.0,
        )
        rig["auth"]["head"].rotation_euler = Euler(LOOP_AUTH_HEAD, "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["auth"]["head"].rotation_euler = Euler((math.radians(1), 0, math.radians(10)), "XYZ")
        rig["auth"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "07_no_obedecian_razon":
        # Contrapicado tenso recorriendo las solapas blancas, corbata cian y portapapeles
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.72, -1.45, 0.96), loc2=(-0.52, -1.35, 1.66),
            tgt1=(0.0, 0.0, 1.12), tgt2=(0.0, 0.0, 1.54),
            lens1=48.0, lens2=56.0,
        )

    elif shot_id == "08_atajo_cerebral_evolutivo":
        # Orbita alta mientras el anillo cian de sesgo de autoridad gira hipnoticamente
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.75, -1.75, 2.25), loc2=(1.65, -1.75, 1.85),
            tgt1=(0, 0, 1.35), tgt2=(0, 0, 1.40),
            lens1=40.0, lens2=46.0,
        )
        rig["halo"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["halo"].rotation_euler = Euler((math.radians(-22), math.radians(24), math.radians(160)), "XYZ")
        rig["halo"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "14_cierre_loop_close":
        # BUCLE CIERRE: Desciende desde plano abierto y aterriza EXACTO en LOOP_CAM_LOC en end_f!
        end_f = max(3, n_frames - 2)
        cam.location = Vector((1.25, -2.85, 2.10))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.0, 0.0, 1.15))
        tgt.keyframe_insert(data_path="location", frame=1)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=end_f)
        tgt.location = Vector(LOOP_CAM_TGT)
        tgt.keyframe_insert(data_path="location", frame=n_frames)

        cam.data.lens = 36.0
        cam.data.keyframe_insert(data_path="lens", frame=1)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=end_f)
        cam.data.lens = LOOP_LENS
        cam.data.keyframe_insert(data_path="lens", frame=n_frames)

        rig["auth"]["head"].rotation_euler = Euler((math.radians(8), 0, math.radians(14)), "XYZ")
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


def render_cover_s005_9x16(rig):
    scene = rig["scene"]
    reset_white_coat_rig(rig)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.eevee.taa_render_samples = 24
    scene.eevee.use_ssr = True
    scene.render.image_settings.file_format = "PNG"

    cam, _ = pe.create_camera("Cam_Cover_S005", location=(-0.95, -2.35, 1.32), target=(0.0, 0.0, 1.28), lens=40.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time() - t0:.2f}s")


# ==============================================================================
# ESCENARIO B: LABORATORIO YALE 1961 (SHOTS 02, 03, 11)
# ==============================================================================
def build_stage_yale_s005():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_Floor", pe.PALETTE["floor_slate"], roughness=0.30, specular=0.65, bump_scale=12.0, bump_strength=0.04)
    wall_mat = pe.make_pbr_material("Mat_Wall", pe.PALETTE["wall_noir"], roughness=0.65, bump_scale=8.0, bump_strength=0.05)
    desk_mat = pe.make_pbr_material("Mat_Desk", pe.PALETTE["desk_wood"], roughness=0.36, bump_scale=18.0, bump_strength=0.04)
    metal_mat = pe.make_pbr_material("Mat_ConsoleMetal", pe.PALETTE["metal_dark"], roughness=0.26, metallic=0.78)
    trim_mat = pe.make_pbr_material("Mat_MetalTrim", pe.PALETTE["metal_brushed"], roughness=0.22, metallic=0.90)
    cyan_em = pe.make_emissive_material("Mat_CyanGlow", pe.PALETTE["cyan"], strength=5.5)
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
    for i in range(12):
        sx = -0.58 + i * 0.086
        col = pe.PALETTE["cyan"] if i < 4 else (pe.PALETTE["amber"] if i < 8 else pe.PALETTE["red_alert"])
        led_mat = pe.make_emissive_material(f"Mat_Led_{i}", col, strength=6.0 if i < 8 else 9.5)
        pe.add_box(f"Switch_{i}", size=(0.020, 0.020, 0.085), location=(sx, 0.43, 1.11), rotation=(math.radians(-28 if i < 8 else 24), 0, 0), mat=trim_mat, bevel=0.003)
        pe.add_sphere(f"Led_{i}", radius=0.016, location=(sx, 0.535, 1.138), mat=led_mat, segments=14, rings=10)

    pe.add_cylinder("DangerButtonRed", radius=0.044, depth=0.048, location=(0.40, 0.365, 1.108), rotation=(math.radians(-18), 0, 0), mat=red_em)
    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    subj = pe.create_minimal_character("Sujeto", role="subject", location=(-0.15, -0.28, 0.0), rotation_z=math.radians(4), pose="seated_console", expression="tense")
    auth = pe.create_minimal_character("Autoridad", role="authority", location=(0.82, 0.05, 0.0), rotation_z=math.radians(65), pose="clipboard", expression="authoritative")

    pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=280.0, color=(1.0, 0.74, 0.38), spot_deg=64.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=190.0, color=(0.18, 0.72, 1.0), size=1.8)
    pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=175.0, color=(0.45, 0.82, 1.0), size=1.4)
    pe.add_area_light("Bounce_Red_Console", location=(0.38, 0.35, 1.25), target=(-0.10, -0.10, 1.18), energy=45.0, color=(1.0, 0.14, 0.10), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.0, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=40.0, color=(0.35, 0.50, 0.72), size=2.4)

    return {"scene": scene, "subj": subj, "auth": auth}


def render_yale_shot_s005(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["subj"]["head"])
    clear_anim(rig["auth"]["head"])
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-1.5, -1.8, 1.5), target=(0.2, 0.2, 1.2), lens=38.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_variacion_secreta_milgram":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.85, -1.95, 1.78), loc2=(-1.18, -1.52, 1.42),
            tgt1=(0.22, 0.24, 1.16), tgt2=(0.32, 0.20, 1.20),
            lens1=32.0, lens2=38.0,
        )
    elif shot_id == "03_con_bata_65pct":
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.22, 0.78, 1.20), loc2=(-0.08, 0.66, 1.44),
            tgt1=(0.82, 0.05, 1.32), tgt2=(0.82, 0.05, 1.46),
            lens1=38.0, lens2=46.0,
        )
    elif shot_id == "11_ejemplo_cotidiano_falso_experto":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.98, -1.25, 1.18), loc2=(-0.66, -0.88, 1.32),
            tgt1=(0.68, 0.08, 1.42), tgt2=(0.78, 0.05, 1.50),
            lens1=34.0, lens2=44.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(4), 0, 0), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(18), 0, 0), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.5))
        rig["subj"]["head"].rotation_euler = Euler((math.radians(6), 0, 0), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C: COMPARATIVA VESTUARIO (BATA BLANCA VS PERSONA COMUN) (SHOTS 04, 05, 12)
# ==============================================================================
def build_stage_wardrobe_split():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_SplitFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.75)
    ped_mat = pe.make_pbr_material("Mat_SplitPed", (0.05, 0.065, 0.095, 1.0), roughness=0.26, metallic=0.75)
    cyan_em = pe.make_emissive_material("Mat_SplitCyan", pe.PALETTE["cyan"], strength=7.0)
    amber_em = pe.make_emissive_material("Mat_SplitAmber", pe.PALETTE["amber"], strength=7.5)
    white_em = pe.make_emissive_material("Mat_SplitWhite", (0.90, 0.96, 1.0, 1.0), strength=5.5)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("CenterDivider", size=(0.03, 0.03, 3.6), location=(0, 0.35, 1.8), mat=white_em, bevel=0.0)

    # IZQUIERDA (-1.05): Autoridad con bata blanca + gafas cian
    pe.add_cylinder("PedL", radius=0.55, depth=0.14, location=(-1.05, 0, 0.07), mat=ped_mat)
    pe.add_cylinder("PedLGlow", radius=0.58, depth=0.03, location=(-1.05, 0, 0.14), mat=cyan_em)
    pe.create_minimal_character("SplitAuth", role="authority", location=(-1.05, 0, 0.14), rotation_z=math.radians(180), pose="clipboard", expression="authoritative")

    # DERECHA (+1.05): Persona comun con ropa normal (sin bata ni gafas!)
    pe.add_cylinder("PedR", radius=0.55, depth=0.14, location=(1.05, 0, 0.07), mat=ped_mat)
    pe.add_cylinder("PedRGlow", radius=0.58, depth=0.03, location=(1.05, 0, 0.14), mat=amber_em)
    pe.create_minimal_character("SplitPlain", role="subject", location=(1.05, 0, 0.14), rotation_z=math.radians(180), pose="standing", expression="neutral")

    # Esfera dorada "EL MENSAJE" (usada en Shot 12 para separar el mensaje de quien lo dice!)
    msg_orb = pe.add_sphere("TruthOrb", radius=0.22, location=(0.0, -0.75, 1.32), mat=amber_em)

    pe.add_spot_light("Ward_LeftSpot", location=(-1.2, -1.8, 3.6), target=(-1.05, 0, 1.2), energy=420.0, color=(0.75, 0.92, 1.0), spot_deg=44.0)
    pe.add_spot_light("Ward_RightSpot", location=(1.2, -1.8, 3.6), target=(1.05, 0, 1.2), energy=260.0, color=(1.0, 0.76, 0.42), spot_deg=44.0)

    return {"scene": scene, "msg_orb": msg_orb}


def render_wardrobe_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["msg_orb"])
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -3.5, 1.4), target=(0, 0, 1.2), lens=38.0, dof_fstop=2.8)
    scene.camera = cam

    if shot_id == "04_cambio_de_ropa_comun":
        rig["msg_orb"].scale = (0.001, 0.001, 0.001)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.55, -5.45, 1.50), loc2=(0.55, -5.15, 1.42),
            tgt1=(-0.15, 0, 1.18), tgt2=(0.15, 0, 1.18),
            lens1=30.0, lens2=31.0,
        )
    elif shot_id == "05_mismas_ordenes_sin_bata":
        rig["msg_orb"].scale = (0.001, 0.001, 0.001)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.45, -2.05, 1.38), loc2=(2.05, -1.95, 1.48),
            tgt1=(1.05, 0, 1.28), tgt2=(1.05, 0, 1.34),
            lens1=44.0, lens2=52.0,
        )
    elif shot_id == "12_como_protegerte_separa":
        # El mensaje (orbe dorado) se eleva y separa limpiamente al frente con ambos personajes visibles detras!
        rig["msg_orb"].scale = (1.0, 1.0, 1.0)
        rig["msg_orb"].location = Vector((-0.55, -0.55, 1.18))
        rig["msg_orb"].keyframe_insert(data_path="location", frame=1)
        rig["msg_orb"].location = Vector((0.0, -1.25, 1.35))
        rig["msg_orb"].keyframe_insert(data_path="location", frame=n_frames)
        cam.data.dof.aperture_fstop = 2.8
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.85, -4.85, 1.55), loc2=(0.85, -4.45, 1.45),
            tgt1=(0.0, -0.35, 1.22), tgt2=(0.0, -0.65, 1.30),
            lens1=30.0, lens2=33.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO D: GRAFICA 3D DE DESPLOME 65% -> 20% (SHOTS 06, 13)
# ==============================================================================
def build_stage_drop_chart():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_DropFloor", (0.016, 0.024, 0.040, 1.0), roughness=0.22, specular=0.76)
    plinth_mat = pe.make_pbr_material("Mat_DropPlinth", (0.05, 0.07, 0.11, 1.0), roughness=0.26, metallic=0.70)
    grid_em = pe.make_emissive_material("Mat_DropGrid", pe.PALETTE["cyan"], strength=2.0)
    red_bar = pe.make_pbr_material("Mat_DropRed", pe.PALETTE["red_alert"], roughness=0.20, emission_color=pe.PALETTE["red_alert"], emission_strength=4.2)
    cyan_bar = pe.make_pbr_material("Mat_DropCyan", pe.PALETTE["cyan"], roughness=0.20, emission_color=pe.PALETTE["cyan"], emission_strength=4.0)
    amber_line = pe.make_emissive_material("Mat_DropLine", pe.PALETTE["amber"], strength=4.8)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    for g in range(-4, 5):
        pe.add_box(f"GX_{g}", size=(8.0, 0.012, 0.006), location=(0, g * 0.8, 0.004), mat=grid_em, bevel=0.0)
        pe.add_box(f"GY_{g}", size=(0.012, 8.0, 0.006), location=(g * 0.8, 0, 0.004), mat=grid_em, bevel=0.0)

    pe.add_box("Plinth", size=(3.4, 1.4, 0.14), location=(0, 0, 0.07), mat=plinth_mat, bevel=0.02)
    for lv in (0.65, 1.30, 1.95, 2.60):
        pe.add_box(f"RefLine_{lv}", size=(3.0, 0.015, 0.015), location=(0, 0.65, 0.14 + lv), mat=amber_line, bevel=0.0)

    # Barra izquierda (65% con bata blanca)
    piv_l = bpy.data.objects.new("Piv_Bar65", None)
    bpy.context.scene.collection.objects.link(piv_l)
    piv_l.location = (-0.75, 0, 0.14)
    b65 = pe.add_box("Bar_65", size=(0.66, 0.66, 1.0), location=(0, 0, 0.5), mat=red_bar, bevel=0.02, parent=piv_l)

    # Barra derecha (desplome 65% -> 20% sin bata!)
    piv_r = bpy.data.objects.new("Piv_Bar20", None)
    bpy.context.scene.collection.objects.link(piv_r)
    piv_r.location = (0.75, 0, 0.14)
    b20 = pe.add_box("Bar_20", size=(0.66, 0.66, 1.0), location=(0, 0, 0.5), mat=cyan_bar, bevel=0.02, parent=piv_r)

    pe.add_spot_light("Drop_Key", location=(-1.5, -3.0, 4.5), target=(0, 0, 1.4), energy=320.0, color=(0.95, 0.85, 0.72), spot_deg=58.0)
    pe.add_area_light("Drop_RimRed", location=(-2.4, 1.4, 2.6), target=(-0.75, 0, 1.6), energy=260.0, color=(1.0, 0.14, 0.14), size=1.8)
    pe.add_area_light("Drop_RimCyan", location=(2.4, 1.4, 2.2), target=(0.75, 0, 1.0), energy=240.0, color=(0.14, 0.74, 1.0), size=1.8)

    return {"scene": scene, "piv_l": piv_l, "piv_r": piv_r}


def render_drop_chart_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["piv_l"])
    clear_anim(rig["piv_r"])
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -3.9, 1.5), target=(0, 0, 1.3), lens=36.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "06_desplome_65_a_20":
        # Barra izquierda fija en 65% (2.65m); barra derecha SE DESPLOMA de 2.65m hasta 0.82m (20%)!
        rig["piv_l"].scale = (1.0, 1.0, 2.65)
        rig["piv_r"].scale = (1.0, 1.0, 2.65)
        rig["piv_r"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_r"].scale = (1.0, 1.0, 0.82)
        rig["piv_r"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.52))
        rig["piv_r"].scale = (1.0, 1.0, 0.82)
        rig["piv_r"].keyframe_insert(data_path="scale", frame=n_frames)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.85, -4.85, 2.10), loc2=(0.95, -4.50, 1.25),
            tgt1=(0.0, 0, 1.50), tgt2=(0.05, 0, 1.12),
            lens1=32.0, lens2=34.0,
        )
    elif shot_id == "13_pregunta_sin_disfraz":
        # Rompiendo la ilusion: la barra roja 65% baja al mismo nivel racional que la cian 20%!
        rig["piv_r"].scale = (1.0, 1.0, 0.82)
        rig["piv_l"].scale = (1.0, 1.0, 2.65)
        rig["piv_l"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_l"].scale = (1.0, 1.0, 0.82)
        rig["piv_l"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.6))
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.35, -3.85, 1.95), loc2=(-0.85, -3.65, 1.25),
            tgt1=(0.0, 0, 1.35), tgt2=(0.0, 0, 0.75),
            lens1=36.0, lens2=40.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO E: GALERIA DE SIMBOLOS MODERNOS (UNIFORME, TRAJE, GURUS) (SHOTS 09, 10)
# ==============================================================================
def build_stage_modern_symbols():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_SymFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    ped_mat = pe.make_pbr_material("Mat_SymPed", (0.05, 0.065, 0.095, 1.0), roughness=0.25, metallic=0.80)
    cyan_em = pe.make_emissive_material("Mat_SymCyan", pe.PALETTE["cyan"], strength=6.5)
    amber_em = pe.make_emissive_material("Mat_SymAmber", pe.PALETTE["amber"], strength=7.5)
    red_em = pe.make_emissive_material("Mat_SymRed", pe.PALETTE["red_alert"], strength=7.0)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # 3 pedestales de simbolos de autoridad modernos: Bata (cian) / Traje Ejecutivo (ambar) / Guru con Aro de Luz (rojo)
    for idx, (x, mat, role, accent) in enumerate([
        (-1.65, cyan_em, "authority", pe.PALETTE["cyan"]),
        (0.0, amber_em, "highlighted", pe.PALETTE["amber"]),
        (1.65, red_em, "authority", pe.PALETTE["red_alert"]),
    ]):
        pe.add_box(f"SymPed_{idx}", size=(1.1, 1.1, 0.30), location=(x, 0, 0.15), mat=ped_mat, bevel=0.02)
        pe.add_box(f"SymTrim_{idx}", size=(1.14, 1.14, 0.03), location=(x, 0, 0.30), mat=mat, bevel=0.0)
        pe.create_minimal_character(f"SymChar_{idx}", role=role, location=(x, 0, 0.30), rotation_z=math.radians(180), pose="clipboard" if role == "authority" else "standing", expression="authoritative", accent_color=accent)

    # Gran aro de luz (ring light de redes / anuncios) detras de la figura derecha (+1.65)!
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.85,
        minor_radius=0.032,
        major_segments=48,
        minor_segments=14,
        location=(1.65, 0.55, 1.48),
        rotation=(math.radians(90), 0, 0),
    )
    ring_light = bpy.context.active_object
    ring_light.name = "InfluencerRingLight"
    bpy.ops.object.shade_smooth()
    ring_light.data.materials.append(amber_em)

    pe.add_spot_light("Sym_SpotL", location=(-1.65, -2.0, 3.8), target=(-1.65, 0, 1.3), energy=360.0, color=(0.24, 0.78, 1.0), spot_deg=42.0)
    pe.add_spot_light("Sym_SpotM", location=(0.0, -2.0, 3.8), target=(0.0, 0, 1.3), energy=380.0, color=(1.0, 0.72, 0.28), spot_deg=42.0)
    pe.add_spot_light("Sym_SpotR", location=(1.65, -2.0, 3.8), target=(1.65, 0, 1.3), energy=400.0, color=(1.0, 0.26, 0.22), spot_deg=42.0)

    return {"scene": scene}


def render_symbols_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-2.0, -3.8, 1.5), target=(0, 0, 1.3), lens=36.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "09_traje_uniforme_insignia":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-2.25, -3.75, 1.35), loc2=(1.85, -3.75, 1.55),
            tgt1=(-0.85, 0, 1.25), tgt2=(0.65, 0, 1.35),
            lens1=36.0, lens2=38.0,
        )
    elif shot_id == "10_donde_esta_hoy":
        # Push-in dramatico sobre el "experto de bata blanca" frente al aro de luz de redes y anuncios!
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.75, -2.45, 1.32), loc2=(1.45, -1.85, 1.52),
            tgt1=(1.65, 0.15, 1.38), tgt2=(1.65, 0.15, 1.48),
            lens1=40.0, lens2=50.0,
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

    # 1) Escenario A: Pedestal Bata Blanca + Bucle (01, 07, 08, 14) + Cover HD
    coat_ids = ["01_hook_bata_open", "07_no_obedecian_razon", "08_atajo_cerebral_evolutivo", "14_cierre_loop_close"]
    coat_needed = [sid for sid in coat_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if coat_needed or need_cover:
        rig_c = build_stage_white_coat_gallery()
        for sid in coat_needed:
            render_white_coat_shot(rig_c, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s005_9x16(rig_c)

    # 2) Escenario B: Laboratorio Yale (02, 03, 11)
    yale_ids = ["02_variacion_secreta_milgram", "03_con_bata_65pct", "11_ejemplo_cotidiano_falso_experto"]
    yale_needed = [sid for sid in yale_ids if need_shot(sid)]
    if yale_needed:
        rig_y = build_stage_yale_s005()
        for sid in yale_needed:
            render_yale_shot_s005(rig_y, sid, shots_by_id[sid]["blenderFrames24"])

    # 3) Escenario C: Comparativa Vestuario (04, 05, 12)
    ward_ids = ["04_cambio_de_ropa_comun", "05_mismas_ordenes_sin_bata", "12_como_protegerte_separa"]
    ward_needed = [sid for sid in ward_ids if need_shot(sid)]
    if ward_needed:
        rig_w = build_stage_wardrobe_split()
        for sid in ward_needed:
            render_wardrobe_shot(rig_w, sid, shots_by_id[sid]["blenderFrames24"])

    # 4) Escenario D: Grafica 3D de Desplome 65% -> 20% (06, 13)
    drop_ids = ["06_desplome_65_a_20", "13_pregunta_sin_disfraz"]
    drop_needed = [sid for sid in drop_ids if need_shot(sid)]
    if drop_needed:
        rig_dr = build_stage_drop_chart()
        for sid in drop_needed:
            render_drop_chart_shot(rig_dr, sid, shots_by_id[sid]["blenderFrames24"])

    # 5) Escenario E: Galeria de Simbolos Modernos (09, 10)
    sym_ids = ["09_traje_uniforme_insignia", "10_donde_esta_hoy"]
    sym_needed = [sid for sid in sym_ids if need_shot(sid)]
    if sym_needed:
        rig_s = build_stage_modern_symbols()
        for sid in sym_needed:
            render_symbols_shot(rig_s, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-005 COMPLETADO en {(time.time() - t_global)/60.0:.2f} min ===")


if __name__ == "__main__":
    main()
