bl_info = {
    "name": "Object Switch",
    "blender": (3, 0, 0),
    "category": "Object",
}

import bpy

class OBJECT_OT_switch(bpy.types.Operator):
    bl_idname = "object.switch_objects"
    bl_label = "Switch Objects"

    def execute(self, context):
        selected = context.selected_objects
        
        if len(selected) != 2:
            self.report({'WARNING'}, "Select exactly 2 objects")
            return {'CANCELLED'}

        obj1, obj2 = selected

        obj1.location, obj2.location = obj2.location.copy(), obj1.location.copy()

        return {'FINISHED'}

class OBJECT_PT_switch_panel(bpy.types.Panel):
    bl_label = "Object Switch"
    bl_idname = "OBJECT_PT_switch_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Switch"

    def draw(self, context):
        layout = self.layout
        layout.operator("object.switch_objects")

def register():
    bpy.utils.register_class(OBJECT_OT_switch)
    bpy.utils.register_class(OBJECT_PT_switch_panel)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_switch)
    bpy.utils.unregister_class(OBJECT_PT_switch_panel)

if __name__ == "__main__":
    register()
