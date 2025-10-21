import bpy
from pathlib import Path


# class QuickRopeMenu(bpy.types.Menu):
#    bl_idname = "OBJECT_MT_quick_rope"
#    bl_label = "Quick Rope"
#
#    def draw(self, context):
#        self.layout.menu("OBJECT_MT_quick_rope_option")


class QuickRopeSubMenu(bpy.types.Menu):
    bl_idname = "OBJECT_MT_quick_rope_option"
    bl_label = "Quick Rope"

    def draw(self, context):
        self.layout.operator("object.quick_rope")
#        self.layout.operator("object.bake_geonode")


class BakeGeoNodeOperator(bpy.types.Operator):
    bl_idname = "object.bake_geonode"
    bl_label = "Bake"

    @classmethod
    def poll(cls, context):
        return context.object.modifiers.get("RopeGN") is not None

    def execute(self, context):
        self.report({'ERROR'}, "這個功能還在開發中~")
        return {'FINISHED'}


class AddQuickRope(bpy.types.Operator):
    bl_idname = "object.quick_rope"
    bl_label = "Quick Rope"

    def execute(self, context):
        obj = context.active_object
        node_group = bpy.data.node_groups.get("RopeGN")
        md = obj.modifiers.get("RopeGN")
        filepath = Path(__file__).parent / "asset" / "RopeGeometryNodes.blend"

        if not node_group:
            with bpy.data.libraries.load(str(filepath)) as (data_from, data_to):
                data_to.node_groups = ["RopeGN"]
            node_group = bpy.data.node_groups.get("RopeGN")
        
        if obj and not md:
            md = obj.modifiers.new("RopeGN", 'NODES')
            md.node_group = node_group
            md.show_group_selector = False
        else:
            self.report({'ERROR'}, "RopeGN is Apply")
        return {'FINISHED'}


classes = [QuickRopeSubMenu, BakeGeoNodeOperator, AddQuickRope]


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.VIEW3D_MT_object_quick_effects.append(QuickRopeSubMenu.draw)


def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)
    bpy.types.VIEW3D_MT_object_quick_effects.remove(QuickRopeSubMenu.draw)


if __name__ == "__main__":
    # register()
    # bpy.ops.wm.call_menu(name="OBJECT_MT_quick_rope_option")
    print(__file__)