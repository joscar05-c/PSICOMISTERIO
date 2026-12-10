# -*- coding: utf-8 -*-
"""
render_branding_and_benchmark.py
Ejecutar con Blender 3.6 LTS:
  blender --background --python C:\laragon\www\PSICOMISTERIO\blender\escenas\render_branding_and_benchmark.py

Genera:
  1) public/renders/branding_hero_square.png  (1024x1024 — base 3D para foto de perfil)
  2) public/renders/branding_hero_wide.png    (1920x1080 — base 3D para banner YT + portada FB)
  3) out/shorts/benchmark_eevee_30f.mp4       (30 frames 1080x1920 @ 30fps — benchmark real en esta PC)
  4) out/facebook/preview_milgram_4x5.png     (1080x1350 — prueba 3D de placa Facebook Milgram)
"""

import math
import os
import sys
import time
import bpy

CORE_DIR = r"C:\laragon\www\PSICOMISTERIO\blender\core"
if CORE_DIR not in sys.path:
    sys.path.insert(0, CORE_DIR)

import psico_engine as pe

ROOT = r"C:\laragon\www\PSICOMISTERIO"
RENDERS_DIR = os.path.join(ROOT, "public", "renders")
BENCH_DIR = os.path.join(ROOT, "out", "shorts", "benchmark_eevee")
FB_DIR = os.path.join(ROOT, "out", "facebook")
for d in (RENDERS_DIR, BENCH_DIR, FB_DIR):
    os.makedirs(d, exist_ok=True)


