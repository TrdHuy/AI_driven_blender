import bpy
from utils.logger import Logger

class ObjectFactory:

    @staticmethod
    def create_cube(name: str, location):
        Logger.log(f"Creating cube: {name}")
        bpy.ops.mesh.primitive_cube_add(size=2)
        obj = bpy.context.object
        obj.name = name
        obj.location = location
        return obj