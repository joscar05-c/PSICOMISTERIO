# -*- coding: utf-8 -*-
"""
render_s009_normativa_informativa.py — Renderizador 3D completo en Blender 3.6 LTS (Fast EEVEE 9:16)
para el Short S-009 de PsicoMisterio (CON BUCLE VISUAL EXACTO 14 -> 01):
"Influencia normativa vs. informativa: ¿dudas de tus ojos o solo temes quedar mal?"

Caracteristicas:
- Lee src/shorts/s009/s009_manifest.json para sincronizar frames exactos (24fps).
- BUCLE VISUAL EXACTO: Ultimo frame de 14_cierre_loop_close == Frame 1 de 01_hook_dos_fuerzas_open
  en la Arena Dual (Heroe entre el Monolito Cyan INFORMATIVA y el Monolito Carmesi NORMATIVA).
- 4 sets Noir 9:16 distintos (14 planos):
  * Set A: Arena Dual de las 2 Fuerzas & Bucle Exacto (01, 02, 12, 13, 14 + Cover HD)
  * Set B: Sala Informativa — Fila Social & Anillos Opticos Cyan (03, 04, 05)
  * Set C: Tribunal Normativo Carmesi & Alerta Amigdala fMRI (06, 07, 10, 11)
  * Set D: Cabina de Voto Privado & Grafica 3D de Desplome -66% (08, 09)
- REGLA PIVOTE: Todos los haces, barras y pantallas animadas usan Empty pivote (Piv_*) para evitar deformaciones.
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

MANIFEST_PATH = os.path.join(ROOT, "src", "shorts", "s009", "s009_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "s009")
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# ANCLA EXACTA DEL BUCLE VISUAL (Frame 1 de Shot 01 == Frame N de Shot 14)
# ==============================================================================
LOOP_CAM_LOC = (0.0, -4.85, 1.62)
LOOP_CAM_TGT = (0.0, -0.25, 1.32)
LOOP_LENS = 28.0
LOOP_DOF = 3.0
LOOP_HERO_LOC = (0.0, -0.55, 0.0)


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
    print(f"[RENDER S-009] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# SET A: ARENA DUAL (INFORMATIVA CYAN vs NORMATIVA CARMESI) + BUCLE (01, 02, 12, 13, 14 + COVER)
# ==============================================================================
def build_stage_dual_arena_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S9DualFloor", (0.015, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    pillar_mat = pe.make_pbr_material("Mat_S9Pillar", (0.04, 0.055, 0.085, 1.0), roughness=0.28, metallic=0.78)
    cyan_em = pe.make_emissive_material("Mat_S9Cyan", pe.PALETTE["cyan"], strength=7.2)
    red_em = pe.make_emissive_material("Mat_S9Red", pe.PALETTE["red_alert"], strength=7.2)
    amber_em = pe.make_emissive_material("Mat_S9Amber", pe.PALETTE["amber"], strength=6.8)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo de equilibrio en el suelo + linea divisoria central ambar
    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.45, minor_radius=0.028, major_segments=56, minor_segments=12, location=(0.0, -0.55, 0.03)
    )
    ring = bpy.context.active_object
    ring.name = "DualRing"
    bpy.ops.object.shade_smooth()
    ring.data.materials.append(amber_em)

    # Dos lineas luminosas convergentes en el suelo: izquierda cyan, derecha roja
    pe.add_box("FloorLaneCyan", size=(0.045, 3.2, 0.015), location=(-0.92, 0.45, 0.01), mat=cyan_em, bevel=0.0)
    pe.add_box("FloorLaneRed", size=(0.045, 3.2, 0.015), location=(0.92, 0.45, 0.01), mat=red_em, bevel=0.0)

    # Monolito Izquierdo: INFORMATIVA (Cyan + anillo optico flotante)
    piv_left = make_pivot("Piv_MonoCyan", (-1.05, 0.95, 0.0))
    pe.add_box("MonoCyanBody", size=(0.42, 0.42, 3.3), location=(0.0, 0.0, 1.65), mat=pillar_mat, bevel=0.02, parent=piv_left)
    pe.add_box("MonoCyanSlit", size=(0.06, 0.46, 2.95), location=(0.0, 0.0, 1.65), mat=cyan_em, bevel=0.0, parent=piv_left)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.34, minor_radius=0.024, major_segments=36, minor_segments=10, location=(-1.05, 0.68, 2.55)
    )
    eye_ring = bpy.context.active_object
    eye_ring.name = "CyanEyeRing"
    eye_ring.rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
    bpy.ops.object.shade_smooth()
    eye_ring.data.materials.append(cyan_em)

    # Monolito Derecho: NORMATIVA (Carmesi + haz de presion)
    piv_right = make_pivot("Piv_MonoRed", (1.05, 0.95, 0.0))
    pe.add_box("MonoRedBody", size=(0.42, 0.42, 3.3), location=(0.0, 0.0, 1.65), mat=pillar_mat, bevel=0.02, parent=piv_right)
    pe.add_box("MonoRedSlit", size=(0.06, 0.46, 2.95), location=(0.0, 0.0, 1.65), mat=red_em, bevel=0.0, parent=piv_right)
    pe.add_box("RedAlertBar", size=(0.56, 0.06, 0.08), location=(0.0, -0.25, 2.55), mat=red_em, bevel=0.0, parent=piv_right)

    # Haz vertical de claridad sobre el Heroe (oculto en loop, visible en Shots 12-13)
    piv_clarity = make_pivot("Piv_ClarityBeam", (0.0, 0.15, 0.0))
    pe.add_box("ClarityBeam", size=(0.055, 0.055, 4.2), location=(0.0, 0.0, 2.1), mat=cyan_em, bevel=0.0, parent=piv_clarity)

    # Heroe central mirando al frente (-Y)
    hero = pe.create_minimal_character(
        "DualHero",
        role="subject",
        location=LOOP_HERO_LOC,
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    # 3 siluetas cyan detras izquierda + 3 siluetas rojas detras derecha (cero obstruccion frontal!)
    for i, (cx, cy) in enumerate([(-1.72, 1.75), (-1.15, 2.15), (-0.52, 2.35)]):
        pe.create_minimal_character(
            f"InfoFig_{i}",
            role="shadow",
            location=(cx, cy, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="neutral",
            accent_color=pe.PALETTE["cyan"],
        )
    for i, (cx, cy) in enumerate([(0.52, 2.35), (1.15, 2.15), (1.72, 1.75)]):
        pe.create_minimal_character(
            f"NormFig_{i}",
            role="shadow",
            location=(cx, cy, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    hero_spot = pe.add_spot_light(
        "Dual_HeroSpot", location=(0.0, -2.6, 4.2), target=(0.0, -0.55, 1.30), energy=360.0, color=(1.0, 0.85, 0.56), spot_deg=38.0
    )
    cyan_light = pe.add_area_light(
        "Dual_CyanRim", location=(-3.0, -0.8, 2.4), target=(-0.4, 0.2, 1.3), energy=360.0, color=(0.12, 0.85, 1.0), size=2.6
    )
    red_light = pe.add_area_light(
        "Dual_RedRim", location=(3.0, -0.8, 2.4), target=(0.4, 0.2, 1.3), energy=380.0, color=(1.0, 0.16, 0.20), size=2.6
    )

    return {
        "scene": scene,
        "hero": hero,
        "ring": ring,
        "eye_ring": eye_ring,
        "piv_clarity": piv_clarity,
        "cyan_em": cyan_em,
        "red_em": red_em,
        "amber_em": amber_em,
        "red_light": red_light,
        "cyan_light": cyan_light,
        "hero_spot": hero_spot,
    }


def render_dual_arena_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["hero"]["root"])
    clear_anim(rig["eye_ring"])
    clear_anim(rig["piv_clarity"])
    clear_anim(rig["red_light"].data)
    clear_anim(rig["cyan_light"].data)

    rig["hero"]["root"].location = Vector(LOOP_HERO_LOC)
    rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(180)), "XYZ")
    rig["eye_ring"].rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
    rig["piv_clarity"].scale = (0.001, 0.001, 0.001)
    rig["red_light"].data.energy = 380.0
    rig["cyan_light"].data.energy = 360.0
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["amber_em"])

    cam, tgt = pe.create_camera(
        f"Cam_{shot_id}", location=LOOP_CAM_LOC, target=LOOP_CAM_TGT, lens=LOOP_LENS, dof_fstop=LOOP_DOF
    )
    scene.camera = cam

    if shot_id == "01_hook_dos_fuerzas_open":
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=LOOP_CAM_LOC, loc2=(0.45, -3.95, 1.54),
            tgt1=LOOP_CAM_TGT, tgt2=(0.0, -0.45, 1.38),
            lens1=LOOP_LENS, lens2=31.0,
        )
    elif shot_id == "02_dos_motores_ocultos":
        # Paneo dramatico barriendo de izquierda (cyan) a derecha (carmesi)
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-1.35, -4.55, 1.72), loc2=(1.35, -4.55, 1.72),
            tgt1=(-0.25, 0.15, 1.38), tgt2=(0.25, 0.15, 1.38),
            lens1=27.0, lens2=27.0,
        )
    elif shot_id == "12_test_papel_cerrado":
        # La luz roja se atenua mientras se enciende el haz de claridad sobre el Heroe
        rig["piv_clarity"].scale = (0.001, 0.001, 0.001)
        rig["piv_clarity"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_clarity"].scale = (1.0, 1.0, 1.0)
        rig["piv_clarity"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.45))

        rig["red_light"].data.energy = 380.0
        rig["red_light"].data.keyframe_insert(data_path="energy", frame=1)
        rig["red_light"].data.energy = 70.0
        rig["red_light"].data.keyframe_insert(data_path="energy", frame=int(n_frames * 0.6))

        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["cyan_em"])
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.95, -4.15, 1.58), loc2=(0.65, -3.75, 1.55),
            tgt1=(0.0, -0.45, 1.36), tgt2=(0.0, -0.50, 1.40),
            lens1=29.0, lens2=32.0,
        )
    elif shot_id == "13_si_cambia_respuesta":
        # Heroe da un paso firme hacia adelante bajo haz cyan + anillo cyan
        rig["piv_clarity"].scale = (1.0, 1.0, 1.0)
        rig["red_light"].data.energy = 90.0
        rig["ring"].data.materials.clear()
        rig["ring"].data.materials.append(rig["cyan_em"])

        rig["hero"]["root"].location = Vector((0.0, -0.55, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["hero"]["root"].location = Vector((0.0, -0.95, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.7))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.35, -3.45, 1.48), loc2=(-0.20, -3.15, 1.52),
            tgt1=(0.0, -0.65, 1.38), tgt2=(0.0, -0.88, 1.44),
            lens1=32.0, lens2=35.0,
        )
    elif shot_id == "14_cierre_loop_close":
        # Retorno exacto a LOOP_CAM_LOC + estado exacto de Frame 1 de Shot 01!
        end_f = max(3, n_frames - 2)
        rig["piv_clarity"].scale = (0.001, 0.001, 0.001)
        rig["red_light"].data.energy = 380.0
        rig["cyan_light"].data.energy = 360.0
        rig["hero"]["root"].location = Vector(LOOP_HERO_LOC)

        clear_anim(cam)
        clear_anim(tgt)
        clear_anim(cam.data)
        cam.location = Vector((-0.65, -3.85, 1.85))
        cam.keyframe_insert(data_path="location", frame=1)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=end_f)
        cam.location = Vector(LOOP_CAM_LOC)
        cam.keyframe_insert(data_path="location", frame=n_frames)

        tgt.location = Vector((0.0, -0.35, 1.40))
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


def render_cover_s009(rig):
    scene = rig["scene"]
    configure_fast_eevee_9x16(scene, samples=24, width=1080, height=1920)
    scene.render.image_settings.file_format = "PNG"

    clear_anim(rig["hero"]["root"])
    clear_anim(rig["piv_clarity"])
    clear_anim(rig["red_light"].data)
    rig["hero"]["root"].location = Vector(LOOP_HERO_LOC)
    rig["piv_clarity"].scale = (0.001, 0.001, 0.001)
    rig["red_light"].data.energy = 420.0
    rig["cyan_light"].data.energy = 400.0
    rig["ring"].data.materials.clear()
    rig["ring"].data.materials.append(rig["amber_em"])

    cam, tgt = pe.create_camera(
        "Cam_Cover_S009", location=(0.0, -4.65, 1.60), target=(0.0, -0.25, 1.34), lens=28.0, dof_fstop=2.8
    )
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "cover_raw_9x16.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[COVER HD] cover_raw_9x16.png (1080x1920) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_9x16(scene)


# ==============================================================================
# SET B: SALA INFORMATIVA — FILA SOCIAL & ANILLOS OPTICOS CYAN (SHOTS 03, 04, 05)
# ==============================================================================
def build_stage_informative_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S9InfFloor", (0.014, 0.024, 0.042, 1.0), roughness=0.22, specular=0.75)
    arch_mat = pe.make_pbr_material("Mat_S9Arch", (0.05, 0.07, 0.11, 1.0), roughness=0.28, metallic=0.72)
    cyan_em = pe.make_emissive_material("Mat_S9InfCyan", pe.PALETTE["cyan"], strength=7.0)
    amber_em = pe.make_emissive_material("Mat_S9InfAmber", pe.PALETTE["amber"], strength=6.2)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Malla holografica cyan tenue en el suelo
    for k in range(-4, 5):
        pe.add_box(f"GridX_{k}", size=(8.0, 0.018, 0.008), location=(0, k * 0.85, 0.005), mat=cyan_em, bevel=0.0)
        pe.add_box(f"GridY_{k}", size=(0.018, 8.0, 0.008), location=(k * 0.85, 0, 0.005), mat=cyan_em, bevel=0.0)

    # Arco luminoso de "Restaurante / Destino Popular" al fondo (Y = +2.35)
    pe.add_box("ArchLeft", size=(0.24, 0.28, 3.1), location=(-0.95, 2.35, 1.55), mat=arch_mat, bevel=0.02)
    pe.add_box("ArchRight", size=(0.24, 0.28, 3.1), location=(0.95, 2.35, 1.55), mat=arch_mat, bevel=0.02)
    pe.add_box("ArchTop", size=(2.14, 0.28, 0.26), location=(0.0, 2.35, 3.15), mat=arch_mat, bevel=0.02)
    pe.add_box("ArchGlow", size=(1.68, 0.08, 0.10), location=(0.0, 2.24, 2.95), mat=cyan_em, bevel=0.0)
    pe.add_box("ArchBeaconL", size=(0.06, 0.06, 2.85), location=(-0.82, 2.24, 1.45), mat=cyan_em, bevel=0.0)
    pe.add_box("ArchBeaconR", size=(0.06, 0.06, 2.85), location=(0.82, 2.24, 1.45), mat=cyan_em, bevel=0.0)

    # Fila ordenada de 5 personas mirando hacia el arco luminoso (+Y)
    queue_coords = [(-0.22, 1.55), (-0.18, 0.85), (-0.22, 0.15), (-0.16, -0.55), (-0.22, -1.25)]
    for i, (qx, qy) in enumerate(queue_coords):
        pe.create_minimal_character(
            f"QueueFig_{i}",
            role="highlighted" if i == 0 else "shadow",
            location=(qx, qy, 0.0),
            rotation_z=0.0,
            pose="standing",
            expression="neutral",
            accent_color=pe.PALETTE["cyan"],
        )

    # Heroe entrando a la fila / observando la pista social
    hero = pe.create_minimal_character(
        "InfoHero",
        role="subject",
        location=(0.55, -1.85, 0.0),
        rotation_z=math.radians(22),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    # Anillos opticos de calibracion cognitiva alrededor del Heroe (para Shot 05)
    piv_opt = make_pivot("Piv_OptRings", (0.55, -1.85, 1.55))
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.58, minor_radius=0.018, major_segments=48, minor_segments=10, location=(0.0, 0.0, 0.0)
    )
    opt1 = bpy.context.active_object
    opt1.name = "OptRing1"
    opt1.parent = piv_opt
    bpy.ops.object.shade_smooth()
    opt1.data.materials.append(cyan_em)

    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.72, minor_radius=0.014, major_segments=48, minor_segments=10, location=(0.0, 0.0, 0.0)
    )
    opt2 = bpy.context.active_object
    opt2.name = "OptRing2"
    opt2.rotation_euler = Euler((math.radians(28), math.radians(22), 0), "XYZ")
    opt2.parent = piv_opt
    bpy.ops.object.shade_smooth()
    opt2.data.materials.append(amber_em)

    pe.add_spot_light("Inf_HeroSpot", location=(1.2, -3.5, 4.0), target=(0.2, -1.7, 1.3), energy=360.0, color=(1.0, 0.86, 0.60), spot_deg=42.0)
    pe.add_area_light("Inf_ArchLight", location=(0.0, 1.8, 3.0), target=(0.0, 0.0, 1.2), energy=440.0, color=(0.14, 0.88, 1.0), size=2.8)
    pe.add_area_light("Inf_SideFill", location=(-3.2, -0.5, 2.2), target=(0.0, 0.0, 1.2), energy=220.0, color=(0.25, 0.72, 1.0), size=2.4)

    return {"scene": scene, "hero": hero, "piv_opt": piv_opt}


def render_informative_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["hero"]["root"])
    clear_anim(rig["piv_opt"])
    rig["hero"]["root"].location = Vector((0.55, -1.85, 0.0))
    rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(22)), "XYZ")
    rig["piv_opt"].location = Vector((0.55, -1.85, 1.55))
    rig["piv_opt"].scale = (0.001, 0.001, 0.001)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(1.6, -4.6, 1.8), target=(0.0, 0.2, 1.3), lens=28.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "03_influencia_informativa":
        # Plano abierto siguiendo la mirada del Heroe hacia la fila y el arco cyan
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.65, -4.35, 1.85), loc2=(0.95, -3.75, 1.62),
            tgt1=(0.05, 0.35, 1.38), tgt2=(-0.10, 0.75, 1.48),
            lens1=27.0, lens2=30.0,
        )
    elif shot_id == "04_ejemplo_restaurante":
        # Heroe camina suavemente para incorporarse al final de la fila popular!
        rig["hero"]["root"].location = Vector((0.85, -1.95, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["hero"]["root"].location = Vector((-0.18, -1.95, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=int(n_frames * 0.75))

        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(48)), "XYZ")
        rig["hero"]["root"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["hero"]["root"].rotation_euler = Euler((0, 0, 0.0), "XYZ")
        rig["hero"]["root"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.8))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(2.55, -2.55, 2.05), loc2=(2.15, -0.85, 1.78),
            tgt1=(0.10, -0.45, 1.25), tgt2=(-0.15, 0.55, 1.35),
            lens1=28.0, lens2=30.0,
        )
    elif shot_id == "05_duda_sincera":
        # Primer plano frontal-3/4 al Heroe mientras los anillos opticos cyan giran a su alrededor!
        rig["hero"]["root"].location = Vector((0.55, -1.85, 0.0))
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(160)), "XYZ")
        rig["piv_opt"].location = Vector((0.55, -1.85, 1.56))
        rig["piv_opt"].scale = (1.0, 1.0, 1.0)
        rig["piv_opt"].rotation_euler = Euler((0, 0, 0), "XYZ")
        rig["piv_opt"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["piv_opt"].rotation_euler = Euler((0, 0, math.radians(150)), "XYZ")
        rig["piv_opt"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.35, -4.35, 1.66), loc2=(1.25, -4.05, 1.60),
            tgt1=(0.55, -1.85, 1.48), tgt2=(0.55, -1.85, 1.52),
            lens1=34.0, lens2=38.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET C: TRIBUNAL NORMATIVO CARMESI & ALERTA AMIGDALA fMRI (SHOTS 06, 07, 10, 11)
# ==============================================================================
def build_stage_normative_tribunal_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S9NrmFloor", (0.016, 0.016, 0.028, 1.0), roughness=0.20, specular=0.76)
    pedestal_mat = pe.make_pbr_material("Mat_S9NrmPed", (0.04, 0.045, 0.07, 1.0), roughness=0.30, metallic=0.72)
    red_em = pe.make_emissive_material("Mat_S9NrmRed", pe.PALETTE["red_alert"], strength=7.5)
    cyan_em = pe.make_emissive_material("Mat_S9NrmCyan", pe.PALETTE["cyan"], strength=6.5)
    amber_em = pe.make_emissive_material("Mat_S9NrmAmber", pe.PALETTE["amber"], strength=6.0)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo de presion rojo rodeando al Heroe en (0, -1.35)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.78, minor_radius=0.032, major_segments=48, minor_segments=12, location=(0.0, -1.35, 0.03)
    )
    red_ring = bpy.context.active_object
    red_ring.name = "NormRedRing"
    bpy.ops.object.shade_smooth()
    red_ring.data.materials.append(red_em)

    hero = pe.create_minimal_character(
        "NormHero",
        role="subject",
        location=(0.0, -1.35, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["amber"],
    )

    # Semicirculo intimidante de 6 complices mirando directamente al Heroe
    crowd = [
        (-1.68, 0.25, -135),
        (-1.08, 0.85, -155),
        (-0.38, 1.15, -172),
        (0.38, 1.15, 172),
        (1.08, 0.85, 155),
        (1.68, 0.25, 135),
    ]
    for i, (cx, cy, rz) in enumerate(crowd):
        pe.create_minimal_character(
            f"Tribunal_{i}",
            role="shadow",
            location=(cx, cy, 0.0),
            rotation_z=math.radians(rz),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    # Pedestal trasero con comparacion obvia (barra verdadera cyan mediana vs barra falsa roja gigante)
    pe.add_box("CompareBase", size=(1.65, 0.45, 0.20), location=(0.0, 2.35, 0.10), mat=pedestal_mat, bevel=0.02)
    pe.add_box("BarTrueCyan", size=(0.14, 0.14, 1.55), location=(-0.38, 2.35, 0.98), mat=cyan_em, bevel=0.01)
    pe.add_box("BarWrongRed", size=(0.14, 0.14, 2.75), location=(0.38, 2.35, 1.58), mat=red_em, bevel=0.01)

    # Halo neural fMRI / Amigdala sobre la cabeza del Heroe (para Shot 11)
    piv_amyg = make_pivot("Piv_AmygdalaHalo", (0.0, -1.35, 1.66))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, segments=20, ring_count=12, location=(0.0, 0.0, 0.02))
    core = bpy.context.active_object
    core.name = "AmygCore"
    core.parent = piv_amyg
    bpy.ops.object.shade_smooth()
    core.data.materials.append(red_em)

    for idx, (rad, tilt) in enumerate([(0.34, 18), (0.48, -26), (0.62, 65)]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=rad, minor_radius=0.015, major_segments=42, minor_segments=10, location=(0.0, 0.0, 0.0)
        )
        hr = bpy.context.active_object
        hr.name = f"AmygRing_{idx}"
        hr.rotation_euler = Euler((math.radians(tilt), math.radians(idx * 35), 0), "XYZ")
        hr.parent = piv_amyg
        bpy.ops.object.shade_smooth()
        hr.data.materials.append(red_em if idx != 1 else amber_em)

    pe.add_spot_light("Nrm_HeroSpot", location=(0.0, -2.5, 4.1), target=(0.0, -1.35, 1.25), energy=360.0, color=(1.0, 0.72, 0.42), spot_deg=36.0)
    pe.add_area_light("Nrm_CrimsonWall", location=(0.0, 3.2, 2.6), target=(0.0, 0.4, 1.2), energy=420.0, color=(1.0, 0.12, 0.16), size=3.4)
    pe.add_area_light("Nrm_RimL", location=(-3.0, -1.2, 2.2), target=(0.0, -1.35, 1.3), energy=220.0, color=(1.0, 0.22, 0.22), size=2.0)

    return {"scene": scene, "hero": hero, "piv_amyg": piv_amyg}


def render_normative_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["hero"]["root"])
    clear_anim(rig["piv_amyg"])
    rig["hero"]["root"].rotation_euler = Euler((0, 0, 0.0), "XYZ")
    rig["piv_amyg"].scale = (0.001, 0.001, 0.001)

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0.0, -4.8, 1.9), target=(0.0, 0.2, 1.3), lens=28.0, dof_fstop=3.0)
    scene.camera = cam

    if shot_id == "06_influencia_normativa":
        # Plano dramatico sobre el Heroe atrapado ante el semicirculo rojo
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.85, -4.55, 2.25), loc2=(0.45, -3.75, 1.65),
            tgt1=(0.0, 0.05, 1.25), tgt2=(0.0, 0.45, 1.32),
            lens1=27.0, lens2=30.0,
        )
    elif shot_id == "07_sabes_que_mienten":
        # Sobre el hombro del Heroe mirando la comparacion obvia Cyan vs Rojo + los 6 actores
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.82, -2.55, 1.72), loc2=(0.55, -2.15, 1.68),
            tgt1=(0.0, 1.85, 1.48), tgt2=(0.0, 2.25, 1.55),
            lens1=28.0, lens2=32.0,
        )
    elif shot_id == "10_no_dudaban_temian":
        # Heroe mirando hacia camara (frente) en primer plano dramatico carmesi con las sombras cerrandose detras!
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(180)), "XYZ")
        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(-0.45, -4.15, 1.48), loc2=(0.35, -3.55, 1.54),
            tgt1=(0.0, -1.35, 1.38), tgt2=(0.0, -1.35, 1.44),
            lens1=31.0, lens2=36.0,
        )
    elif shot_id == "11_senales_cerebro":
        # Alerta neurociencia fMRI: anillos carmesi pulsando y girando en la cabeza del Heroe!
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(180)), "XYZ")
        rig["piv_amyg"].scale = (0.88, 0.88, 0.88)
        rig["piv_amyg"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_amyg"].scale = (1.12, 1.12, 1.12)
        rig["piv_amyg"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.5))
        rig["piv_amyg"].scale = (0.94, 0.94, 0.94)
        rig["piv_amyg"].keyframe_insert(data_path="scale", frame=n_frames)

        rig["piv_amyg"].rotation_euler = Euler((0, 0, 0), "XYZ")
        rig["piv_amyg"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["piv_amyg"].rotation_euler = Euler((0, 0, math.radians(160)), "XYZ")
        rig["piv_amyg"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(0.55, -3.75, 1.66), loc2=(-0.45, -3.35, 1.70),
            tgt1=(0.0, -1.35, 1.56), tgt2=(0.0, -1.35, 1.60),
            lens1=34.0, lens2=39.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# SET D: CABINA DE VOTO PRIVADO & GRAFICA 3D DE DESPLOME -66% (SHOTS 08, 09)
# ==============================================================================
def build_stage_private_vote_9x16():
    scene = pe.reset_scene()
    configure_fast_eevee_9x16(scene)

    floor_mat = pe.make_pbr_material("Mat_S9PrvFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    desk_mat = pe.make_pbr_material("Mat_S9Desk", (0.045, 0.06, 0.09, 1.0), roughness=0.30, metallic=0.68)
    glass_mat = pe.make_pbr_material("Mat_S9PrivacyGlass", (0.06, 0.16, 0.24, 1.0), roughness=0.14, metallic=0.20)
    cyan_em = pe.make_emissive_material("Mat_S9PrvCyan", pe.PALETTE["cyan"], strength=7.2)
    red_em = pe.make_emissive_material("Mat_S9PrvRed", pe.PALETTE["red_alert"], strength=7.0)
    amber_em = pe.make_emissive_material("Mat_S9PrvAmber", pe.PALETTE["amber"], strength=6.5)

    pe.add_box("Floor", size=(24, 24, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Malla cyan en el suelo
    for k in range(-4, 5):
        pe.add_box(f"PGridX_{k}", size=(8.0, 0.018, 0.008), location=(0, k * 0.85, 0.005), mat=cyan_em, bevel=0.0)
        pe.add_box(f"PGridY_{k}", size=(0.018, 8.0, 0.008), location=(k * 0.85, 0, 0.005), mat=cyan_em, bevel=0.0)

    # --- SUB-ESCENA 1 (X = 0): Cabina de Voto Privado (Shot 08) ---
    pe.add_box("VoteDesk", size=(1.35, 0.65, 0.92), location=(0.0, -0.35, 0.46), mat=desk_mat, bevel=0.02)
    pe.add_box("VotePaper", size=(0.42, 0.32, 0.02), location=(0.0, -0.35, 0.94), mat=amber_em, bevel=0.0)

    pe.create_minimal_character(
        "PrivateHero",
        role="subject",
        location=(0.0, -0.95, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["cyan"],
    )

    # Pantalla de privacidad montada en pivote que baja suavemente para bloquear a los 5 complices
    piv_screen = make_pivot("Piv_PrivacyScreen", (0.0, 0.25, 0.0))
    pe.add_box("PrivacyPanel", size=(2.2, 0.08, 2.2), location=(0.0, 0.0, 1.15), mat=glass_mat, bevel=0.01, parent=piv_screen)
    pe.add_box("PrivacyTopEdge", size=(2.24, 0.10, 0.06), location=(0.0, 0.0, 2.26), mat=cyan_em, bevel=0.0, parent=piv_screen)
    pe.add_box("PrivacyBotEdge", size=(2.24, 0.10, 0.06), location=(0.0, 0.0, 0.06), mat=amber_em, bevel=0.0, parent=piv_screen)

    for i, cx in enumerate([-1.4, -0.7, 0.0, 0.7, 1.4]):
        pe.create_minimal_character(
            f"BlockedCrowd_{i}",
            role="shadow",
            location=(cx, 1.45, 0.0),
            rotation_z=math.radians(180),
            pose="standing",
            expression="authoritative",
            accent_color=pe.PALETTE["red_alert"],
        )

    # --- SUB-ESCENA 2 (X = +8.5): Grafica 3D de Desplome -66% (Shot 09) ---
    gx = 8.5
    pe.add_box("ChartBase", size=(2.35, 0.95, 0.16), location=(gx, 0.0, 0.08), mat=desk_mat, bevel=0.02)
    for h in [0.85, 1.65, 2.45]:
        pe.add_box(f"ChartRef_{h}", size=(2.25, 0.02, 0.02), location=(gx, 0.35, h + 0.16), mat=amber_em, bevel=0.0)

    # Barra 1: VOZ ALTA (37% - Roja alta fija)
    piv_bar_pub = make_pivot("Piv_BarPublic", (gx - 0.55, 0.0, 0.16))
    pe.add_box("BarPublic", size=(0.56, 0.56, 2.55), location=(0.0, 0.0, 1.275), mat=red_em, bevel=0.02, parent=piv_bar_pub)

    # Barra 2: EN SECRETO (-66% -> Cyan baja suavemente de 2.55m a 0.85m!)
    piv_bar_prv = make_pivot("Piv_BarPrivate", (gx + 0.55, 0.0, 0.16))
    pe.add_box("BarPrivate", size=(0.56, 0.56, 2.55), location=(0.0, 0.0, 1.275), mat=cyan_em, bevel=0.02, parent=piv_bar_prv)

    pe.add_spot_light("Prv_HeroSpot", location=(0.0, -2.5, 4.0), target=(0.0, -0.8, 1.2), energy=360.0, color=(0.25, 0.88, 1.0), spot_deg=42.0)
    pe.add_area_light("Prv_BackRed", location=(0.0, 3.0, 2.4), target=(0.0, 1.3, 1.2), energy=340.0, color=(1.0, 0.16, 0.18), size=3.0)
    pe.add_spot_light("Prv_ChartSpot", location=(gx, -3.5, 4.2), target=(gx, 0.0, 1.3), energy=340.0, color=(0.85, 0.94, 1.0), spot_deg=48.0)

    return {
        "scene": scene,
        "piv_screen": piv_screen,
        "piv_bar_pub": piv_bar_pub,
        "piv_bar_prv": piv_bar_prv,
        "gx": gx,
    }


def render_private_vote_shot(rig, shot_id, n_frames):
    scene = rig["scene"]
    clear_anim(rig["piv_screen"])
    clear_anim(rig["piv_bar_prv"])

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=(0.0, -4.5, 1.8), target=(0.0, 0.0, 1.2), lens=28.0, dof_fstop=3.2)
    scene.camera = cam

    if shot_id == "08_prueba_en_privado":
        # Pantalla de privacidad desciende suavemente desde Z=+2.6 hasta Z=0.0 bloqueando las miradas rojas!
        rig["piv_screen"].location = Vector((0.0, 0.25, 2.55))
        rig["piv_screen"].keyframe_insert(data_path="location", frame=1)
        rig["piv_screen"].location = Vector((0.0, 0.25, 0.0))
        rig["piv_screen"].keyframe_insert(data_path="location", frame=int(n_frames * 0.68))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(1.45, -3.95, 2.05), loc2=(-1.15, -3.65, 1.65),
            tgt1=(0.0, 0.15, 1.32), tgt2=(0.0, -0.15, 1.24),
            lens1=28.0, lens2=30.0,
        )
    elif shot_id == "09_desplome_privado":
        gx = rig["gx"]
        # Barra cyan se desploma un 66% (escala Z de 1.0 -> 0.33) junto a la barra roja alta!
        rig["piv_bar_prv"].scale = (1.0, 1.0, 1.0)
        rig["piv_bar_prv"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_bar_prv"].scale = (1.0, 1.0, 0.33)
        rig["piv_bar_prv"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.62))

        set_cam_move(
            cam, tgt, 1, n_frames,
            loc1=(gx - 0.85, -4.85, 1.95), loc2=(gx + 0.55, -4.35, 1.58),
            tgt1=(gx, 0.0, 1.35), tgt2=(gx + 0.12, 0.0, 1.18),
            lens1=28.0, lens2=31.0,
        )

    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ORQUESTADOR PRINCIPAL S-009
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

    # SET A: Arena Dual + Cover HD
    set_a = ["01_hook_dos_fuerzas_open", "02_dos_motores_ocultos", "12_test_papel_cerrado", "13_si_cambia_respuesta", "14_cierre_loop_close"]
    need_cover = (not skip_cover) and (force or not os.path.exists(os.path.join(OUT_DIR, "cover_raw_9x16.png")))
    if any(should_render(s) for s in set_a) or need_cover:
        rig_a = build_stage_dual_arena_9x16()
        for sid in set_a:
            if should_render(sid):
                render_dual_arena_shot(rig_a, sid, shot_map[sid]["blenderFrames24"])
        if need_cover:
            render_cover_s009(rig_a)

    # SET B: Sala Informativa Cyan
    set_b = ["03_influencia_informativa", "04_ejemplo_restaurante", "05_duda_sincera"]
    if any(should_render(s) for s in set_b):
        rig_b = build_stage_informative_9x16()
        for sid in set_b:
            if should_render(sid):
                render_informative_shot(rig_b, sid, shot_map[sid]["blenderFrames24"])

    # SET C: Tribunal Normativo Carmesi + fMRI Amigdala
    set_c = ["06_influencia_normativa", "07_sabes_que_mienten", "10_no_dudaban_temian", "11_senales_cerebro"]
    if any(should_render(s) for s in set_c):
        rig_c = build_stage_normative_tribunal_9x16()
        for sid in set_c:
            if should_render(sid):
                render_normative_shot(rig_c, sid, shot_map[sid]["blenderFrames24"])

    # SET D: Cabina de Voto Privado + Grafica 3D -66%
    set_d = ["08_prueba_en_privado", "09_desplome_privado"]
    if any(should_render(s) for s in set_d):
        rig_d = build_stage_private_vote_9x16()
        for sid in set_d:
            if should_render(sid):
                render_private_vote_shot(rig_d, sid, shot_map[sid]["blenderFrames24"])

    print(f"\n[FIN S-009 BLENDER] Tiempo total: {(time.time() - t_global)/60:.2f} min", flush=True)


if __name__ == "__main__":
    main()