def build_milgram_noir_studio():
    """Construye el laboratorio Noir 3D de PsicoMisterio (Milgram / Expediente #01)."""
    scene = pe.reset_scene()
    pe.configure_eevee_noir(scene, width=1080, height=1920, fps=30, samples=24)

    # Materiales
    floor_mat = pe.make_pbr_material("Mat_Floor", pe.PALETTE["floor_slate"], roughness=0.32, specular=0.6, bump_scale=12.0, bump_strength=0.04)
    wall_mat = pe.make_pbr_material("Mat_Wall", pe.PALETTE["wall_noir"], roughness=0.65, bump_scale=8.0, bump_strength=0.05)
    desk_mat = pe.make_pbr_material("Mat_Desk", pe.PALETTE["desk_wood"], roughness=0.38, bump_scale=18.0, bump_strength=0.04)
    metal_mat = pe.make_pbr_material("Mat_ConsoleMetal", pe.PALETTE["metal_dark"], roughness=0.28, metallic=0.75)
    trim_mat = pe.make_pbr_material("Mat_MetalTrim", pe.PALETTE["metal_brushed"], roughness=0.22, metallic=0.9)
    glass_wall_mat = pe.make_pbr_material("Mat_OneWayGlass", (0.04, 0.14, 0.22, 1.0), roughness=0.08, metallic=0.25, coat=0.8)
    cyan_em = pe.make_emissive_material("Mat_CyanGlow", pe.PALETTE["cyan"], strength=5.0)
    amber_em = pe.make_emissive_material("Mat_AmberGlow", pe.PALETTE["amber"], strength=6.5)
    red_em = pe.make_emissive_material("Mat_RedGlow", pe.PALETTE["red_alert"], strength=9.5)

    # Piso y paredes del laboratorio
    pe.add_box("Floor", size=(12.0, 12.0, 0.1), location=(0, 0, -0.05), mat=floor_mat, bevel=0.0)
    pe.add_box("BackWall", size=(10.0, 0.2, 5.0), location=(0, 2.8, 2.5), mat=wall_mat, bevel=0.0)
    pe.add_box("LeftWall", size=(0.2, 10.0, 5.0), location=(-3.6, 0, 2.5), mat=wall_mat, bevel=0.0)

    # Ventana de observacion (vidrio unidireccional con marco luminoso cian sutil)
    pe.add_box("ObsWindowFrame", size=(3.6, 0.18, 1.7), location=(0, 2.66, 1.75), mat=metal_mat, bevel=0.02)
    pe.add_box("ObsWindowGlass", size=(3.35, 0.05, 1.48), location=(0, 2.62, 1.75), mat=glass_wall_mat, bevel=0.0)
    pe.add_box("ObsTopStrip", size=(3.35, 0.04, 0.03), location=(0, 2.58, 2.48), mat=cyan_em, bevel=0.0)

    # Mesa del experimento + Silla minimalista
    pe.add_box("DeskTop", size=(2.2, 1.05, 0.08), location=(0, 0.55, 0.76), mat=desk_mat, bevel=0.015)
    for lx, ly in ((-0.98, 0.12), (0.98, 0.12), (-0.98, 0.98), (0.98, 0.98)):
        pe.add_cylinder(f"DeskLeg_{lx}_{ly}", radius=0.035, depth=0.74, location=(lx, ly, 0.37), mat=metal_mat)

    # Silla del sujeto
    pe.add_box("ChairSeat", size=(0.48, 0.46, 0.06), location=(-0.15, -0.34, 0.46), mat=metal_mat, bevel=0.015)
    pe.add_box("ChairBack", size=(0.46, 0.06, 0.52), location=(-0.15, -0.55, 0.74), mat=metal_mat, bevel=0.015)
    pe.add_cylinder("ChairPost", radius=0.04, depth=0.44, location=(-0.15, -0.34, 0.22), mat=trim_mat)

    # Consola de descargas de Yale (15V -> 450V)
    pe.add_box("ConsoleBase", size=(1.25, 0.52, 0.26), location=(-0.08, 0.52, 0.93), mat=metal_mat, bevel=0.018)
    pe.add_box("ConsolePanel", size=(1.18, 0.44, 0.04), location=(-0.08, 0.48, 1.07), rotation=(math.radians(-18), 0, 0), mat=trim_mat, bevel=0.008)

    # Fila de 12 interruptores de voltaje (progresion cian -> ambar -> rojo critico)
    for i in range(12):
        sx = -0.56 + i * 0.092
        led_mat = cyan_em if i < 5 else (amber_em if i < 9 else red_em)
        # Palanca metalica
        tilt = math.radians(-30) if i < 9 else math.radians(25)
        pe.add_box(f"Switch_{i}", size=(0.022, 0.022, 0.08), location=(sx, 0.44, 1.11), rotation=(tilt, 0, 0), mat=trim_mat, bevel=0.003)
        # Luz LED encima
        pe.add_sphere(f"Led_{i}", radius=0.016, location=(sx, 0.54, 1.135), mat=led_mat, segments=14, rings=10)

    # Boton rojo 450V protagonista + dial analogico brillante
    pe.add_cylinder("DialRim", radius=0.095, depth=0.03, location=(0.38, 0.57, 1.13), rotation=(math.radians(72), 0, 0), mat=trim_mat)
    pe.add_cylinder("DialFace", radius=0.078, depth=0.034, location=(0.38, 0.565, 1.13), rotation=(math.radians(72), 0, 0), mat=amber_em)
    pe.add_cylinder("DangerButtonBase", radius=0.055, depth=0.03, location=(0.38, 0.37, 1.09), rotation=(math.radians(-18), 0, 0), mat=metal_mat)
    pe.add_cylinder("DangerButtonRed", radius=0.040, depth=0.045, location=(0.38, 0.365, 1.105), rotation=(math.radians(-18), 0, 0), mat=red_em)

    # Lampara colgante de interrogatorio / laboratorio
    pe.add_cylinder("LampCord", radius=0.008, depth=1.6, location=(-0.05, 0.42, 3.2), mat=metal_mat)
    pe.add_cylinder("LampShade", radius=0.22, depth=0.14, location=(-0.05, 0.42, 2.38), mat=metal_mat)
    pe.add_sphere("LampBulb", radius=0.065, location=(-0.05, 0.42, 2.30), mat=amber_em)

    # Personaje 1: Sujeto sentado frente a la consola (duda / tension)
    subj = pe.create_minimal_character(
        name="Sujeto",
        role="subject",
        location=(-0.15, -0.28, 0.0),
        rotation_z=math.radians(4),
        pose="seated_console",
        expression="tense",
    )

    # Personaje 2: Autoridad en bata blanca detras con portapapeles
    auth = pe.create_minimal_character(
        name="Autoridad",
        role="authority",
        location=(0.82, 0.05, 0.0),
        rotation_z=math.radians(65),
        pose="clipboard",
        expression="authoritative",
    )

    # Iluminacion Noir Psicologico (3 puntos + foco practico rojo en consola)
    pe.add_spot_light("Key_Overhead_Amber", location=(-0.05, 0.40, 2.25), target=(-0.08, 0.35, 0.95), energy=260.0, color=(1.0, 0.74, 0.38), spot_deg=62.0, blend=0.55)
    pe.add_area_light("Rim_Cyan_Back", location=(-1.4, 2.2, 2.0), target=(0.2, 0.0, 1.25), energy=190.0, color=(0.18, 0.72, 1.0), size=1.8)
    pe.add_area_light("Rim_Auth_Cold", location=(2.2, 1.6, 2.1), target=(0.8, 0.05, 1.35), energy=140.0, color=(0.45, 0.80, 1.0), size=1.4)
    pe.add_area_light("Bounce_Red_Console", location=(0.32, 0.35, 1.22), target=(-0.12, -0.10, 1.18), energy=28.0, color=(1.0, 0.16, 0.12), size=0.35)
    pe.add_area_light("Fill_Soft", location=(-2.1, -1.8, 1.6), target=(0.1, 0.1, 1.0), energy=35.0, color=(0.35, 0.50, 0.72), size=2.4)

    return scene, subj, auth


