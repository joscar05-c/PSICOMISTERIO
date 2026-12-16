# -*- coding: utf-8 -*-
"""
render_l03_7bugs.py — Renderizador 3D completo en Blender 3.6 LTS (16:9 Fast EEVEE)
para el Video Largo L-03 de PsicoMisterio:
"7 bugs de tu cerebro que sabotean tus decisiones" (Expediente #03 — Sesgos Cognitivos)

Caracteristicas clave:
- Lee src/largos/l03/l03_manifest.json para sincronizar frames exactos (24fps) de los 72 planos.
- 100% clips 3D animados (1280x720 @ 24fps, 4 samples Fast EEVEE, SSR OFF, soft shadows OFF, sombras 512, GTAO + Bloom + Filmic)
  optimizados para escalado nitido a 1920x1080 @ 30fps en Remotion.
- 7 mundos Noir Psicologico distintos construidos una sola vez por escenario:
  * A_CORE_BRAIN       (Prologo 01-06, Parche Mental 63-72 + Miniatura HD 16:9)
  * B_SPOTLIGHT        (Bug #01 Efecto Spotlight: 07-14)
  * C_SUNK_COST        (Bug #02 Costo Hundido: 15-22)
  * D_DUNNING_CURVE    (Bug #03 Dunning-Kruger: 23-30)
  * E_ECHO_CHAMBER     (Bug #04 Sesgo de Confirmacion: 31-38)
  * F_RADAR_FREQUENCY  (Bug #05 Baader-Meinhof: 39-46)
  * G_SCALE_ANCHOR     (Bug #06 Aversion a la Perdida 47-54 + Bug #07 Anclaje 55-62)
- REGLA PIVOTE: Toda geometria animada usa Empty pivote (Piv_*) para evitar deformaciones.
- Reanudable automaticamente (salta clips ya renderizados >10KB) y soporta CLI:
    --stages A_CORE_BRAIN,B_SPOTLIGHT
    --shots 01_hook_35000_decisiones
    --force | --only-thumb | --skip-thumb | --preview-stages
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

MANIFEST_PATH = os.path.join(ROOT, "src", "largos", "l03", "l03_manifest.json")
OUT_DIR = os.path.join(ROOT, "public", "renders", "l03")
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


def configure_fast_eevee_16x9(scene, samples=4, width=1280, height=720):
    pe.configure_eevee_noir(scene, width=width, height=height, fps=24, samples=samples)
    scene.eevee.use_ssr = False
    scene.eevee.use_soft_shadows = False
    scene.eevee.shadow_cube_size = "512"
    scene.eevee.shadow_cascade_size = "512"
    scene.eevee.use_gtao = True
    scene.eevee.gtao_distance = 0.55
    scene.eevee.bloom_intensity = 0.13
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


def set_cam_move(cam, tgt, f1, f2, loc1, loc2, tgt1, tgt2, lens1=34.0, lens2=34.0):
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
    print(f"[RENDER L-03] {shot_id}.mp4 ({n_frames}f) -> {dt:.2f}s ({dt/n_frames:.2f}s/f)", flush=True)


# ==============================================================================
# MUNDO A: A_CORE_BRAIN (PROLOGO 01-06, PARCHE MENTAL 63-72 + MINIATURA HD 16:9)
# ==============================================================================
def build_stage_core_brain():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3AFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    ped_mat = pe.make_pbr_material("Mat_L3APed", (0.04, 0.055, 0.085, 1.0), roughness=0.28, metallic=0.75)
    brain_lobe_mat = pe.make_pbr_material("Mat_L3BrainLobe", (0.08, 0.22, 0.34, 1.0), roughness=0.22, metallic=0.25)
    cyan_em = pe.make_emissive_material("Mat_L3ACyan", pe.PALETTE["cyan"], strength=4.6)
    red_em = pe.make_emissive_material("Mat_L3ARed", pe.PALETTE["red_alert"], strength=5.6)
    amber_em = pe.make_emissive_material("Mat_L3AAmber", pe.PALETTE["amber"], strength=5.0)
    em_em = pe.make_emissive_material("Mat_L3AEm", pe.PALETTE["emerald"], strength=5.2)

    pe.add_box("Floor", size=(28, 28, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillo observatorio en el suelo
    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.8, minor_radius=0.028, major_segments=64, minor_segments=12, location=(0.0, 0.4, 0.03)
    )
    floor_ring = bpy.context.active_object
    floor_ring.name = "BrainFloorRing"
    bpy.ops.object.shade_smooth()
    floor_ring.data.materials.append(cyan_em)

    # Pedestal central bajo el Nucleo Cerebral 3D
    pe.add_cylinder("BrainPedestal", radius=0.95, depth=0.32, location=(0.0, 0.85, 0.16), mat=ped_mat)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.98, minor_radius=0.022, major_segments=48, minor_segments=10, location=(0.0, 0.85, 0.33)
    )
    ped_ring = bpy.context.active_object
    ped_ring.name = "PedRing"
    bpy.ops.object.shade_smooth()
    ped_ring.data.materials.append(amber_em)

    # Nucleo Cerebral 3D esculpido (2 hemisferios de lobulos organicos + nucleo interior brillante)
    piv_brain = make_pivot("Piv_BrainCore", (0.0, 0.85, 1.65))
    lobe_offsets = [
        # Hemisferio Izquierdo (analitico / cyan)
        (-0.34, 0.25, 0.16, 0.34),
        (-0.42, -0.06, 0.22, 0.36),
        (-0.36, -0.34, 0.06, 0.30),
        (-0.28, 0.10, -0.18, 0.28),
        (-0.22, -0.22, -0.16, 0.26),
        # Hemisferio Derecho (impulsivo / glitches)
        (0.34, 0.25, 0.16, 0.34),
        (0.42, -0.06, 0.22, 0.36),
        (0.36, -0.34, 0.06, 0.30),
        (0.28, 0.10, -0.18, 0.28),
        (0.22, -0.22, -0.16, 0.26),
    ]
    for idx, (lx, ly, lz, rad) in enumerate(lobe_offsets):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rad, segments=20, ring_count=12, location=(lx, ly, lz))
        sp = bpy.context.active_object
        sp.name = f"BrainLobe_{idx}"
        sp.parent = piv_brain
        bpy.ops.object.shade_smooth()
        sp.data.materials.append(brain_lobe_mat)

    # Nucleo sinaptico interior
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, segments=20, ring_count=12, location=(0.0, 0.0, 0.02))
    core_sp = bpy.context.active_object
    core_sp.name = "BrainInnerCore"
    core_sp.parent = piv_brain
    bpy.ops.object.shade_smooth()
    core_sp.data.materials.append(cyan_em)

    # Anillos giroscopicos (Sistema 1 y Sistema 2)
    piv_sys = make_pivot("Piv_SysRings", (0.0, 0.85, 1.65))
    for idx, (rad, rot, mat) in enumerate([
        (1.08, (22, 0, 0), cyan_em),
        (1.28, (-28, 35, 0), amber_em),
    ]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=rad, minor_radius=0.018, major_segments=56, minor_segments=10, location=(0, 0, 0)
        )
        tr = bpy.context.active_object
        tr.name = f"SysRing_{idx}"
        tr.rotation_euler = Euler((math.radians(rot[0]), math.radians(rot[1]), 0), "XYZ")
        tr.parent = piv_sys
        bpy.ops.object.shade_smooth()
        tr.data.materials.append(mat)

    # 7 NODOS ROJOS "BUGS" orbitando alrededor del cerebro!
    piv_bugs = make_pivot("Piv_BugOrbit", (0.0, 0.85, 1.65))
    for k in range(7):
        ang = (2 * math.pi * k) / 7.0
        r = 1.48
        bx = math.cos(ang) * r
        by = math.sin(ang) * r
        bz = math.sin(ang * 2.0) * 0.42
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.11, location=(bx, by, bz))
        node = bpy.context.active_object
        node.name = f"BugNode_{k}"
        node.parent = piv_bugs
        node.data.materials.append(red_em)

    # Heroe observador a la derecha-frente (espacio limpio para encuadre cine 16:9)
    hero = pe.create_minimal_character(
        "CoreHero",
        role="subject",
        location=(1.85, -1.05, 0.0),
        rotation_z=math.radians(38),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    # Columnas arquitectonicas oscuras al fondo para profundidad 16:9
    for idx, (px, py) in enumerate([(-4.5, 4.2), (-2.2, 4.8), (2.2, 4.8), (4.5, 4.2)]):
        pe.add_box(f"ObsPillar_{idx}", size=(0.35, 0.35, 4.8), location=(px, py, 2.4), mat=ped_mat, bevel=0.02)

    pe.add_spot_light("A_HeroSpot", location=(2.2, -2.8, 4.2), target=(1.85, -1.05, 1.3), energy=360.0, color=(1.0, 0.84, 0.54), spot_deg=40.0)
    pe.add_area_light("A_CyanKey", location=(-3.2, -1.6, 2.8), target=(0.0, 0.85, 1.6), energy=420.0, color=(0.14, 0.86, 1.0), size=3.0)
    red_rim = pe.add_area_light("A_RedRim", location=(3.4, 2.6, 2.6), target=(0.0, 0.85, 1.6), energy=380.0, color=(1.0, 0.16, 0.20), size=3.0)

    return {
        "scene": scene,
        "hero": hero,
        "piv_brain": piv_brain,
        "piv_sys": piv_sys,
        "piv_bugs": piv_bugs,
        "floor_ring": floor_ring,
        "core_sp": core_sp,
        "red_rim": red_rim,
        "cyan_em": cyan_em,
        "em_em": em_em,
        "red_em": red_em,
    }


def render_core_brain_shot(rig, shot_id, n_frames, idx):
    scene = rig["scene"]
    for obj in [rig["piv_brain"], rig["piv_sys"], rig["piv_bugs"], rig["hero"]["root"], rig["red_rim"].data]:
        clear_anim(obj)

    is_antidote = idx >= 63
    rig["hero"]["root"].location = Vector((1.85, -1.05, 0.0))
    rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(38)), "XYZ")

    # Rotacion continua del cerebro y anillos
    rig["piv_brain"].rotation_euler = Euler((0, 0, math.radians((idx * 25) % 360)), "XYZ")
    rig["piv_brain"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_brain"].rotation_euler = Euler((0, 0, math.radians((idx * 25) % 360 + 48)), "XYZ")
    rig["piv_brain"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    rig["piv_sys"].rotation_euler = Euler((0, 0, 0), "XYZ")
    rig["piv_sys"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_sys"].rotation_euler = Euler((0, 0, math.radians(-85)), "XYZ")
    rig["piv_sys"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    if is_antidote:
        rig["piv_bugs"].scale = (0.55, 0.55, 0.55)
        rig["red_rim"].data.energy = 110.0
        rig["floor_ring"].data.materials.clear()
        rig["floor_ring"].data.materials.append(rig["em_em"])
        rig["core_sp"].data.materials.clear()
        rig["core_sp"].data.materials.append(rig["em_em"])
    else:
        rig["piv_bugs"].scale = (1.0, 1.0, 1.0)
        rig["red_rim"].data.energy = 380.0
        rig["floor_ring"].data.materials.clear()
        rig["floor_ring"].data.materials.append(rig["cyan_em"])
        rig["core_sp"].data.materials.clear()
        rig["core_sp"].data.materials.append(rig["cyan_em"])

    rig["piv_bugs"].rotation_euler = Euler((0, 0, math.radians((idx * 40) % 360)), "XYZ")
    rig["piv_bugs"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_bugs"].rotation_euler = Euler((0, 0, math.radians((idx * 40) % 360 + (60 if is_antidote else 135))), "XYZ")
    rig["piv_bugs"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    # 6 patrones de camara cine 16:9 rotando segun plano para cero monotonia
    cam_presets = [
        ((-1.2, -4.6, 2.05), (0.6, -4.1, 1.80), (0.35, 0.55, 1.48), (0.25, 0.65, 1.52), 34.0, 36.0),
        ((3.6, -3.4, 2.20), (2.4, -3.9, 1.72), (0.2, 0.65, 1.55), (0.0, 0.85, 1.60), 32.0, 35.0),
        ((-2.6, -3.2, 1.65), (-1.4, -2.8, 1.95), (0.0, 0.85, 1.62), (0.0, 0.85, 1.65), 36.0, 40.0),
        ((0.4, -5.2, 2.75), (-0.8, -4.5, 2.15), (0.4, 0.35, 1.42), (0.2, 0.65, 1.52), 30.0, 33.0),
        ((2.6, -2.8, 1.62), (1.8, -3.4, 1.58), (1.35, -0.55, 1.44), (0.45, 0.45, 1.55), 35.0, 33.0),
        ((-0.5, -3.9, 1.45), (0.7, -3.5, 1.75), (0.15, 0.75, 1.58), (0.0, 0.85, 1.62), 34.0, 38.0),
    ]
    p = cam_presets[idx % len(cam_presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


def render_thumb_l03(rig):
    """Miniatura 16:9 HD (1280x720): Cerebro 3D + 7 Bugs Rojos + Heroe a la DERECHA, espacio oscuro limpio a la IZQUIERDA."""
    scene = rig["scene"]
    configure_fast_eevee_16x9(scene, samples=24, width=1280, height=720)
    scene.render.image_settings.file_format = "PNG"

    for obj in [rig["piv_brain"], rig["piv_sys"], rig["piv_bugs"], rig["hero"]["root"], rig["red_rim"].data]:
        clear_anim(obj)
    rig["piv_brain"].rotation_euler = Euler((0, 0, math.radians(18)), "XYZ")
    rig["piv_bugs"].scale = (1.02, 1.02, 1.02)
    rig["piv_bugs"].rotation_euler = Euler((0, 0, math.radians(24)), "XYZ")
    rig["red_rim"].data.energy = 480.0
    rig["floor_ring"].data.materials.clear()
    rig["floor_ring"].data.materials.append(rig["red_em"])
    rig["core_sp"].data.materials.clear()
    rig["core_sp"].data.materials.append(rig["cyan_em"])

    # Heroe mirando al frente justo a la derecha del cerebro para encuadre dual en mitad derecha!
    rig["hero"]["root"].location = Vector((1.22, -0.45, 0.0))
    rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(170)), "XYZ")

    # Camara apuntando a X=-1.10 coloca Cerebro + 7 Bugs + Heroe completo en la MITAD DERECHA (espacio libre izquierda para texto CTR)!
    cam, tgt = pe.create_camera(
        "Cam_Thumb_L03", location=(-1.55, -5.05, 1.68), target=(-0.95, 0.35, 1.48), lens=30.0, dof_fstop=2.8
    )
    scene.camera = cam
    out_png = os.path.join(OUT_DIR, "thumb_raw_16x9.png")
    scene.render.filepath = out_png
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"[THUMB HD L-03] thumb_raw_16x9.png (1280x720) -> {time.time()-t0:.2f}s", flush=True)
    configure_fast_eevee_16x9(scene)


# ==============================================================================
# MUNDO B: B_SPOTLIGHT (BUG #01 — EFECTO SPOTLIGHT: 07-14)
# ==============================================================================
def build_stage_spotlight():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3BFloor", (0.014, 0.020, 0.035, 1.0), roughness=0.20, specular=0.76)
    amber_em = pe.make_emissive_material("Mat_L3BAmber", pe.PALETTE["amber"], strength=6.5)
    cyan_em = pe.make_emissive_material("Mat_L3BCyan", pe.PALETTE["cyan"], strength=6.2)
    red_em = pe.make_emissive_material("Mat_L3BRed", pe.PALETTE["red_alert"], strength=6.0)

    pe.add_box("Floor", size=(28, 28, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Foco central gigante sobre el Heroe
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.88, minor_radius=0.032, major_segments=56, minor_segments=12, location=(0.0, 0.0, 0.03)
    )
    hero_ring = bpy.context.active_object
    hero_ring.name = "HeroSpotRing"
    bpy.ops.object.shade_smooth()
    hero_ring.data.materials.append(red_em)

    piv_beam = make_pivot("Piv_HeroSpotBeam", (0.0, 0.0, 0.0))
    pe.add_box("SpotBeamL", size=(0.04, 0.04, 4.4), location=(-0.86, 0.0, 2.2), mat=amber_em, bevel=0.0, parent=piv_beam)
    pe.add_box("SpotBeamR", size=(0.04, 0.04, 4.4), location=(0.86, 0.0, 2.2), mat=amber_em, bevel=0.0, parent=piv_beam)

    hero = pe.create_minimal_character(
        "SpotHero",
        role="subject",
        location=(0.0, 0.0, 0.0),
        rotation_z=math.radians(180),
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["red_alert"],
    )

    # 8 personas alrededor mirando HACIA AFUERA (cada una dentro de su propio foco cyan/ambar -> nadie mira al Heroe!)
    for i in range(8):
        ang = (2 * math.pi * i) / 8.0 + 0.35
        r = 3.1
        px, py = math.cos(ang) * r, math.sin(ang) * r
        # Rotacion mirando hacia afuera radialmente (lejos del centro!)
        out_rot = ang - math.pi / 2.0
        pe.create_minimal_character(
            f"SelfCrowd_{i}",
            role="shadow",
            location=(px, py, 0.0),
            rotation_z=out_rot,
            pose="standing",
            expression="neutral",
            accent_color=pe.PALETTE["cyan"],
        )
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.52, minor_radius=0.020, major_segments=36, minor_segments=10, location=(px, py, 0.03)
        )
        cr = bpy.context.active_object
        cr.name = f"CrowdSelfRing_{i}"
        bpy.ops.object.shade_smooth()
        cr.data.materials.append(cyan_em)

        # Pequeña esfera flotante frente a cada persona (su propio foco de preocupacion)
        ox, oy = math.cos(ang) * (r + 0.65), math.sin(ang) * (r + 0.65)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, segments=14, ring_count=10, location=(ox, oy, 1.48))
        orb = bpy.context.active_object
        orb.name = f"SelfOrb_{i}"
        bpy.ops.object.shade_smooth()
        orb.data.materials.append(amber_em)

    pe.add_spot_light("B_MainSpot", location=(0.0, -0.5, 5.2), target=(0.0, 0.0, 1.1), energy=650.0, color=(1.0, 0.88, 0.64), spot_deg=32.0)
    pe.add_area_light("B_CyanFill", location=(-4.2, -3.5, 2.8), target=(0.0, 0.0, 1.2), energy=260.0, color=(0.14, 0.82, 1.0), size=3.5)
    pe.add_area_light("B_BackRim", location=(4.2, 3.8, 2.8), target=(0.0, 0.0, 1.2), energy=260.0, color=(0.20, 0.72, 1.0), size=3.5)

    return {"scene": scene, "hero_ring": hero_ring, "piv_beam": piv_beam, "red_em": red_em, "cyan_em": cyan_em}


def render_spotlight_shot(rig, shot_id, n_frames, local_i):
    scene = rig["scene"]
    clear_anim(rig["piv_beam"])
    rig["piv_beam"].rotation_euler = Euler((0, 0, math.radians(local_i * 35)), "XYZ")
    rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_beam"].rotation_euler = Euler((0, 0, math.radians(local_i * 35 + 65)), "XYZ")
    rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    rig["hero_ring"].data.materials.clear()
    rig["hero_ring"].data.materials.append(rig["cyan_em"] if local_i >= 6 else rig["red_em"])

    presets = [
        ((0.0, -4.4, 1.85), (0.8, -3.6, 1.62), (0.0, 0.0, 1.32), (0.0, 0.0, 1.38), 32.0, 36.0),
        ((-3.8, -4.8, 3.15), (-1.2, -5.4, 2.65), (0.0, 0.0, 1.15), (0.0, 0.2, 1.22), 28.0, 30.0),
        ((0.5, -2.9, 1.52), (-0.5, -2.6, 1.58), (0.0, 0.0, 1.42), (0.0, 0.0, 1.46), 38.0, 42.0),
        ((4.4, -4.2, 3.35), (2.2, -5.2, 2.45), (0.0, 0.0, 1.10), (0.0, 0.0, 1.25), 26.0, 30.0),
        ((-2.2, -3.6, 1.72), (1.8, -3.8, 1.85), (0.0, 0.0, 1.32), (0.3, 0.2, 1.35), 32.0, 34.0),
        ((3.6, 2.6, 2.45), (4.8, -1.2, 2.10), (1.4, 1.1, 1.32), (0.0, 0.0, 1.30), 30.0, 32.0),
        ((-1.6, -4.2, 1.65), (1.2, -4.4, 1.95), (0.0, 0.0, 1.35), (0.0, 0.0, 1.38), 32.0, 34.0),
        ((0.0, -5.4, 2.85), (0.0, -4.2, 1.75), (0.0, 0.0, 1.25), (0.0, 0.0, 1.38), 28.0, 34.0),
    ]
    p = presets[local_i % len(presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# MUNDO C: C_SUNK_COST (BUG #02 — COSTO HUNDIDO: 15-22)
# ==============================================================================
def build_stage_sunk_cost():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3CFloor", (0.015, 0.018, 0.032, 1.0), roughness=0.22, specular=0.74)
    step_mat = pe.make_pbr_material("Mat_L3CStep", (0.04, 0.048, 0.075, 1.0), roughness=0.30, metallic=0.68)
    red_em = pe.make_emissive_material("Mat_L3CRed", pe.PALETTE["red_alert"], strength=6.6)
    amber_em = pe.make_emissive_material("Mat_L3CAmber", pe.PALETTE["amber"], strength=6.0)
    em_em = pe.make_emissive_material("Mat_L3CEm", pe.PALETTE["emerald"], strength=6.8)

    pe.add_box("Floor", size=(28, 28, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Pozo rojo a la izquierda (X = -2.2) con anillos concentricos descendentes y pila de bloques dorados perdidos
    for k, (r, z) in enumerate([(1.45, 0.03), (1.05, 0.06), (0.65, 0.09)]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=r, minor_radius=0.028, major_segments=48, minor_segments=10, location=(-2.0, 0.4, z)
        )
        pr = bpy.context.active_object
        pr.name = f"PitRing_{k}"
        bpy.ops.object.shade_smooth()
        pr.data.materials.append(red_em)

    # Pila de bloques de "inversion perdida" dentro del pozo (pivote para animar acumulacion)
    piv_gold = make_pivot("Piv_GoldStack", (-2.0, 0.4, 0.0))
    stack_pos = [
        (-0.35, -0.20, 0.25, 0.55), (0.30, -0.15, 0.25, 0.52), (0.0, 0.30, 0.25, 0.58),
        (-0.12, 0.02, 0.72, 0.48), (0.28, 0.18, 0.68, 0.44), (0.04, 0.06, 1.15, 0.42),
    ]
    for i, (gx, gy, gz, sz) in enumerate(stack_pos):
        pe.add_box(f"GoldBlock_{i}", size=(sz, sz, 0.40), location=(gx, gy, gz), mat=amber_em if i % 2 == 0 else step_mat, bevel=0.02, parent=piv_gold)

    # Cuerda / haz rojo atando al Heroe hacia el pozo (se rompe en Shot 22!)
    piv_chain = make_pivot("Piv_RedTether", (-2.0, 0.4, 0.95))
    pe.add_box("RedTether", size=(2.05, 0.05, 0.05), location=(1.025, 0.0, 0.0), mat=red_em, bevel=0.0, parent=piv_chain)

    # Heroe en el centro tironeado entre el pozo rojo (-2.0) y el puente esmeralda (+2.5)!
    hero = pe.create_minimal_character(
        "SunkHero",
        role="subject",
        location=(0.05, 0.4, 0.0),
        rotation_z=math.radians(90),
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["amber"],
    )

    # Puente luminoso ESMERALDA de salida libre a la derecha (X = +2.4 .. +5.2)
    pe.add_box("ExitBridge", size=(3.2, 1.35, 0.14), location=(3.2, 0.4, 0.07), mat=step_mat, bevel=0.02)
    pe.add_box("ExitEdgeF", size=(3.2, 0.05, 0.05), location=(3.2, -0.26, 0.15), mat=em_em, bevel=0.0)
    pe.add_box("ExitEdgeB", size=(3.2, 0.05, 0.05), location=(3.2, 1.06, 0.15), mat=em_em, bevel=0.0)
    # Portal esmeralda al final del puente
    pe.add_box("PortalL", size=(0.14, 0.14, 2.8), location=(4.4, -0.22, 1.4), mat=em_em, bevel=0.01)
    pe.add_box("PortalR", size=(0.14, 0.14, 2.8), location=(4.4, 1.02, 1.4), mat=em_em, bevel=0.01)
    pe.add_box("PortalTop", size=(0.14, 1.38, 0.14), location=(4.4, 0.40, 2.82), mat=em_em, bevel=0.01)

    pe.add_spot_light("C_HeroSpot", location=(0.2, -2.5, 4.2), target=(0.05, 0.4, 1.25), energy=360.0, color=(1.0, 0.84, 0.56), spot_deg=42.0)
    pe.add_area_light("C_PitRed", location=(-2.5, 0.4, 3.2), target=(-2.0, 0.4, 0.5), energy=420.0, color=(1.0, 0.14, 0.18), size=2.4)
    pe.add_area_light("C_ExitEm", location=(4.0, 0.4, 3.0), target=(2.8, 0.4, 1.2), energy=380.0, color=(0.12, 0.96, 0.65), size=2.6)

    return {"scene": scene, "hero": hero, "piv_gold": piv_gold, "piv_chain": piv_chain}


def render_sunk_cost_shot(rig, shot_id, n_frames, local_i):
    scene = rig["scene"]
    for obj in [rig["hero"]["root"], rig["piv_gold"], rig["piv_chain"]]:
        clear_anim(obj)

    rig["hero"]["root"].location = Vector((0.05, 0.4, 0.0))
    rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(90)), "XYZ")
    rig["piv_gold"].scale = (1.0, 1.0, 1.0)
    rig["piv_chain"].scale = (1.0, 1.0, 1.0)

    if local_i == 7:
        # Shot 22 (Antidoto): el lazo rojo desaparece y el Heroe gira hacia el puente esmeralda!
        rig["piv_chain"].scale = (0.001, 0.001, 0.001)
        rig["hero"]["root"].rotation_euler = Euler((0, 0, math.radians(-90)), "XYZ")
        rig["hero"]["root"].location = Vector((0.25, 0.4, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=1)
        rig["hero"]["root"].location = Vector((1.65, 0.4, 0.0))
        rig["hero"]["root"].keyframe_insert(data_path="location", frame=n_frames)
    elif local_i in (2, 3):
        rig["piv_gold"].scale = (1.0, 1.0, 0.65)
        rig["piv_gold"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_gold"].scale = (1.0, 1.0, 1.18)
        rig["piv_gold"].keyframe_insert(data_path="scale", frame=n_frames)

    presets = [
        ((0.4, -5.2, 2.15), (-0.8, -4.6, 1.85), (0.2, 0.4, 1.15), (-0.3, 0.4, 1.22), 30.0, 33.0),
        ((-3.8, -3.6, 2.35), (-2.2, -4.2, 1.85), (-1.4, 0.4, 1.05), (-0.8, 0.4, 1.20), 32.0, 34.0),
        ((-1.2, -3.8, 1.65), (-2.6, -3.2, 2.05), (-1.6, 0.4, 0.95), (-1.9, 0.4, 1.12), 34.0, 38.0),
        ((2.2, -5.2, 2.45), (0.4, -4.8, 1.92), (0.4, 0.4, 1.22), (-0.4, 0.4, 1.22), 29.0, 32.0),
        ((1.2, -3.2, 1.68), (-0.4, -2.9, 1.58), (0.05, 0.4, 1.38), (-0.25, 0.4, 1.36), 36.0, 40.0),
        ((-3.4, -4.2, 1.85), (-1.8, -4.8, 2.25), (-0.6, 0.4, 1.25), (0.2, 0.4, 1.28), 32.0, 30.0),
        ((0.8, -4.4, 1.72), (2.4, -4.0, 1.82), (0.8, 0.4, 1.25), (1.8, 0.4, 1.32), 32.0, 34.0),
        ((-0.6, -4.4, 1.78), (2.6, -3.8, 1.75), (1.2, 0.4, 1.30), (2.8, 0.4, 1.38), 30.0, 34.0),
    ]
    p = presets[local_i % len(presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# MUNDO D: D_DUNNING_CURVE (BUG #03 — EFECTO DUNNING-KRUGER: 23-30)
# ==============================================================================
def build_stage_dunning_curve():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3DFloor", (0.014, 0.022, 0.038, 1.0), roughness=0.20, specular=0.76)
    col_mat = pe.make_pbr_material("Mat_L3DCol", (0.04, 0.055, 0.088, 1.0), roughness=0.28, metallic=0.72)
    red_em = pe.make_emissive_material("Mat_L3DRed", pe.PALETTE["red_alert"], strength=6.5)
    amber_em = pe.make_emissive_material("Mat_L3DAmber", pe.PALETTE["amber"], strength=6.2)
    cyan_em = pe.make_emissive_material("Mat_L3DCyan", pe.PALETTE["cyan"], strength=6.2)
    em_em = pe.make_emissive_material("Mat_L3DEm", pe.PALETTE["emerald"], strength=6.5)

    pe.add_box("Floor", size=(28, 28, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Malla cyan tenue
    for k in range(-4, 5):
        pe.add_box(f"DGridX_{k}", size=(10.0, 0.018, 0.008), location=(0, k * 0.9, 0.005), mat=cyan_em, bevel=0.0)
        pe.add_box(f"DGridY_{k}", size=(0.018, 8.0, 0.008), location=(k * 1.1, 0, 0.005), mat=cyan_em, bevel=0.0)

    # Curva 3D monumental de Dunning-Kruger (11 columnas formando Pico -> Valle -> Meseta con margen superior limpio!)
    curve_heights = [0.52, 1.42, 2.02, 1.42, 0.72, 0.42, 0.62, 0.94, 1.24, 1.50, 1.72]
    for i, h in enumerate(curve_heights):
        x = -3.5 + i * 0.70
        pe.add_box(f"DKCol_{i}", size=(0.56, 0.72, h), location=(x, 0.6, h / 2.0), mat=col_mat, bevel=0.02)
        cap_mat = red_em if i in (1, 2, 3) else (cyan_em if i in (4, 5, 6) else em_em)
        pe.add_box(f"DKCap_{i}", size=(0.58, 0.74, 0.08), location=(x, 0.6, h + 0.04), mat=cap_mat, bevel=0.0)

    # Novato confiado en la CIMA del Monte de la Confianza Ciega (col 2: x=-2.1, h=2.02)
    pe.create_minimal_character(
        "PeakNovice",
        role="highlighted",
        location=(-2.1, 0.6, 2.10),
        rotation_z=math.radians(180),
        pose="standing",
        expression="authoritative",
        accent_color=pe.PALETTE["red_alert"],
    )

    # Sujeto pensativo en el Valle (col 5: x=0.0, h=0.42)
    pe.create_minimal_character(
        "ValleyThinker",
        role="subject",
        location=(0.0, 0.6, 0.50),
        rotation_z=math.radians(180),
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["cyan"],
    )

    # Experto sereno en la Meseta (col 10: x=+3.5, h=1.72)
    pe.create_minimal_character(
        "PlateauExpert",
        role="highlighted",
        location=(3.5, 0.6, 1.80),
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["emerald"],
    )

    pe.add_spot_light("D_PeakSpot", location=(-2.1, -2.5, 5.6), target=(-2.1, 0.6, 2.9), energy=420.0, color=(1.0, 0.25, 0.25), spot_deg=36.0)
    pe.add_spot_light("D_ValleySpot", location=(0.0, -2.5, 4.5), target=(0.0, 0.6, 1.4), energy=320.0, color=(0.18, 0.86, 1.0), spot_deg=40.0)
    pe.add_spot_light("D_ExpertSpot", location=(3.5, -2.5, 5.4), target=(3.5, 0.6, 2.6), energy=380.0, color=(0.14, 0.96, 0.68), spot_deg=38.0)
    pe.add_area_light("D_Back", location=(0.5, 4.2, 3.8), target=(0.5, 0.6, 1.8), energy=300.0, color=(0.35, 0.65, 1.0), size=5.0)

    return {"scene": scene}


def render_dunning_shot(rig, shot_id, n_frames, local_i):
    scene = rig["scene"]
    presets = [
        ((-0.8, -7.8, 2.65), (1.2, -7.6, 2.55), (0.3, 0.6, 2.05), (0.5, 0.6, 2.05), 30.0, 32.0),
        ((-4.0, -3.6, 3.45), (-1.5, -3.4, 3.35), (-2.1, 0.6, 2.95), (-2.1, 0.6, 3.08), 34.0, 38.0),
        ((-2.4, -6.4, 2.85), (-0.4, -6.2, 2.35), (-1.2, 0.6, 2.25), (-0.5, 0.6, 1.85), 30.0, 32.0),
        ((-1.4, -3.8, 3.55), (-2.8, -3.2, 3.25), (-2.1, 0.6, 3.05), (-2.1, 0.6, 3.05), 35.0, 39.0),
        ((0.4, -7.6, 2.35), (-1.6, -7.0, 2.95), (-0.4, 0.6, 1.95), (-1.4, 0.6, 2.45), 29.0, 31.0),
        ((0.8, -4.4, 1.85), (3.8, -4.0, 2.95), (0.6, 0.6, 1.45), (3.2, 0.6, 2.65), 32.0, 35.0),
        ((2.2, -5.8, 2.85), (4.4, -4.8, 3.15), (2.4, 0.6, 2.35), (3.4, 0.6, 2.70), 31.0, 34.0),
        ((1.6, -8.0, 2.75), (-0.6, -7.8, 2.65), (0.6, 0.6, 2.05), (0.3, 0.6, 2.05), 29.0, 31.0),
    ]
    p = presets[local_i % len(presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# MUNDO E: E_ECHO_CHAMBER (BUG #04 — SESGO DE CONFIRMACION: 31-38)
# ==============================================================================
def build_stage_echo_chamber():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3EFloor", (0.015, 0.018, 0.030, 1.0), roughness=0.18, specular=0.82)
    mirror_mat = pe.make_pbr_material("Mat_L3Mirror", (0.05, 0.07, 0.11, 1.0), roughness=0.10, metallic=0.88)
    red_em = pe.make_emissive_material("Mat_L3ERed", pe.PALETTE["red_alert"], strength=6.6)
    cyan_em = pe.make_emissive_material("Mat_L3ECyan", pe.PALETTE["cyan"], strength=6.8)
    amber_em = pe.make_emissive_material("Mat_L3EAmber", pe.PALETTE["amber"], strength=6.0)

    pe.add_box("Floor", size=(28, 28, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # 6 monolitos espejo formando camara de eco alrededor del Heroe (abierta por delante para camara limpia!)
    mirror_specs = [
        (-2.05, -0.45, 22),
        (-1.65, 1.35, -32),
        (-0.58, 2.25, -78),
        (0.58, 2.25, 78),
        (1.65, 1.35, 32),
        (2.05, -0.45, -22),
    ]
    gate_l = None
    gate_r = None
    for i, (mx, my, rz) in enumerate(mirror_specs):
        piv = make_pivot(f"Piv_Mirror_{i}", (mx, my, 0.0))
        piv.rotation_euler = Euler((0, 0, math.radians(rz)), "XYZ")
        pe.add_box(f"MirrorBody_{i}", size=(0.14, 1.25, 3.2), location=(0, 0, 1.6), mat=mirror_mat, bevel=0.01, parent=piv)
        pe.add_box(f"MirrorTrim_{i}", size=(0.16, 1.28, 0.06), location=(0, 0, 3.22), mat=red_em, bevel=0.0, parent=piv)
        pe.add_box(f"MirrorBase_{i}", size=(0.16, 1.28, 0.06), location=(0, 0, 0.04), mat=red_em, bevel=0.0, parent=piv)
        if i == 2:
            gate_l = piv
        if i == 3:
            gate_r = piv

    # Anillos de eco rojo girando alrededor del torso del Heroe (rostro 100% despejado!)
    piv_echo = make_pivot("Piv_EchoRings", (0.0, 0.4, 0.88))
    for k, (rad, tilt) in enumerate([(0.95, 12), (1.32, -18)]):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=rad, minor_radius=0.022, major_segments=52, minor_segments=10, location=(0, 0, 0)
        )
        er = bpy.context.active_object
        er.name = f"EchoRing_{k}"
        er.rotation_euler = Euler((math.radians(tilt), 0, 0), "XYZ")
        er.parent = piv_echo
        bpy.ops.object.shade_smooth()
        er.data.materials.append(red_em if k == 0 else amber_em)

    # Haces cyan de "pruebas externas" detras de la camara (visibles al abrirse las puertas en Shot 38!)
    for idx, tx in enumerate([-0.9, 0.0, 0.9]):
        pe.add_box(f"TruthBeam_{idx}", size=(0.07, 0.07, 4.0), location=(tx, 3.8, 2.0), mat=cyan_em, bevel=0.0)

    hero = pe.create_minimal_character(
        "EchoHero",
        role="subject",
        location=(0.0, 0.4, 0.0),
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    pe.add_spot_light("E_HeroSpot", location=(0.0, -2.5, 4.2), target=(0.0, 0.4, 1.3), energy=360.0, color=(1.0, 0.78, 0.48), spot_deg=38.0)
    pe.add_area_light("E_RedEcho", location=(-2.4, -1.8, 2.2), target=(0.0, 0.4, 1.3), energy=320.0, color=(1.0, 0.14, 0.18), size=2.4)
    pe.add_area_light("E_CyanOut", location=(0.0, 5.2, 2.6), target=(0.0, 2.0, 1.5), energy=440.0, color=(0.14, 0.88, 1.0), size=3.4)

    return {"scene": scene, "piv_echo": piv_echo, "gate_l": gate_l, "gate_r": gate_r}


def render_echo_shot(rig, shot_id, n_frames, local_i):
    scene = rig["scene"]
    for obj in [rig["piv_echo"], rig["gate_l"], rig["gate_r"]]:
        clear_anim(obj)

    rig["gate_l"].location = Vector((-0.58, 2.25, 0.0))
    rig["gate_r"].location = Vector((0.58, 2.25, 0.0))
    rig["piv_echo"].scale = (1.0, 1.0, 1.0)
    rig["piv_echo"].rotation_euler = Euler((0, 0, math.radians(local_i * 40)), "XYZ")
    rig["piv_echo"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_echo"].rotation_euler = Euler((0, 0, math.radians(local_i * 40 + 110)), "XYZ")
    rig["piv_echo"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    if local_i == 7:
        # Shot 38 (Antidoto): los espejos traseros se abren dejando entrar los haces cyan de verdad!
        rig["gate_l"].location = Vector((-0.58, 2.25, 0.0))
        rig["gate_l"].keyframe_insert(data_path="location", frame=1)
        rig["gate_l"].location = Vector((-1.95, 2.25, 0.0))
        rig["gate_l"].keyframe_insert(data_path="location", frame=int(n_frames * 0.65))

        rig["gate_r"].location = Vector((0.58, 2.25, 0.0))
        rig["gate_r"].keyframe_insert(data_path="location", frame=1)
        rig["gate_r"].location = Vector((1.95, 2.25, 0.0))
        rig["gate_r"].keyframe_insert(data_path="location", frame=int(n_frames * 0.65))

        rig["piv_echo"].scale = (1.0, 1.0, 1.0)
        rig["piv_echo"].keyframe_insert(data_path="scale", frame=1)
        rig["piv_echo"].scale = (0.001, 0.001, 0.001)
        rig["piv_echo"].keyframe_insert(data_path="scale", frame=int(n_frames * 0.7))

    presets = [
        ((0.0, -4.4, 1.82), (0.9, -3.9, 1.65), (0.0, 0.4, 1.35), (0.0, 0.4, 1.38), 32.0, 35.0),
        ((-2.2, -3.8, 2.25), (-0.8, -4.2, 1.75), (0.0, 0.6, 1.32), (0.0, 0.5, 1.36), 31.0, 34.0),
        ((1.8, -3.4, 1.62), (-1.4, -3.5, 1.68), (0.0, 0.4, 1.38), (0.0, 0.4, 1.42), 34.0, 36.0),
        ((0.0, -2.9, 1.54), (0.5, -2.5, 1.60), (0.0, 0.4, 1.44), (0.0, 0.4, 1.48), 38.0, 42.0),
        ((-1.6, -4.6, 2.65), (1.6, -4.4, 2.15), (0.0, 0.7, 1.35), (0.0, 0.6, 1.38), 29.0, 32.0),
        ((2.2, -3.9, 1.95), (0.6, -3.3, 1.55), (0.0, 0.5, 1.35), (0.0, 0.4, 1.40), 32.0, 36.0),
        ((-0.9, -3.7, 1.55), (0.9, -3.4, 1.72), (0.0, 0.4, 1.38), (0.0, 0.4, 1.42), 34.0, 38.0),
        ((0.0, -4.6, 1.78), (0.0, -3.6, 1.62), (0.0, 1.0, 1.42), (0.0, 1.6, 1.52), 31.0, 35.0),
    ]
    p = presets[local_i % len(presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# MUNDO F: F_RADAR_FREQUENCY (BUG #05 — EFECTO BAADER-MEINHOF: 39-46)
# ==============================================================================
def build_stage_radar_frequency():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3FFloor", (0.012, 0.022, 0.038, 1.0), roughness=0.20, specular=0.78)
    pillar_mat = pe.make_pbr_material("Mat_L3FPillar", (0.038, 0.052, 0.082, 1.0), roughness=0.30, metallic=0.68)
    cyan_em = pe.make_emissive_material("Mat_L3FCyan", pe.PALETTE["cyan"], strength=6.4)
    amber_em = pe.make_emissive_material("Mat_L3FAmber", pe.PALETTE["amber"], strength=7.2)

    pe.add_box("Floor", size=(30, 30, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # Anillos concentricos de radar en el suelo
    for r in [1.1, 2.2, 3.4, 4.6]:
        bpy.ops.mesh.primitive_torus_add(
            major_radius=r, minor_radius=0.018, major_segments=64, minor_segments=10, location=(0.0, 0.4, 0.02)
        )
        rr = bpy.context.active_object
        rr.name = f"RadarRing_{r}"
        bpy.ops.object.shade_smooth()
        rr.data.materials.append(cyan_em)

    # Brazo rotatorio del radar (pivote central)
    piv_radar = make_pivot("Piv_RadarArm", (0.0, 0.4, 0.05))
    pe.add_box("RadarBeamArm", size=(4.6, 0.05, 0.02), location=(2.3, 0.0, 0.0), mat=cyan_em, bevel=0.0, parent=piv_radar)

    # Ciudad de 20 pilares oscuros donde 6 pilares tienen balizas ambar brillantes (patrones destacados por el SAR!)
    highlighted = {1, 4, 7, 11, 14, 18}
    idx = 0
    for gx in [-3.6, -2.0, -0.8, 0.8, 2.0, 3.6]:
        for gy in [-0.8, 1.4, 3.0, 4.4]:
            if abs(gx) < 1.2 and abs(gy - 0.4) < 1.4:
                continue
            h = 1.4 + ((idx * 37) % 18) * 0.11
            pe.add_box(f"CityPillar_{idx}", size=(0.48, 0.48, h), location=(gx, gy, h / 2.0), mat=pillar_mat, bevel=0.02)
            if idx in highlighted:
                pe.add_box(f"Beacon_{idx}", size=(0.14, 0.52, h * 0.85), location=(gx, gy, h / 2.0), mat=amber_em, bevel=0.0)
            idx += 1

    hero = pe.create_minimal_character(
        "RadarHero",
        role="subject",
        location=(0.0, 0.4, 0.0),
        rotation_z=math.radians(180),
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    pe.add_spot_light("F_HeroSpot", location=(0.0, -2.5, 4.5), target=(0.0, 0.4, 1.3), energy=360.0, color=(1.0, 0.85, 0.55), spot_deg=42.0)
    pe.add_area_light("F_CyanTop", location=(0.0, 1.0, 5.2), target=(0.0, 1.0, 0.5), energy=420.0, color=(0.14, 0.88, 1.0), size=5.0)
    pe.add_area_light("F_AmberBack", location=(3.5, 4.8, 3.2), target=(0.0, 1.5, 1.2), energy=280.0, color=(1.0, 0.68, 0.18), size=3.5)

    return {"scene": scene, "piv_radar": piv_radar}


def render_radar_shot(rig, shot_id, n_frames, local_i):
    scene = rig["scene"]
    clear_anim(rig["piv_radar"])
    a0 = (local_i * 55) % 360
    rig["piv_radar"].rotation_euler = Euler((0, 0, math.radians(a0)), "XYZ")
    rig["piv_radar"].keyframe_insert(data_path="rotation_euler", frame=1)
    rig["piv_radar"].rotation_euler = Euler((0, 0, math.radians(a0 + 180)), "XYZ")
    rig["piv_radar"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

    presets = [
        ((-1.8, -5.2, 2.75), (1.4, -4.8, 2.45), (0.0, 0.8, 1.15), (0.0, 1.0, 1.20), 30.0, 32.0),
        ((3.4, -4.2, 3.25), (1.2, -5.0, 2.35), (0.4, 1.2, 1.20), (0.0, 0.6, 1.25), 28.0, 32.0),
        ((-0.6, -3.2, 1.65), (0.6, -2.9, 1.62), (0.0, 0.4, 1.40), (0.0, 0.4, 1.44), 35.0, 39.0),
        ((-4.2, -3.5, 3.45), (-2.0, -4.6, 2.55), (-0.5, 1.4, 1.25), (0.2, 1.2, 1.25), 28.0, 31.0),
        ((2.2, -4.8, 2.15), (-1.4, -4.5, 2.05), (0.0, 0.8, 1.32), (0.0, 0.8, 1.32), 32.0, 34.0),
        ((0.0, -5.8, 3.85), (0.0, -4.6, 2.55), (0.0, 1.2, 1.10), (0.0, 0.8, 1.25), 26.0, 30.0),
        ((-2.6, -3.8, 1.85), (0.4, -3.6, 1.68), (-0.4, 0.6, 1.35), (0.0, 0.5, 1.38), 32.0, 35.0),
        ((1.4, -5.2, 2.65), (-0.8, -4.6, 1.95), (0.0, 0.8, 1.25), (0.0, 0.6, 1.35), 30.0, 34.0),
    ]
    p = presets[local_i % len(presets)]
    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# MUNDO G: G_SCALE_ANCHOR (BUG #06 AVERSION PERDIDA 47-54 + BUG #07 ANCLAJE 55-62)
# ==============================================================================
def build_stage_scale_and_anchor():
    scene = pe.reset_scene()
    configure_fast_eevee_16x9(scene)

    floor_mat = pe.make_pbr_material("Mat_L3GFloor", (0.015, 0.020, 0.036, 1.0), roughness=0.20, specular=0.76)
    metal_mat = pe.make_pbr_material("Mat_L3GMetal", (0.05, 0.065, 0.095, 1.0), roughness=0.24, metallic=0.82)
    red_em = pe.make_emissive_material("Mat_L3GRed", pe.PALETTE["red_alert"], strength=6.6)
    cyan_em = pe.make_emissive_material("Mat_L3GCyan", pe.PALETTE["cyan"], strength=6.4)
    amber_em = pe.make_emissive_material("Mat_L3GAmber", pe.PALETTE["amber"], strength=6.6)

    pe.add_box("Floor", size=(36, 28, 0.1), location=(6.0, 0, -0.05), mat=floor_mat, bevel=0.0)

    # --- SUB-ESCENA 1 (X = 0): Balanza Monumental 2:1 (Aversion a la Perdida, 47-54) ---
    pe.add_box("ScaleBase", size=(1.6, 1.1, 0.24), location=(0.0, 0.6, 0.12), mat=metal_mat, bevel=0.02)
    pe.add_box("ScalePillar", size=(0.24, 0.24, 2.25), location=(0.0, 0.6, 1.35), mat=metal_mat, bevel=0.02)

    piv_beam = make_pivot("Piv_ScaleBeam", (0.0, 0.6, 2.45))
    pe.add_box("ScaleBeamBar", size=(3.8, 0.14, 0.14), location=(0.0, 0.0, 0.0), mat=amber_em, bevel=0.01, parent=piv_beam)
    # Platillo Izquierdo: GANANCIA (+$100 Cyan)
    pe.add_box("PanGain", size=(0.95, 0.95, 0.08), location=(-1.65, 0.0, -0.52), mat=metal_mat, bevel=0.01, parent=piv_beam)
    pe.add_box("CubeGain", size=(0.56, 0.56, 0.56), location=(-1.65, 0.0, -0.20), mat=cyan_em, bevel=0.02, parent=piv_beam)
    # Platillo Derecho: PERDIDA (-$100 Rojo mas grande/pesado)
    pe.add_box("PanLoss", size=(0.95, 0.95, 0.08), location=(1.65, 0.0, -0.52), mat=metal_mat, bevel=0.01, parent=piv_beam)
    pe.add_box("CubeLoss", size=(0.76, 0.76, 0.76), location=(1.65, 0.0, -0.10), mat=red_em, bevel=0.02, parent=piv_beam)

    pe.create_minimal_character(
        "ScaleHero",
        role="subject",
        location=(-0.15, -1.65, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="tense",
        accent_color=pe.PALETTE["amber"],
    )

    pe.add_spot_light("G1_Spot", location=(0.0, -3.5, 4.8), target=(0.0, 0.5, 1.8), energy=420.0, color=(1.0, 0.85, 0.56), spot_deg=48.0)
    pe.add_area_light("G1_Cyan", location=(-3.8, -1.2, 2.8), target=(-1.5, 0.6, 2.0), energy=320.0, color=(0.14, 0.88, 1.0), size=2.4)
    pe.add_area_light("G1_Red", location=(3.8, -1.2, 2.8), target=(1.5, 0.6, 1.6), energy=380.0, color=(1.0, 0.14, 0.18), size=2.6)

    # --- SUB-ESCENA 2 (X = +12.5): Ruleta Gigante & Barras Ancla (Efecto Anclaje, 55-62) ---
    ax = 12.5
    pe.add_box("WheelPed", size=(2.6, 0.85, 0.24), location=(ax, 1.1, 0.12), mat=metal_mat, bevel=0.02)

    piv_wheel = make_pivot("Piv_Roulette", (ax, 1.1, 2.05))
    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.55, minor_radius=0.075, major_segments=56, minor_segments=12, location=(0, 0, 0)
    )
    w_rim = bpy.context.active_object
    w_rim.name = "WheelOuterRim"
    w_rim.rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
    w_rim.parent = piv_wheel
    bpy.ops.object.shade_smooth()
    w_rim.data.materials.append(amber_em)

    # 8 radios luminosos alternando rojo / cyan / metal dentro de la ruleta
    for k in range(8):
        ang = (2 * math.pi * k) / 8.0
        sp_piv = make_pivot(f"Piv_Spoke_{k}", (0, 0, 0))
        sp_piv.parent = piv_wheel
        sp_piv.rotation_euler = Euler((0, ang, 0), "XYZ")
        mat_sp = red_em if k % 4 == 0 else (cyan_em if k % 4 == 2 else metal_mat)
        pe.add_box(f"Spoke_{k}", size=(0.08, 0.08, 1.50), location=(0, 0, 0.75), mat=mat_sp, bevel=0.0, parent=sp_piv)

    # Puntero superior fijo de la ruleta
    pe.add_box("WheelPointer", size=(0.14, 0.16, 0.42), location=(ax, 0.92, 3.68), mat=red_em, bevel=0.01)

    # Dos barras comparativas de anclaje: 25% (cyan izq) vs 45% (rojo-ambar der)
    pe.add_box("AnchorBarLow", size=(0.45, 0.45, 1.25), location=(ax - 2.35, 0.6, 0.625), mat=cyan_em, bevel=0.02)
    pe.add_box("AnchorBarHigh", size=(0.45, 0.45, 2.35), location=(ax + 2.35, 0.6, 1.175), mat=red_em, bevel=0.02)

    pe.create_minimal_character(
        "AnchorHero",
        role="subject",
        location=(ax, -1.45, 0.0),
        rotation_z=0.0,
        pose="standing",
        expression="neutral",
        accent_color=pe.PALETTE["amber"],
    )

    pe.add_spot_light("G2_Spot", location=(ax, -3.6, 4.8), target=(ax, 0.6, 1.9), energy=440.0, color=(1.0, 0.84, 0.52), spot_deg=50.0)
    pe.add_area_light("G2_Red", location=(ax + 3.8, -0.8, 2.8), target=(ax, 1.0, 1.9), energy=340.0, color=(1.0, 0.16, 0.20), size=2.8)
    pe.add_area_light("G2_Cyan", location=(ax - 3.8, -0.8, 2.8), target=(ax, 1.0, 1.9), energy=320.0, color=(0.14, 0.88, 1.0), size=2.8)

    return {"scene": scene, "piv_beam": piv_beam, "piv_wheel": piv_wheel, "ax": ax}


def render_scale_anchor_shot(rig, shot_id, n_frames, idx):
    scene = rig["scene"]
    clear_anim(rig["piv_beam"])
    clear_anim(rig["piv_wheel"])

    if idx <= 54:
        # Sub-escena 1: Balanza 2:1 (47-54)
        local_i = idx - 47
        if local_i == 7:
            # Shot 54 (Antidoto): la balanza se equilibra de nuevo a 0 grados!
            rig["piv_beam"].rotation_euler = Euler((0, math.radians(18), 0), "XYZ")
            rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=1)
            rig["piv_beam"].rotation_euler = Euler((0, 0.0, 0), "XYZ")
            rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=int(n_frames * 0.72))
        else:
            rig["piv_beam"].rotation_euler = Euler((0, math.radians(10), 0), "XYZ")
            rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=1)
            rig["piv_beam"].rotation_euler = Euler((0, math.radians(20), 0), "XYZ")
            rig["piv_beam"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

        presets = [
            ((0.0, -5.8, 2.25), (1.1, -5.4, 2.05), (0.0, 0.4, 1.75), (0.2, 0.5, 1.75), 32.0, 34.0),
            ((-2.4, -4.8, 2.45), (2.2, -4.8, 2.15), (0.0, 0.6, 1.85), (0.4, 0.6, 1.72), 31.0, 33.0),
            ((2.8, -3.8, 1.85), (1.4, -3.4, 1.65), (1.4, 0.6, 1.55), (1.5, 0.6, 1.48), 34.0, 38.0),
            ((-2.8, -4.0, 2.65), (-1.2, -4.4, 2.35), (-1.2, 0.6, 2.35), (-0.4, 0.6, 2.05), 34.0, 32.0),
            ((1.2, -5.2, 1.75), (-1.0, -5.0, 1.95), (0.0, 0.2, 1.55), (0.0, 0.4, 1.65), 32.0, 34.0),
            ((-0.8, -4.2, 1.65), (0.8, -4.0, 1.85), (-0.15, -1.2, 1.42), (0.0, 0.4, 1.72), 34.0, 32.0),
            ((2.2, -5.4, 2.65), (0.2, -5.2, 2.15), (0.3, 0.5, 1.72), (0.0, 0.5, 1.78), 30.0, 33.0),
            ((-1.2, -5.6, 2.15), (0.4, -5.2, 2.05), (0.0, 0.6, 1.85), (0.0, 0.6, 1.90), 32.0, 35.0),
        ]
        p = presets[local_i % len(presets)]
    else:
        # Sub-escena 2: Ruleta & Anclaje (55-62)
        local_i = idx - 55
        ax = rig["ax"]
        a0 = (local_i * 45) % 360
        rig["piv_wheel"].rotation_euler = Euler((0, math.radians(a0), 0), "XYZ")
        rig["piv_wheel"].keyframe_insert(data_path="rotation_euler", frame=1)
        rig["piv_wheel"].rotation_euler = Euler((0, math.radians(a0 + (240 if local_i < 2 else 110)), 0), "XYZ")
        rig["piv_wheel"].keyframe_insert(data_path="rotation_euler", frame=n_frames)

        presets = [
            ((ax - 1.2, -5.8, 2.15), (ax + 0.8, -5.2, 2.05), (ax, 0.9, 1.95), (ax, 1.0, 2.05), 32.0, 35.0),
            ((ax + 2.4, -5.6, 2.55), (ax - 1.8, -5.4, 2.25), (ax, 0.8, 1.85), (ax, 0.8, 1.85), 30.0, 32.0),
            ((ax - 0.4, -4.4, 2.05), (ax + 0.6, -4.0, 2.25), (ax, 1.1, 2.15), (ax, 1.1, 2.25), 34.0, 38.0),
            ((ax + 3.2, -4.6, 2.25), (ax + 1.4, -4.8, 1.95), (ax + 1.6, 0.7, 1.45), (ax + 0.4, 0.9, 1.85), 32.0, 33.0),
            ((ax - 3.0, -4.8, 2.25), (ax - 1.0, -5.2, 1.95), (ax - 1.4, 0.7, 1.35), (ax, 0.9, 1.85), 32.0, 32.0),
            ((ax + 0.8, -4.8, 1.72), (ax - 0.8, -4.6, 1.85), (ax, -0.8, 1.45), (ax, 0.8, 1.92), 34.0, 32.0),
            ((ax - 2.0, -5.6, 2.75), (ax + 1.6, -5.4, 2.35), (ax, 0.9, 1.92), (ax, 0.9, 1.95), 30.0, 32.0),
            ((ax, -6.2, 2.35), (ax, -5.0, 2.05), (ax, 0.8, 1.85), (ax, 0.9, 1.95), 30.0, 34.0),
        ]
        p = presets[local_i % len(presets)]

    cam, tgt = pe.create_camera(f"Cam_{shot_id}", location=p[0], target=p[2], lens=p[4], dof_fstop=3.2)
    scene.camera = cam
    set_cam_move(cam, tgt, 1, n_frames, p[0], p[1], p[2], p[3], p[4], p[5])
    render_clip(scene, shot_id, n_frames)


# ==============================================================================
# ORQUESTADOR PRINCIPAL L-03
# ==============================================================================
def main():
    only_stages, only_shots, force, only_thumb, skip_thumb, preview_stages = parse_cli_args()
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    shots = manifest["shots"]
    t_global = time.time()

    if preview_stages:
        # Renderiza 1 fotograma de cada uno de los 7 mundos + miniatura para Pre-QA instantaneo (<45s)!
        prev_dir = os.path.join(OUT_DIR, "_stage_previews")
        os.makedirs(prev_dir, exist_ok=True)
        builders = [
            ("A_CORE_BRAIN", build_stage_core_brain, (-1.2, -4.6, 2.05), (0.35, 0.55, 1.48), 34.0),
            ("B_SPOTLIGHT", build_stage_spotlight, (-3.4, -4.8, 3.05), (0.0, 0.0, 1.20), 28.0),
            ("C_SUNK_COST", build_stage_sunk_cost, (0.4, -5.2, 2.15), (0.2, 0.4, 1.15), 30.0),
            ("D_DUNNING_CURVE", build_stage_dunning_curve, (-0.8, -7.8, 2.65), (0.3, 0.6, 2.05), 30.0),
            ("E_ECHO_CHAMBER", build_stage_echo_chamber, (0.0, -4.4, 1.82), (0.0, 0.4, 1.35), 32.0),
            ("F_RADAR_FREQUENCY", build_stage_radar_frequency, (-1.8, -5.2, 2.75), (0.0, 0.8, 1.15), 30.0),
            ("G1_SCALE", build_stage_scale_and_anchor, (0.0, -5.8, 2.25), (0.0, 0.4, 1.75), 32.0),
            ("G2_ANCHOR", None, (12.5 - 1.2, -5.8, 2.15), (12.5, 0.9, 1.95), 32.0),
        ]
        last_rig = None
        for name, fn, loc, tgt_loc, lens in builders:
            if fn is not None:
                last_rig = fn()
            sc = last_rig["scene"]
            configure_fast_eevee_16x9(sc, samples=8, width=1280, height=720)
            sc.render.image_settings.file_format = "PNG"
            cam, _ = pe.create_camera(f"Prev_{name}", location=loc, target=tgt_loc, lens=lens, dof_fstop=3.2)
            sc.camera = cam
            sc.render.filepath = os.path.join(prev_dir, f"{name}.png")
            bpy.ops.render.render(write_still=True)
            print(f"[PREVIEW] {name}.png OK", flush=True)
            if name == "A_CORE_BRAIN":
                render_thumb_l03(last_rig)
        print(f"[FIN PREVIEWS] {(time.time() - t_global):.1f}s", flush=True)
        return

    if only_thumb:
        rig_a = build_stage_core_brain()
        render_thumb_l03(rig_a)
        return

    def need_shot(s):
        if only_stages and s["stage"] not in only_stages:
            return False
        if only_shots and s["id"] not in only_shots:
            return False
        out_p = os.path.join(OUT_DIR, f"{s['id']}.mp4")
        if not force and os.path.exists(out_p) and os.path.getsize(out_p) > 10_000:
            return False
        return True

    stage_order = [
        ("A_CORE_BRAIN", build_stage_core_brain, lambda rig, s, li: render_core_brain_shot(rig, s["id"], s["blenderFrames24"], s["index"])),
        ("B_SPOTLIGHT", build_stage_spotlight, lambda rig, s, li: render_spotlight_shot(rig, s["id"], s["blenderFrames24"], li)),
        ("C_SUNK_COST", build_stage_sunk_cost, lambda rig, s, li: render_sunk_cost_shot(rig, s["id"], s["blenderFrames24"], li)),
        ("D_DUNNING_CURVE", build_stage_dunning_curve, lambda rig, s, li: render_dunning_shot(rig, s["id"], s["blenderFrames24"], li)),
        ("E_ECHO_CHAMBER", build_stage_echo_chamber, lambda rig, s, li: render_echo_shot(rig, s["id"], s["blenderFrames24"], li)),
        ("F_RADAR_FREQUENCY", build_stage_radar_frequency, lambda rig, s, li: render_radar_shot(rig, s["id"], s["blenderFrames24"], li)),
        ("G_SCALE_ANCHOR", build_stage_scale_and_anchor, lambda rig, s, li: render_scale_anchor_shot(rig, s["id"], s["blenderFrames24"], s["index"])),
    ]

    for st_name, builder, renderer in stage_order:
        st_shots = [s for s in shots if s["stage"] == st_name]
        to_do = [(li, s) for li, s in enumerate(st_shots) if need_shot(s)]
        need_thumb = (st_name == "A_CORE_BRAIN") and (not skip_thumb) and (force or not os.path.exists(os.path.join(OUT_DIR, "thumb_raw_16x9.png")))
        if not to_do and not need_thumb:
            print(f"[SKIP STAGE] {st_name} completo", flush=True)
            continue
        print(f"\n=== [STAGE {st_name}] Renderizando {len(to_do)} planos ===", flush=True)
        rig = builder()
        if need_thumb:
            render_thumb_l03(rig)
        for li, s in to_do:
            renderer(rig, s, li)

    print(f"\n[FIN L-03 BLENDER] Tiempo total: {(time.time() - t_global)/60:.2f} min", flush=True)


if __name__ == "__main__":
    main()
