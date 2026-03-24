import bpy
import sys
import os

# -----------------------------
# FIX IMPORT PATH (QUAN TRỌNG)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# -----------------------------
# IMPORT MODULE
# -----------------------------
from utils.logger import Logger
from core.object_factory import ObjectFactory

# -----------------------------
# MAIN
# -----------------------------
Logger.log("Starting POC multi-file...")

# clear scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# create object từ module khác
cube = ObjectFactory.create_cube(
    "POC_Cube",
    location=(0, 0, 0)
)

# -----------------------------
# SAVE BLEND
# -----------------------------
output_dir = os.path.join(BASE_DIR, "output")
os.makedirs(output_dir, exist_ok=True)

blend_path = os.path.join(output_dir, "poc_scene.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

Logger.log(f"Saved blend file: {blend_path}")
Logger.log("POC DONE ✅")