def main():
    scene, subj, auth = build_milgram_noir_studio()

    # ------------------------------------------------------------------
    # 1) RENDER HERO 1024x1024 (Foto de perfil 3D Noir — Retrato 3/4 frontal!)
    # ------------------------------------------------------------------
    scene.render.resolution_x = 1024
    scene.render.resolution_y = 1024
    scene.eevee.taa_render_samples = 24
    # Camara al frente-izquierda de Autoridad mirando su rostro con gafas cian + consola roja atras
    cam_sq, _ = pe.create_camera("Cam_Branding_Square", location=(-0.18, 0.52, 1.56), target=(0.80, 0.05, 1.46), lens=65.0, dof_fstop=2.8)
    scene.camera = cam_sq
    t0 = time.time()
    scene.render.filepath = os.path.join(RENDERS_DIR, "branding_hero_square.png")
    bpy.ops.render.render(write_still=True)
    print(f"[RENDER] branding_hero_square.png -> {time.time() - t0:.2f}s")

    # ------------------------------------------------------------------
    # 2) RENDER HERO WIDE 1920x1080 (Banner YT + Portada FB)
    # ------------------------------------------------------------------
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    cam_wide, _ = pe.create_camera("Cam_Branding_Wide", location=(-1.80, -1.55, 1.50), target=(0.24, 0.25, 1.18), lens=42.0, dof_fstop=3.4)
    scene.camera = cam_wide
    t0 = time.time()
    scene.render.filepath = os.path.join(RENDERS_DIR, "branding_hero_wide.png")
    bpy.ops.render.render(write_still=True)
    print(f"[RENDER] branding_hero_wide.png -> {time.time() - t0:.2f}s")

    # ------------------------------------------------------------------
    # 3) RENDER PLACA FACEBOOK 4:5 (1080x1350 — Preview Milgram)
    # ------------------------------------------------------------------
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1350
    cam_fb, _ = pe.create_camera("Cam_FB_4x5", location=(-1.35, -1.52, 1.48), target=(0.20, 0.24, 1.16), lens=44.0, dof_fstop=3.2)
    scene.camera = cam_fb
    t0 = time.time()
    scene.render.filepath = os.path.join(FB_DIR, "preview_milgram_raw_4x5.png")
    bpy.ops.render.render(write_still=True)
    print(f"[RENDER] preview_milgram_raw_4x5.png -> {time.time() - t0:.2f}s")

    # ------------------------------------------------------------------
    # 4) BENCHMARK RAPIDO PRODUCCION 9:16 (24 frames @ 720x1280 EEVEE Fast, 8 samples, sin SSR)
    # ------------------------------------------------------------------
    scene.render.resolution_x = 720
    scene.render.resolution_y = 1280
    scene.render.fps = 24
    scene.eevee.taa_render_samples = 8
    scene.eevee.use_ssr = False
    scene.eevee.shadow_cube_size = "512"
    scene.eevee.shadow_cascade_size = "512"
    scene.frame_start = 1
    scene.frame_end = 24
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
    scene.render.filepath = os.path.join(BENCH_DIR, "benchmark_milgram_fast_24f.mp4")

    cam_short, tgt_short = pe.create_camera("Cam_Short_Bench", location=(-1.35, -1.85, 1.42), target=(0.12, 0.25, 1.12), lens=38.0, dof_fstop=3.2)
    scene.camera = cam_short

    cam_short.location = (-1.35, -1.85, 1.42)
    cam_short.keyframe_insert(data_path="location", frame=1)
    cam_short.location = (-0.95, -1.45, 1.36)
    cam_short.keyframe_insert(data_path="location", frame=24)

    subj["head"].rotation_euler = (math.radians(8), 0, math.radians(-8))
    subj["head"].keyframe_insert(data_path="rotation_euler", frame=1)
    subj["head"].rotation_euler = (math.radians(12), 0, math.radians(14))
    subj["head"].keyframe_insert(data_path="rotation_euler", frame=24)

    t0 = time.time()
    bpy.ops.render.render(animation=True)
    dt = time.time() - t0
    print(f"[BENCHMARK FAST] 24 frames 720x1280 EEVEE (8s, no SSR) -> {dt:.2f}s ({dt/24.0:.3f}s/frame)")


if __name__ == "__main__":
    main()
