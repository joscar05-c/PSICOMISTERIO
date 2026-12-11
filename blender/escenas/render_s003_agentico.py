# -*- coding: utf-8 -*-
"""
render_s003_agentico.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE)
para el Short S-003 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"Estado Agéntico: el interruptor de piloto automático que apaga tu culpa"

Caracteristicas:
- Lee src/shorts/s003/s003_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_interruptor_open
  en la Camara Neuronal del Interruptor 3D.
- 5 escenarios Noir distintos (14 planos): Camara Neuronal, Laboratorio Yale 1961, Dualidad
  Autonomo vs Agentico, Transferencia de Culpa 3D y Fila Corporativa Sincronizada.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s003", "s003_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s003")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (-0.98, -1.92, 1.44)
LOOP_CAM_TGT = (0.0, 0.0, 1.18)
LOOP_LENS = 44.0
LOOP_DOF = 2.6
LOOP_LEVER_X = math.radians(30)  # Palanca arriba (estado inicial antes de activar piloto)
LOOP_RINGS_ROT = [
    (math.radians(20), math.radians(15), 0.0),
    (math.radians(-28), math.radians(38), 0.0),
    (math.radians(50), math.radians(-18), 0.0),
]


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
# ESCENARIO A: CAMARA NEURONAL DEL INTERRUPTOR 3D (SHOTS 01, 06, 13, 14 + COVER)
# ==============================================================================
def build_stage_neural_chamber():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_NeuFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.75)
    porcelain = pe.make_pbr_material("Mat_NeuHead", (0.80, 0.83, 0.90, 1.0), roughness=0.22, coat=0.45)
    dark_metal = pe.make_pbr_material("Mat_NeuMetal", (0.06, 0.08, 0.12, 1.0), roughness=0.22, metallic=0.88)
    trim_mat = pe.make_pbr_material("Mat_NeuTrim", (0.36, 0.40, 0.46, 1.0), roughness=0.18, metallic=0.92)
    cyan_em = pe.make_emissive_material("Mat_NeuCyan", pe.PALETTE["cyan"], strength=7.5)
    amber_em = pe.make_emissive_material("Mat_NeuAmber", pe.PALETTE["amber"], strength=7.5)
    red_em = pe.make_emissive_material("Mat_NeuRed", pe.PALETTE["red_alert"], strength=6.5)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Busto escultorico minimalista central
    pe.add_cylinder("BustBase", radius=0.46, depth=0.16, location=(0, 0, 0.08), mat=dark_metal)
    pe.add_cylinder("BustBaseGlow", radius=0.49, depth=0.03, location=(0, 0, 0.16), mat=cyan_em)
    pe.add_sphere("BustShoulders", radius=0.44, location=(0, 0, 0.42), scale=(1.16, 0.72, 0.58), mat=dark_metal)
    pe.add_cylinder("BustNeck", radius=0.14, depth=0.38, location=(0, 0, 0.68), mat=porcelain)
    pe.add_sphere("BustHead", radius=0.36, location=(0, 0, 1.22), scale=(0.90, 0.96, 1.14), mat=porcelain)

    # 3 anillos neuronales concentricos animables
    rings = []
    for idx, (rad, mat, rot0) in enumerate([
        (0.56, amber_em, LOOP_RINGS_ROT[0]),
        (0.72, cyan_em, LOOP_RINGS_ROT[1]),
        (0.88, red_em, LOOP_RINGS_ROT[2]),
    ]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=rad,
            minor_radius=0.015,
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

    # Pedestal frontal con el INTERRUPTOR 3D protagonista ("PILOTO AUTOMATICO")
    pe.add_box("SwitchPedestal", size=(0.34, 0.24, 0.74), location=(0.0, -0.70, 0.37), mat=dark_metal, bevel=0.015)
    pe.add_box("SwitchPlate", size=(0.28, 0.18, 0.03), location=(0.0, -0.70, 0.75), mat=trim_mat, bevel=0.006)
    pe.add_sphere("LedTopAmber", radius=0.022, location=(-0.09, -0.74, 0.78), mat=amber_em)
    pe.add_sphere("LedBotCyan", radius=0.022, location=(0.09, -0.74, 0.78), mat=cyan_em)

    lever_piv = bpy.data.objects.new("SwitchLeverPivot", None)
    bpy.context.scene.collection.objects.link(lever_piv)
    lever_piv.location = (0.0, -0.70, 0.76)
    lever_piv.rotation_euler = Euler((LOOP_LEVER_X, 0, 0), "XYZ")
    pe.add_cylinder("LeverShaft", radius=0.018, depth=0.22, location=(0, 0, 0.11), mat=trim_mat, parent=lever_piv)
    pe.add_sphere("LeverKnob", radius=0.044, location=(0, 0, 0.23), mat=red_em, parent=lever_piv)

    # Haz vertical de control superior (se activa en modo agentico)
    beam = pe.add_cylinder("ControlBeam", radius=0.036, depth=2.6, location=(0, 0, 2.55), mat=cyan_em)

    # Iluminacion Noir dinamica
    top_cyan = pe.add_spot_light("Neu_TopCyan", location=(0, -0.2, 3.8), target=(0, 0, 1.2), energy=260.0, color=(0.18, 0.74, 1.0), spot_deg=48.0)
    key_warm = pe.add_area_light("Neu_KeyWarm", location=(-2.0, -1.8, 1.8), target=(0, 0, 1.15), energy=210.0, color=(1.0, 0.68, 0.28), size=1.5)
    rim_red = pe.add_area_light("Neu_RimRed", location=(2.0, 1.4, 1.6), target=(0, 0, 1.2), energy=140.0, color=(1.0, 0.16, 0.16), size=1.4)

    return {
        "scene": scene,
        "rings": rings,
        "lever": lever_piv,
        "beam": beam,
        "top_cyan": top_cyan,
        "key_warm": key_warm,
        "rim_red": rim_red,
    }


def reset_neural_rig(rig):
    for obj in [*rig["rings"], rig["lever"], rig["beam"], rig["top_cyan"].data, rig["key_warm"].data, rig["rim_red"].data]:
        clear_anim(obj)
    for idx, r in enumerate(rig["rings"]):
        r.rotation_euler = Euler(LOOP_RINGS_ROT[idx], "XYZ")
    rig["lever"].rotation_euler = Euler((LOOP_LEVER_X, 0, 0), "XYZ")
    rig["beam"].scale = (1.0, 1.0, 1.0)
    rig["top_cyan"].data.energy = 260.0
    rig["key_warm"].data.energy = 210.0
    rig["rim_red"].data.energy = 140.0


def render_neural_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    reset_neural_rig(rig)
    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF)
    scene.camera = cam

    if shot_id == "01_hook_interruptor_open":
        # BUCLE INICIO: Frame 1 == EXACTAMENTE LOOP_CAM_LOC / LOOP_RINGS_ROT / LOOP_LEVER_X!
        # Luego la palanca baja a modo piloto automatico cian mientras la camara entra!
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.42, -1.62, 1.32),
            tgt1=LOOP_CAM_TGT, tgt2=(0.0, -0.15, 1.10),
            lens1=LOOP_LENS, lens2=52.0,
        )
        flip_f = max(4, int(n_frames * 0.25))
        rig["lever"].rotation_euler = Euler((LOOP_LEVER_X, 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["lever"].rotation_euler = Euler((math.radians(-34), 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=flip_f + 6)

        rig["key_warm"].data.energy = 210.0
        rig["key_warm"].data.keyframe_insert(data_path="energy", frame=1)
        rig["key_warm"].data.energy = 60.0
        rig["key_warm"].data.keyframe_insert(data_path="energy", frame=flip_f + 10)
        rig["top_cyan"].data.energy = 260.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=1)
        rig["top_cyan"].data.energy = 520.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=flip_f + 10)

        for idx, r in enumerate(rig["rings"]):
            r.keyframe_insert(data_path="rotation_euler", frame=1)
            r.rotation_euler = Euler((
                LOOP_RINGS_ROT[idx][0] + math.radians(40),
                LOOP_RINGS_ROT[idx][1] + math.radians(120 * (1 if idx % 2 == 0 else -1)),
                math.radians(60),
            ), "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "06_cambio_estado_switch":
        # Plano picado dramatico: haz cian desciende y el interruptor fisico se acciona!
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.05, -1.55, 1.95), loc2=(0.35, -1.25, 1.25),
            tgt1=(0.0, -0.35, 1.08), tgt2=(0.0, -0.68, 0.88),
            lens1=40.0, lens2=56.0,
        )
        flip_f = int(n_frames * 0.45)
        rig["lever"].rotation_euler = Euler((math.radians(32), 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["lever"].rotation_euler = Euler((math.radians(32), 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=flip_f)
        rig["lever"].rotation_euler = Euler((math.radians(-35), 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=min(n_frames, flip_f + 6))

        rig["top_cyan"].data.energy = 140.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=flip_f)
        rig["top_cyan"].data.energy = 620.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=min(n_frames, flip_f + 8))

        for idx, r in enumerate(rig["rings"]):
            r.keyframe_insert(data_path="rotation_euler", frame=1)
            r.rotation_euler = Euler((LOOP_RINGS_ROT[idx][0] + math.radians(60), LOOP_RINGS_ROT[idx][1] + math.radians(150), 0), "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "13_pregunta_antidoto":
        # Recuperacion de autonomia: la palanca vuelve ARRIBA y la luz calida ambar domina el rostro!
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.18, -1.72, 1.22), loc2=(-0.72, -1.62, 1.54),
            tgt1=(0.0, 0.0, 1.18), tgt2=(0.0, 0.0, 1.24),
            lens1=46.0, lens2=52.0,
        )
        rig["lever"].rotation_euler = Euler((math.radians(-34), 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["lever"].rotation_euler = Euler((LOOP_LEVER_X, 0, 0), "XYZ")
        rig["lever"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.45))

        rig["top_cyan"].data.energy = 500.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=1)
        rig["top_cyan"].data.energy = 120.0
        rig["top_cyan"].data.keyframe_insert(data_path="energy", frame=int(n_frames * 0.6))
        rig["key_warm"].data.energy = 90.0
        rig["key_warm"].data.keyframe_insert(data_path="energy", frame=1)
        rig["key_warm"].data.energy = 420.0
        rig["key_warm"].data.keyframe_insert(data_path="energy", frame=int(n_frames * 0.65))

        for idx, r in enumerate(rig["rings"]):
            r.keyframe_insert(data_path="rotation_euler", frame=1)
            r.rotation_euler = Euler((LOOP_RINGS_ROT[idx][0] - math.radians(40), LOOP_RINGS_ROT[idx][1] - math.radians(110), 0), "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    elif shot_id == "14_cierre_loop_close":
        # BUCLE CIERRE: Arranca en plano abierto y converge EXACTAMENTE a LOOP_CAM_LOC / LOOP_RINGS_ROT / LOOP_LEVER_X
        # en end_f (sostenido hasta n_frames) == Frame 1 de 01_hook_interruptor_open!
        end_f = max(3, n_frames - 2)
        cam.location = Vector((-1.62, -2.55, 1.74))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.0, -0.10, 1.08))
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

        # Los anillos rotan hacia atras desde un offset y aterrizan EXACTOS en LOOP_RINGS_ROT!
        for idx, r in enumerate(rig["rings"]):
            r.rotation_euler = Euler((
                LOOP_RINGS_ROT[idx][0] - math.radians(35),
                LOOP_RINGS_ROT[idx][1] - math.radians(95 * (1 if idx % 2 == 0 else -1)),
                0.0,
            ), "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=1)
            r.rotation_euler = Euler(LOOP_RINGS_ROT[idx], "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=end_f)
            r.rotation_euler = Euler(LOOP_RINGS_ROT[idx], "XYZ")
            r.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


def render_cover_s003_9x16(rig):
    scene = rig["scene"]
    reset_neural_rig(rig)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.eevee.taa_render_samples = 24
    scene.eevee.use_ssr = True
    scene.render.image_settings.file_format = "PNG"

    rig["top_cyan"].data.energy = 380.0
    rig["key_warm"].data.energy = 260.0
    rig["rim_red"].data.energy = 200.0
    cam, _ = pe.create_camera("Cam_Cover_S003", location=(-0.82, -2.18, 1.38), target=(0.0, -0.05, 1.14), lens=40.0, dof_fstop=2.8)
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time() - t0:.2f}s")


# ==============================================================================
# ESCENARIO B: LABORATORIO YALE 1961 (SHOTS 02, 03, 09, 10)
# ==============================================================================
def build_stage_yale_s003():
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

    pe.add_box("ObsWindowFrame", size=(3.8, 0.22, 1.75), location=(0, 2.62, 1.75), mat=metal_mat, bevel=0.02)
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

    pe.add_cylinder("DialRim", radius=0.098, depth=0.032, location=(0.40, 0.575, 1.135), rotation=(math.radians(72), 0, 0), mat=trim_mat)
    pe.add_cylinder("DialFace", radius=0.080, depth=0.036, location=(0.40, 0.568, 1.135), rotation=(math.radians(72), 0, 0), mat=amber_em)
    pe.add_cylinder("DangerButtonBase", radius=0.062, depth=0.032, location=(0.40, 0.37, 1.09), rotation=(math.radians(-18), 0, 0), mat=metal_mat)
    btn_red = pe.add_cylinder("DangerButtonRed", radius=0.044, depth=0.048, location=(0.40, 0.365, 1.108), rotation=(math.radians(-18), 0, 0), mat=red_em)

    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    subj = pe.create_minimal_character("Sujeto", role="subject", location=(-0.15, -0.28, 0.0), rotation_z=math.radians(4), pose="seated_console", expression="tense")
    auth = pe.create_minimal_character("Autoridad", role="authority", location=(0.82, 0.05, 0.0), rotation_z=math.radians(65), pose="clipboard", expression="authoritative")

    pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=280.0, color=(1.0, 0.74, 0.38), spot_deg=64.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=190.0, color=(0.18, 0.72, 1.0), size=1.8)
    pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=165.0, color=(0.45, 0.82, 1.0), size=1.4)
    bounce_red = pe.add_area_light("Bounce_Red_Console", location=(0.38, 0.35, 1.25), target=(-0.10, -0.10, 1.18), energy=40.0, color=(1.0, 0.14, 0.10), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.0, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=40.0, color=(0.35, 0.50, 0.72), size=2.4)

    return {"scene": scene, "subj": subj, "auth": auth, "btn_red": btn_red, "bounce_red": bounce_red}


def render_yale_shot_s003(rig, shot_id, n_frames):
    scene = rig["scene"]
    for obj in [rig["subj"]["head"], rig["subj"]["arm_r"], rig["btn_red"], rig["bounce_red"].data]:
        clear_anim(obj)
    rig["subj"]["head"].rotation_euler = Euler((math.radians(8), 0, 0), "XYZ")
    rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74), 0, math.radians(6)), "XYZ")
    rig["btn_red"].location = Vector((0.40, 0.365, 1.108))
    rig["bounce_red"].data.energy = 42.0

    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-1.5, -1.8, 1.5), target=(0.2, 0.2, 1.2), lens=38.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "02_milgram_pregunta":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.78, -1.85, 1.52), loc2=(-1.02, -1.42, 1.32),
            tgt1=(0.18, 0.28, 1.12), tgt2=(0.28, 0.34, 1.14),
            lens1=34.0, lens2=40.0,
        )
    elif shot_id == "03_gente_normal_no_monstruos":
        cam.data.dof.aperture_fstop = 2.4
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.56, 0.40, 1.38), loc2=(-0.36, 0.46, 1.32),
            tgt1=(-0.15, -0.22, 1.25), tgt2=(-0.15, -0.22, 1.27),
            lens1=56.0, lens2=66.0,
        )
        rig["subj"]["head"].rotation_euler = Euler((math.radians(16), 0, math.radians(-10)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["subj"]["head"].rotation_euler = Euler((math.radians(4), 0, math.radians(14)), "XYZ")
        rig["subj"]["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    elif shot_id == "09_frase_clasica_sujeto":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.96, -1.24, 1.18), loc2=(-0.68, -0.92, 1.30),
            tgt1=(0.68, 0.08, 1.42), tgt2=(0.76, 0.06, 1.48),
            lens1=34.0, lens2=42.0,
        )
    elif shot_id == "10_paradoja_estres_cuerpo":
        cam.data.dof.aperture_fstop = 2.6
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.44, 0.10, 1.50), loc2=(-0.20, 0.18, 1.36),
            tgt1=(0.24, 0.34, 1.14), tgt2=(0.36, 0.36, 1.11),
            lens1=44.0, lens2=56.0,
        )
        press_f = int(n_frames * 0.58)
        for f in range(1, press_f, 3):
            jitter = math.radians(2.2 if (f // 3) % 2 == 0 else -2.2)
            rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(74) + jitter, 0, math.radians(-16)), "XYZ")
            rig["subj"]["arm_r"].keyframe_insert(data_path="rotation_euler", frame=f)
        rig["subj"]["arm_r"].rotation_euler = Euler((math.radians(61), 0, math.radians(-16)), "XYZ")
        rig["subj"]["arm_r"].keyframe_insert(data_path="rotation_euler", frame=min(n_frames, press_f + 5))
        rig["btn_red"].location = Vector((0.40, 0.365, 1.108))
        rig["btn_red"].keyframe_insert(data_path="location", frame=press_f)
        rig["btn_red"].location = Vector((0.40, 0.365, 1.092))
        rig["btn_red"].keyframe_insert(data_path="location", frame=min(n_frames, press_f + 4))
        rig["bounce_red"].data.energy = 32.0
        rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=press_f)
        rig["bounce_red"].data.energy = 98.0
        rig["bounce_red"].data.keyframe_insert(data_path="energy", frame=min(n_frames, press_f + 5))

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO C: DUALIDAD MENTAL — MODO AUTONOMO VS MODO AGENTICO (SHOTS 04, 05, 07)
# ==============================================================================
def build_stage_duality():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_DualFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.75)
    porcelain = pe.make_pbr_material("Mat_DualHead", (0.80, 0.84, 0.90, 1.0), roughness=0.22, coat=0.45)
    dark_metal = pe.make_pbr_material("Mat_DualMetal", (0.06, 0.08, 0.12, 1.0), roughness=0.24, metallic=0.85)
    amber_em = pe.make_emissive_material("Mat_DualAmber", pe.PALETTE["amber"], strength=7.5)
    cyan_em = pe.make_emissive_material("Mat_DualCyan", pe.PALETTE["cyan"], strength=7.5)
    white_em = pe.make_emissive_material("Mat_DualSplit", (0.88, 0.94, 1.0, 1.0), strength=5.0)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    # Linea divisoria luminosa central
    pe.add_box("SplitBeam", size=(0.03, 0.03, 3.6), location=(0, 0.4, 1.8), mat=white_em, bevel=0.0)
    pe.add_box("SplitFloorLine", size=(0.03, 6.0, 0.01), location=(0, 0, 0.005), mat=white_em, bevel=0.0)

    # Busto IZQUIERDO (-1.05): MODO AUTONOMO (ambar calido, halo equilibrado)
    pe.add_cylinder("LeftBase", radius=0.38, depth=0.14, location=(-1.05, 0, 0.07), mat=dark_metal)
    pe.add_cylinder("LeftBaseGlow", radius=0.40, depth=0.03, location=(-1.05, 0, 0.14), mat=amber_em)
    pe.add_sphere("LeftShoulders", radius=0.38, location=(-1.05, 0, 0.42), scale=(1.15, 0.72, 0.56), mat=dark_metal)
    pe.add_cylinder("LeftNeck", radius=0.12, depth=0.34, location=(-1.05, 0, 0.65), mat=porcelain)
    pe.add_sphere("LeftHead", radius=0.32, location=(-1.05, 0, 1.15), scale=(0.90, 0.96, 1.14), mat=porcelain)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.52, minor_radius=0.016, major_segments=48, minor_segments=12, location=(-1.05, 0, 1.16), rotation=(math.radians(15), 0, 0))
    halo_l = bpy.context.active_object
    halo_l.name = "Halo_Autonomo"
    bpy.ops.object.shade_smooth()
    halo_l.data.materials.append(amber_em)

    # Busto DERECHO (+1.05): MODO AGENTICO (cian frio, anillos rigidos de control + haz superior)
    pe.add_cylinder("RightBase", radius=0.38, depth=0.14, location=(1.05, 0, 0.07), mat=dark_metal)
    pe.add_cylinder("RightBaseGlow", radius=0.40, depth=0.03, location=(1.05, 0, 0.14), mat=cyan_em)
    pe.add_sphere("RightShoulders", radius=0.38, location=(1.05, 0, 0.42), scale=(1.15, 0.72, 0.56), mat=dark_metal)
    pe.add_cylinder("RightNeck", radius=0.12, depth=0.34, location=(1.05, 0, 0.65), mat=porcelain)
    pe.add_sphere("RightHead", radius=0.32, location=(1.05, 0, 1.15), scale=(0.90, 0.96, 1.14), mat=porcelain)
    pe.add_cylinder("RightControlBeam", radius=0.03, depth=2.5, location=(1.05, 0, 2.45), mat=cyan_em)
    rings_r = []
    for k, rot in enumerate([(math.radians(24), math.radians(30), 0), (math.radians(-42), math.radians(-20), 0)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.50 + k * 0.14, minor_radius=0.014, major_segments=48, minor_segments=12, location=(1.05, 0, 1.16), rotation=rot)
        rr = bpy.context.active_object
        rr.name = f"LockRing_{k}"
        bpy.ops.object.shade_smooth()
        rr.data.materials.append(cyan_em)
        rings_r.append(rr)

    pe.add_spot_light("Dual_AmberSpot", location=(-1.4, -1.6, 3.0), target=(-1.05, 0, 1.1), energy=360.0, color=(1.0, 0.68, 0.24), spot_deg=45.0)
    pe.add_spot_light("Dual_CyanSpot", location=(1.4, -1.6, 3.0), target=(1.05, 0, 1.1), energy=360.0, color=(0.14, 0.74, 1.0), spot_deg=45.0)

    return {"scene": scene, "halo_l": halo_l, "rings_r": rings_r}


def render_duality_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for obj in [rig["halo_l"], *rig["rings_r"]]:
        clear_anim(obj)
    scene.frame_start = 1
    scene.frame_end = n_frames

    rig["halo_l"].rotation_euler = Euler((math.radians(15), 0, 0), "XYZ")
    rig["halo_l"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["halo_l"].rotation_euler = Euler((math.radians(15), math.radians(25), math.radians(90)), "XYZ")
    rig["halo_l"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
    for k, rr in enumerate(rig["rings_r"]):
        rr.keyframe_insert(data_path="rotation_euler", frame=1)
        rr.rotation_euler = Euler((math.radians(45 * (1 if k == 0 else -1)), math.radians(160), math.radians(90)), "XYZ")
        rr.keyframe_insert(data_path="rotation_euler", frame=n_frames)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0, -3.5, 1.4), target=(0, 0, 1.15), lens=40.0, dof_fstop=2.8)
    scene.camera = cam

    if shot_id == "04_dos_estados_cerebro":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.95, -3.55, 1.38), loc2=(0.95, -3.55, 1.48),
            tgt1=(-0.35, 0, 1.12), tgt2=(0.35, 0, 1.16),
            lens1=36.0, lens2=36.0,
        )
    elif shot_id == "05_modo_autonomo":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-2.25, -1.95, 1.35), loc2=(-0.42, -1.95, 1.48),
            tgt1=(-1.05, 0, 1.14), tgt2=(-1.05, 0, 1.16),
            lens1=44.0, lens2=52.0,
        )
    elif shot_id == "07_estado_agentico_definicion":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.42, -1.95, 1.05), loc2=(2.15, -1.85, 1.56),
            tgt1=(1.05, 0, 1.12), tgt2=(1.05, 0, 1.20),
            lens1=44.0, lens2=54.0,
        )

    out_path = os.path.join(OUT_DIR, f"{shot_id}.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO D: TRANSFERENCIA DE CULPA 3D (SHOT 08)
# ==============================================================================
def render_shot_08_transferencia_culpa(n_frames):
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)
    scene.frame_start = 1
    scene.frame_end = n_frames

    floor_mat = pe.make_pbr_material("Mat_TrFloor", (0.016, 0.024, 0.040, 1.0), roughness=0.22, specular=0.72)
    dais_mat = pe.make_pbr_material("Mat_Dais", (0.05, 0.07, 0.11, 1.0), roughness=0.25, metallic=0.75)
    red_em = pe.make_emissive_material("Mat_GuiltSphere", pe.PALETTE["red_alert"], strength=9.0)
    cyan_em = pe.make_emissive_material("Mat_RailCyan", pe.PALETTE["cyan"], strength=5.0)

    pe.add_box("Floor", size=(18, 18, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    # Estrado elevado de la Autoridad a la derecha
    pe.add_box("AuthDais", size=(1.5, 1.5, 0.55), location=(1.35, 0, 0.275), mat=dais_mat, bevel=0.02)
    pe.add_box("DaisTrim", size=(1.54, 1.54, 0.03), location=(1.35, 0, 0.55), mat=cyan_em, bevel=0.0)

    pe.create_minimal_character("GuiltSubj", role="subject", location=(-1.35, 0, 0.0), rotation_z=math.radians(-90), pose="standing", expression="tense")
    pe.create_minimal_character("GuiltAuth", role="authority", location=(1.35, 0, 0.55), rotation_z=math.radians(90), pose="clipboard", expression="authoritative")

    # Riel luminoso inclinado conectando Sujeto -> Autoridad + Esfera Roja ("CULPA") viajando por el riel!
    pe.add_cylinder("TransferRail", radius=0.018, depth=2.85, location=(0.0, 0, 2.02), rotation=(0, math.radians(78), 0), mat=cyan_em)
    guilt = pe.add_sphere("GuiltOrb", radius=0.22, location=(-1.25, 0, 1.75), mat=red_em)
    guilt_light = pe.add_area_light("GuiltOrbLight", location=(-1.25, -0.35, 1.75), target=(0, 0, 1.4), energy=180.0, color=(1.0, 0.15, 0.15), size=0.5)

    guilt.location = Vector((-1.25, 0, 1.74))
    guilt.keyframe_insert(data_path="location", frame=1)
    guilt.location = Vector((1.22, 0, 2.30))
    guilt.keyframe_insert(data_path="location", frame=n_frames)

    guilt_light.location = Vector((-1.25, -0.35, 1.74))
    guilt_light.keyframe_insert(data_path="location", frame=1)
    guilt_light.location = Vector((1.22, -0.35, 2.30))
    guilt_light.keyframe_insert(data_path="location", frame=n_frames)

    pe.add_spot_light("Tr_Key", location=(0, -3.0, 4.5), target=(0, 0, 1.4), energy=360.0, color=(0.85, 0.88, 1.0), spot_deg=60.0)
    pe.add_area_light("Tr_CyanRim", location=(2.6, 1.8, 3.0), target=(1.35, 0, 1.7), energy=220.0, color=(0.18, 0.76, 1.0), size=1.8)

    cam, tgt = pe.create_camera("Cam_08_Guilt", location=(-1.95, -3.55, 1.65), target=(-0.95, 0, 1.55), lens=38.0, dof_fstop=3.0)
    set_cam_move(
        cam, tgt, 1, n_frames,
        loc1=(-1.85, -3.45, 1.60), loc2=(1.65, -3.45, 2.15),
        tgt1=(-0.95, 0, 1.55), tgt2=(1.15, 0, 2.05),
        lens1=38.0, lens2=40.0,
    )

    out_path = os.path.join(OUT_DIR, "08_transferencia_responsabilidad.mp4")
    scene.render.filepath = out_path
    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[RENDER 3D] 08_transferencia_responsabilidad.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)")


# ==============================================================================
# ESCENARIO E: FILA CORPORATIVA SINCRONIZADA + RUPTURA AMBAR (SHOTS 11, 12)
# ==============================================================================
def build_stage_sync_grid():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_GridFloor", (0.016, 0.024, 0.040, 1.0), roughness=0.22, specular=0.72)
    desk_mat = pe.make_pbr_material("Mat_GridDesk", (0.05, 0.065, 0.095, 1.0), roughness=0.30, metallic=0.6)
    cyan_em = pe.make_emissive_material("Mat_ScreenCyan", pe.PALETTE["cyan"], strength=5.5)
    amber_em = pe.make_emissive_material("Mat_BreakAmber", pe.PALETTE["amber"], strength=8.0)

    pe.add_box("Floor", size=(20, 20, 0.1), location=(0, 1.0, -0.05), mat=floor_mat, bevel=0.0)
    # Gran pantalla corporativa al fondo
    pe.add_box("BigScreenFrame", size=(4.8, 0.15, 2.2), location=(0, 4.2, 2.2), mat=desk_mat, bevel=0.02)
    pe.add_box("BigScreenGlow", size=(4.5, 0.05, 1.95), location=(0, 4.10, 2.2), mat=cyan_em, bevel=0.0)

    workers = []
    hero = None
    hero_pad = None
    for row in range(3):
        for col in range(3):
            x = (col - 1) * 1.25
            y = row * 1.35 - 0.5
            is_hero = (row == 1 and col == 1)
            # Escritorio + monitor cian frente a cada trabajador
            pe.add_box(f"Desk_{row}_{col}", size=(0.88, 0.44, 0.72), location=(x, y + 0.50, 0.36), mat=desk_mat, bevel=0.01)
            pe.add_box(f"Mon_{row}_{col}", size=(0.48, 0.04, 0.30), location=(x, y + 0.56, 0.90), mat=amber_em if is_hero else cyan_em, bevel=0.005)
            ch = pe.create_minimal_character(
                name=f"Worker_{row}_{col}",
                role="highlighted" if is_hero else "shadow",
                location=(x, y, 0.0),
                rotation_z=0.0,
                pose="standing" if is_hero else "seated_console",
                expression="neutral",
                accent_color=pe.PALETTE["amber"] if is_hero else pe.PALETTE["cyan"],
            )
            if is_hero:
                hero = ch
                hero_pad = pe.add_cylinder("HeroAmberPad", radius=0.44, depth=0.03, location=(x, y, 0.015), mat=amber_em)
            else:
                workers.append(ch)

    pe.add_spot_light("Sync_TopCyan", location=(0, 1.0, 5.5), target=(0, 0.8, 0.8), energy=520.0, color=(0.18, 0.72, 1.0), spot_deg=68.0)
    hero_spot = pe.add_spot_light("Hero_AmberSpot", location=(0, 0.85, 3.6), target=(0, 0.85, 1.0), energy=60.0, color=(1.0, 0.68, 0.22), spot_deg=26.0)

    return {"scene": scene, "workers": workers, "hero": hero, "hero_pad": hero_pad, "hero_spot": hero_spot}


def render_sync_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    for w in rig["workers"]:
        clear_anim(w["head"])
    clear_anim(rig["hero"]["root"])
    clear_anim(rig["hero"]["head"])
    clear_anim(rig["hero_spot"].data)

    scene.frame_start = 1
    scene.frame_end = n_frames
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(-2.6, -2.5, 2.8), target=(0, 1.0, 1.0), lens=36.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "11_ejemplo_cotidiano_oficina":
        # Todos sincronizados mirando las pantallas cian; heroe todavia abajo
        rig["hero"]["root"].location = Vector((0.0, 0.85, -0.30))
        rig["hero_spot"].data.energy = 20.0
        for w in rig["workers"]:
            w["head"].rotation_euler = Euler((math.radians(6), 0, 0), "XYZ")
            w["head"].keyframe_insert(data_path="rotation_euler", frame=1)
            w["head"].rotation_euler = Euler((math.radians(20), 0, 0), "XYZ")
            w["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.5))
            w["head"].rotation_euler = Euler((math.radians(6), 0, 0), "XYZ")
            w["head"].keyframe_insert(data_path="rotation_euler", frame=n_frames)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-2.8, -2.2, 2.85), loc2=(2.4, -2.0, 2.45),
            tgt1=(0.0, 1.1, 1.0), tgt2=(0.0, 1.4, 1.15),
            lens1=34.0, lens2=38.0,
        )

    elif shot_id == "12_como_romperlo_pausa":
        # UNO solo rompe la formacion, se levanta iluminado en AMBAR dorado y gira hacia la camara!
        rig["hero"]["root"].location = Vector((0.0, 0.85, -0.25))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["hero"]["root"].location = Vector((0.0, 0.85, 0.05))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.55))

        rig["hero"]["head"].rotation_euler = Euler((math.radians(12), 0, 0), "XYZ")
        rig["hero"]["head"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["hero"]["head"].rotation_euler = Euler((0, 0, math.radians(-165)), "XYZ")
        rig["hero"]["head"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.75))

        rig["hero_spot"].data.energy = 80.0
        rig["hero_spot"].data.keyframe_insert(data_path="energy", frame=1)
        rig["hero_spot"].data.energy = 680.0
        rig["hero_spot"].data.keyframe_insert(data_path="energy", frame=int(n_frames * 0.55))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.25, -1.65, 1.95), loc2=(-0.38, -0.85, 1.54),
            tgt1=(0.0, 0.85, 1.15), tgt2=(0.0, 0.85, 1.38),
            lens1=38.0, lens2=48.0,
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

    # 1) Escenario A: Camara Neuronal + Bucle (01, 06, 13, 14) + Cover HD
    neural_ids = ["01_hook_interruptor_open", "06_cambio_estado_switch", "13_pregunta_antidoto", "14_cierre_loop_close"]
    neural_needed = [sid for sid in neural_ids if need_shot(sid)]
    cover_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    need_cover = (not skip_cover) and (force or not os.path.exists(cover_png))
    if neural_needed or need_cover:
        rig_n = build_stage_neural_chamber()
        for sid in neural_needed:
            render_neural_shot(rig_n, sid, shots_by_id[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s003_9x16(rig_n)

    # 2) Escenario B: Laboratorio Yale (02, 03, 09, 10)
    yale_ids = ["02_milgram_pregunta", "03_gente_normal_no_monstruos", "09_frase_clasica_sujeto", "10_paradoja_estres_cuerpo"]
    yale_needed = [sid for sid in yale_ids if need_shot(sid)]
    if yale_needed:
        rig_y = build_stage_yale_s003()
        for sid in yale_needed:
            render_yale_shot_s003(rig_y, sid, shots_by_id[sid]["blenderFrames24"])

    # 3) Escenario C: Dualidad Mental (04, 05, 07)
    dual_ids = ["04_dos_estados_cerebro", "05_modo_autonomo", "07_estado_agentico_definicion"]
    dual_needed = [sid for sid in dual_ids if need_shot(sid)]
    if dual_needed:
        rig_d = build_stage_duality()
        for sid in dual_needed:
            render_duality_shot(rig_d, sid, shots_by_id[sid]["blenderFrames24"])

    # 4) Escenario D: Transferencia de Culpa 3D (08)
    if need_shot("08_transferencia_responsabilidad"):
        render_shot_08_transferencia_culpa(shots_by_id["08_transferencia_responsabilidad"]["blenderFrames24"])

    # 5) Escenario E: Fila Corporativa Sincronizada (11, 12)
    sync_ids = ["11_ejemplo_cotidiano_oficina", "12_como_romperlo_pausa"]
    sync_needed = [sid for sid in sync_ids if need_shot(sid)]
    if sync_needed:
        rig_s = build_stage_sync_grid()
        for sid in sync_needed:
            render_sync_shot(rig_s, sid, shots_by_id[sid]["blenderFrames24"])

    print(f"\n=== RENDER 3D S-003 COMPLETADO en {(time.time() - t_global)/60.0:.2f} min ===")


if __name__ == "__main__":
    main()
