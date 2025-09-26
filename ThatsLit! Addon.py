bl_info = {
    "name": "Thats Lit!",
    "author": "Bruno Albertoni",
    "version": (1, 1),
    "blender": (2, 80, 0),
    "location": "View3D > N",
    "description": "Setup tool for making lightshows in blender",
    "warning": "",
    "doc_url": "",
    "category": "",
}


import bpy
from bpy.types import Panel, Operator, AddonPreferences, PropertyGroup #panel will giev us the panel in the side menu and Operator allows us to add buttons to that panel
from bpy.utils import register_class, unregister_class
from bpy.props import StringProperty, BoolProperty, IntProperty, FloatProperty, EnumProperty, FloatVectorProperty, IntVectorProperty, PointerProperty


class MainProperties(PropertyGroup):
    
    currentLetterGroup: EnumProperty(
        name="currentLetterGroup",
        description="Defines which letter group the object is assigned to. Group",
        items= [('A', "A", ""),
                ('B', "B", ""),
                ('C', "C", ""),
                ('D', "D", ""),
                ('E', "E", ""),
                ('F', "F", ""),
                ('G', "G", ""),
                ('H', "H", "")
        ]
    )
    
    currentLetterGroup2: EnumProperty(
        name="currentLetterGroup2",
        description="Defines which letter group the object is assigned to. Group",
        items= [('E', "E", ""),
                ('F', "F", ""),
                ('G', "G", ""),
                ('H', "H", "")
        ]
    )
    
    currentSide: EnumProperty(
        name="currentSide",
        description="Defines weather light is on the left or right",
        items= [('L', "L", ""),
                ('R', "R", "")
        ]
    )
    
    currentNum: EnumProperty(
        name="currentNum",
        description="Defines the number of the light within the sets",
        items= [('1', "1", ""),
                ('2', "2", ""),
                ('3', "3", ""),
                ('4', "4", "")
        ]
    )
    
    renderType: EnumProperty(
        name="renderType",
        description="Defines the rendering node setup to use",
        items= [("0", "Normal", ""),
                ("1", "Simple", ""),
                ("2", "Shaded", "")
        ]
    )

    defaultColor: FloatVectorProperty(
        name="deafultColor",
        subtype="COLOR",
        description="Default Color for creating a new material",
        size = 4,
        default = (1.0, 1.0, 1.0, 1.0), 
        min=0.0, max=1.0
    )
    
    defaultBrightness: FloatProperty(
        name="defaultBrightness", 
        description="Default Brightness for creating a new material", 
        default = 1
    )
    
    defaultReflection: FloatProperty(
        name="DefaultReflection", 
        description="Default Reflection for creating a new material", 
        default = 1
    )

class MainPanel(bpy.types.Panel):
    bl_label = "Lights Setup"
    bl_idname = "OBJECT_PT_thatslit"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "That's Lit!"
    
    def draw(self, context):
        obj = context.object
        layout = self.layout
        scene = context.scene
        mytool = scene.LitProperties
        
        #Create a Simple Row
        
        row = layout.row()
        row.label(text="Set Lights", icon='OUTLINER_OB_LIGHT')
        
        col = layout.column(align=True)
        row = col.row(align=True)
        
        row = col.row(align=True)
        row.prop(mytool, "currentLetterGroup", expand=True)
        #row = col.row(align=True)
        #row.prop(mytool, "currentLetterGroup2", expand=True)
        
        row = layout.row()
        row.prop(mytool, "currentSide", expand=True)
        
        row = layout.row()
        row.prop(mytool, "currentNum", expand=True)
        
        row = layout.row()
        row.operator(SetObjectAssignment.bl_idname, text="Assign")
        row.prop(obj, '["ThatslitID"]', text="")
        
        
        #============= Material Setup Section ==================
        row = layout.row()
        row = layout.row() # i put two in order to seperate it a little more
        row.label(text="Material Setup:", icon="MATERIAL")
        row = layout.row()
        
        if (obj.material_slots.items() == []): # or (obj.material_slots[0].material != bpy.data.materials['Cyan'])
            col = layout.column(align=True)
            row = col.row(align=True)
            row.label(text="There is no material")
            row = col.row(align=True)
            row.label(text="applied to this object")
            row = layout.row()
            row = layout.row()
            row.operator(CreateNewMaterial.bl_idname, text="Create Material", icon="ADD")
        else:
            try:
                row.prop(obj.material_slots[0].material.node_tree.nodes["LitColorInput"].outputs[0], "default_value", text="Color")
                row = layout.row()
                row.label(text="Brightness:")
                row.prop(obj.material_slots[0].material.node_tree.nodes["ReflectEmission"].inputs[1], "default_value", text="")
                
                row = layout.row()
                row.label(text="Reflection:")
                row.prop(obj.material_slots[0].material.node_tree.nodes["LitEmission"].inputs[1], "default_value", text="")
            
                row = layout.row()
                row.label(text = "On/Off")
                row.prop(obj.material_slots[0].material.node_tree.nodes["LitMixer"].inputs[0], "default_value", text="")
                
                row = layout.row()
                row.operator(SetMaterialDefaults.bl_idname, text="Set Defaults")
            except:
                col = layout.column(align=True)
                row = col.row(align=True)
                row.label(text="Make sure the material")
                row = col.row(align=True)
                row.label(text="is setup correctly to")
                row = col.row(align=True)
                row.label(text="work with this addon")
                row = layout.row()
                row = layout.row()
                row.operator(CreateNewMaterial.bl_idname, text="Create Material", icon="ADD")
        
class RenderPanel(bpy.types.Panel):
    bl_label = "Quick Render"
    bl_idname = "OBJECT_PT_thatslitRender"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "That's Lit!"
    
    def draw(self, context):
        obj = context.object
        layout = self.layout
        scene = context.scene
        mytool = scene.LitProperties
        
        row = layout.row()
        row.label(text="Rendering Setup:", icon="RENDERLAYERS")
        
        row = layout.row()
        row.label(text="Render Type:")
        row.prop(mytool, "renderType", text="")
        
        row = layout.row()
        row.operator(SetRenderingNodes.bl_idname, text="Setup Render Nodes")
        
        col = layout.column(align=True)
        row = col.row(align=True)
        row.operator(RenderKeyframing.bl_idname, text="Keyframe Lights")
        row = col.row(align=True)
        row.operator(ClearLightKeyframes.bl_idname, text="Clear Keyfames")
        
        row = layout.row()
        row.label(text="Output Setup:", icon="OUTPUT")
        
        row = layout.row()
        row.prop(scene.render, "filepath", text="")
        
        row = layout.row()
        row.operator(RenderImages.bl_idname, text="Render Images", icon="RENDER_ANIMATION")

class AnimatePanel(bpy.types.Panel):
    bl_label = "Animate Lights"
    bl_idname = "OBJECT_PT_thatslitAnimate"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "That's Lit!"
    
    def draw(self, context):
        obj = context.object
        layout = self.layout
        scene = context.scene
        mytool = scene.LitProperties
        
        row = layout.row()
        layout.label(text="Light Show Setup: ", icon="SETTINGS")
        row = layout.row()
        row.operator("action.select_all", text="Add Replay File", icon="FILE_NEW")
        
        row = layout.row()
        row.label(text="Then I finish this part")

class SetMaterialDefaults(bpy.types.Operator):
    """Set the default values when creating new materials"""
    bl_idname = "object.set_material_defaults" #make sure to have the "." in the name here
    bl_label = "Sets defaults for materials created by ThatsLit!"

    def execute(self, context):
        Properties = context.scene.LitProperties
        obj = bpy.context.object
        
        Properties.defaultColor = obj.material_slots[0].material.node_tree.nodes["LitColorInput"].outputs[0].default_value
        Properties.defaultBrightness = float(obj.material_slots[0].material.node_tree.nodes["ReflectEmission"].inputs[1].default_value) #the names are backwards, I will adjust it in the new material creation soon
        Properties.defaultReflection = obj.material_slots[0].material.node_tree.nodes["LitEmission"].inputs[1].default_value

        #bpy.data.objects['Empty']['pro'] = Properties.defaultColor[0]
        
        return {'FINISHED'} #this just lets blender know the program finished succsesfully

class CreateNewMaterial(bpy.types.Operator):
    """Creates an emission material that works with this addon"""
    bl_idname = "object.create_new_material" #make sure to have the "." in the name here
    bl_label = "Creates the object material for ThatsLit!"

    transparentWhenOff: bpy.props.BoolProperty()

    @classmethod
    def poll(cls, context):
        return True

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)
    
    def draw(self, context):
        row = self.layout
        row.prop(self, "transparentWhenOff", text="Transperent when off?")

    def execute(self, context):
        Properties = context.scene.LitProperties
        
        try:
            defaultColor = Properties['defaultColor'].to_list()
        except:
            defaultColor = [1.0, 1.0, 1.0, 1.0]
            
        defaultBrightness = Properties.defaultBrightness
        defaultReflection = Properties.defaultReflection
        
        if len(bpy.context.object.material_slots) < 1:
            # if there is no slot then we append to create the slot and assign
            bpy.context.object.data.materials.append(bpy.data.materials.new(name="LitMaterial"))
        else:
            # we always want the material in slot[0]
            bpy.context.object.material_slots[0].material = bpy.data.materials.new(name="LitMaterial")

        bpy.context.object.material_slots[0].material.use_nodes = True

        node_tree = bpy.context.object.material_slots[0].material.node_tree

        if (self.transparentWhenOff == True):
            #bpy.data.objects['Empty']['prop'] = "YES"
            
            try:
                node_tree.nodes.remove(node_tree.nodes["Principled BSDF"])
            except:
                print("No principled to delete")
            
            lightOffShader = node_tree.nodes.new("ShaderNodeBsdfTransparent")
            bpy.context.object.material_slots[0].material.blend_method = 'BLEND'
        else:
            #bpy.data.objects['Empty']['prop'] = "NO"
            
            try:
                lightOffShader = node_tree.nodes["Principled BSDF"]
            except:
                lightOffShader = node_tree.nodes.new("ShaderNodeBsdfPrincipled")

        try:
            shaderOutput = node_tree.nodes["Material Output"]
        except:
            shaderOutput = node_tree.nodes.new("ShaderNodeOutputMaterial")

        mainEmission = node_tree.nodes.new("ShaderNodeEmission")
        reflectionEmission = node_tree.nodes.new("ShaderNodeEmission")
        cameraMix = node_tree.nodes.new("ShaderNodeMixShader")
        brightnessMix = node_tree.nodes.new("ShaderNodeMixShader")
        lightPathNode = node_tree.nodes.new("ShaderNodeLightPath")
        colorInputNode = node_tree.nodes.new("ShaderNodeRGB")
        noteOne = node_tree.nodes.new("NodeFrame")
        noteTwo = node_tree.nodes.new("NodeFrame")

        try:
            noteOne.text = bpy.data.texts['ThatsLit Shader Note One']
        except:
            bpy.data.texts.new(name="ThatsLit Shader Note One")
            bpy.data.texts["ThatsLit Shader Note One"].write(text="The That's Lit! addon looks at these three nodes for input values. Feel free to add more to this shader but dont delete these three nodes")
            noteOne.text = bpy.data.texts['ThatsLit Shader Note One']

        try:
            noteTwo.text = bpy.data.texts['ThatsLit Shader Note Two']
        except:
            bpy.data.texts.new(name="ThatsLit Shader Note Two")
            bpy.data.texts["ThatsLit Shader Note Two"].write(text="This Mix Shader node will be animated by the addon to turn on/off the light")
            noteTwo.text = bpy.data.texts['ThatsLit Shader Note Two']
            
        mainEmission.name = "LitEmission"
        reflectionEmission.name = "ReflectEmission"
        colorInputNode.name = "LitColorInput"
        brightnessMix.name = "LitMixer"

        brightnessMix.inputs[0].default_value = 0
        
        colorInputNode.outputs[0].default_value = tuple(defaultColor)
        mainEmission.inputs[1].default_value = defaultReflection
        reflectionEmission.inputs[1].default_value = defaultBrightness
        
        #(defaultColor[0], defaultColor[1], defaultColor[2], defaultColor[3])
        #defaultColor = Properties.defaultColor
        #defaultBrightness = Properties.defaultBrightness
        #defaultReflection = Properties.defaultReflection
        
        noteOne.width = 270
        noteOne.height = 145
        noteOne.location = (-193, -319)

        noteTwo.width = 290
        noteTwo.height = 87
        noteTwo.location = (541, -233)
        
        lightOffShader.location = (226, -230)
        mainEmission.location = (10, -75)
        reflectionEmission.location = (10, -200)
        cameraMix.location = (270, -45)
        brightnessMix.location = (517, -100)
        lightPathNode.location = (3, 281)
        colorInputNode.location = (-230, -70)
        shaderOutput.location = (725, -75)

        #node_tree.links.new(node1.outputs[0],node3.inputs[1])
        node_tree.links.new(brightnessMix.outputs[0], shaderOutput.inputs[0]) #Brightness mix > Material Output 0
        node_tree.links.new(lightOffShader.outputs[0], brightnessMix.inputs[2]) #Princlipled BSDF > Brightness mix 2
        node_tree.links.new(cameraMix.outputs[0], brightnessMix.inputs[1]) #Camera mix > Brightness mix 1
        node_tree.links.new(lightPathNode.outputs[0], cameraMix.inputs[0]) #Light Path > Camera Mix 0
        node_tree.links.new(mainEmission.outputs[0], cameraMix.inputs[1]) #Main Emission > Camera Mix 1
        node_tree.links.new(reflectionEmission.outputs[0], cameraMix.inputs[2]) #Reflection > Camera Mix 2
        node_tree.links.new(colorInputNode.outputs[0], mainEmission.inputs[0]) #Color Input > Main Emission 0
        node_tree.links.new(colorInputNode.outputs[0], reflectionEmission.inputs[0]) #Color Input > Main Emission 0
            
        return {'FINISHED'} #this just lets blender know the program finished succsesfully
    
class SetObjectAssignment(bpy.types.Operator):
    """Apply the element assignment to the selected light"""
    bl_idname = "object.set_assignment" #make sure to have the "." in the name here
    bl_label = "Sets the Object assignment for ThatsLit!"
    
    def execute(self, context):
        Properties = context.scene.LitProperties
        
        letterGroup = Properties.currentLetterGroup
        lightSide = Properties.currentSide
        lightNum = Properties.currentNum
        
        obj = bpy.context.object

        obj["ThatslitID"] = letterGroup + lightSide + lightNum
        
        return {'FINISHED'} #this just lets blender know the program finished succsesfully

class SetRenderingNodes(bpy.types.Operator):
    """Setup the nodes in the compositor, Normal just turns off Use Nodes in the compositor"""
    bl_idname = "object.set_rendering" #make sure to have the "." in the name here
    bl_label = "Sets up rendeing nodes from ThatsLit!"
    
    def execute(self, context):   
        Properties = context.scene.LitProperties
        RenderType = int(Properties.renderType) #0 = Normal Render | 1 = Simple Render | 2 = Shaded Render
        
        bpy.context.scene.use_nodes = True
        node_tree = bpy.context.scene.node_tree

        bpy.context.scene.view_layers["ViewLayer"].use_pass_combined = True

        if RenderType == 1:
            bpy.context.scene.render.engine = "BLENDER_EEVEE"
            bpy.context.scene.node_tree.nodes.clear()
            
            bpy.context.scene.view_layers["ViewLayer"].use_pass_emit = True
            
            outputNode = node_tree.nodes.new("CompositorNodeComposite")
            inputNode = node_tree.nodes.new("CompositorNodeRLayers")
            setAlphaNode = node_tree.nodes.new("CompositorNodeSetAlpha")
            colorRamp = node_tree.nodes.new("CompositorNodeValToRGB")
            
            outputNode.location = (1480, 366)
            inputNode.location = (593, 377)
            setAlphaNode.location = (1255, 375)
            colorRamp.location = (941, 250)
            
            colorRamp.color_ramp.interpolation = "CONSTANT"
            colorRamp.color_ramp.elements[1].position = 0.0001
            
            #node_tree.nodes["Render Layers.002"].outputs['Emit']
            node_tree.links.new(inputNode.outputs['Emit'], colorRamp.inputs[0]) #Emisson pass > Color Ramp
            node_tree.links.new(inputNode.outputs['Emit'], setAlphaNode.inputs[0]) #Emisson pass > Set Alpha
            node_tree.links.new(colorRamp.outputs[0], setAlphaNode.inputs[1]) #Color Ramp > Set Alpha
            node_tree.links.new(setAlphaNode.outputs[0], outputNode.inputs[0]) #Emisson pass > Set Alpha
        elif RenderType == 2:
            bpy.context.scene.render.engine = "CYCLES"
            bpy.context.scene.node_tree.nodes.clear()

            bpy.context.scene.view_layers["ViewLayer"].cycles.use_denoising = True
            bpy.context.scene.view_layers["ViewLayer"].cycles.denoising_store_passes = True
            bpy.context.scene.view_layers["ViewLayer"].use_pass_emit = True

            outputNode = node_tree.nodes.new("CompositorNodeComposite") #output
            inputNode = node_tree.nodes.new("CompositorNodeRLayers") #input
            denoiseImage = node_tree.nodes.new("CompositorNodeDenoise") #denoise image
            imageColorRamp = node_tree.nodes.new("CompositorNodeValToRGB") #image color ramp
            emissionColorRamp = node_tree.nodes.new("CompositorNodeValToRGB") #emission pass color ramp
            imageEmissionAdd = node_tree.nodes.new("CompositorNodeMixRGB") #add the image and the emission passes together
            normalizeAlphaImage = node_tree.nodes.new("CompositorNodeNormalize") #normalise our alpha defining image
            setAlpha = node_tree.nodes.new("CompositorNodeSetAlpha") #set image alpha

            inputNode.location = (-1146, 148)
            denoiseImage.location = (-821, 267)
            imageColorRamp.location = (-597, 215)
            emissionColorRamp.location = (-598, -32)
            imageEmissionAdd.location = (-244, 151)
            normalizeAlphaImage.location = (-24, 206)
            setAlpha.location = (195, 313)
            outputNode.location = (415, 243)

            imageEmissionAdd.blend_type = 'ADD'
            setAlpha.mode = 'REPLACE_ALPHA'

            imageColorRamp.color_ramp.elements.new(0.05)
            imageColorRamp.color_ramp.elements.new(0.282)
            imageColorRamp.color_ramp.elements[1].color = (0.25, 0.25, 0.25, 1)
            imageColorRamp.color_ramp.elements[2].color = (0.5, 0.5, 0.5, 1)
            imageColorRamp.color_ramp.elements[3].color = (0.8, 0.8, 0.8, 1)

            emissionColorRamp.color_ramp.elements[1].position = 0.46
            emissionColorRamp.color_ramp.interpolation = "CONSTANT"

            #node_tree.links.new(node1.outputs[0], node2.inputs[0]) #example command and easy to copy paste for the following conections
            node_tree.links.new(inputNode.outputs['Image'], denoiseImage.inputs[0]) #Image Pass > Image Denoise
            node_tree.links.new(inputNode.outputs['Denoising Normal'], denoiseImage.inputs[1]) #denoise normal > Image Denoise
            node_tree.links.new(inputNode.outputs['Denoising Albedo'], denoiseImage.inputs[2]) #denoise albedo > Image Denoise
            node_tree.links.new(inputNode.outputs['Emit'], emissionColorRamp.inputs[0]) #Emission pass > Emission Color Ramp

            node_tree.links.new(denoiseImage.outputs[0], imageColorRamp.inputs[0]) #Denoised Image > Image Color Ramp
            node_tree.links.new(denoiseImage.outputs[0], setAlpha.inputs[0]) #Denoise Image > Set Alpha

            node_tree.links.new(imageColorRamp.outputs[0], imageEmissionAdd.inputs[1]) #Image Color ramp > Image and Emission Add
            node_tree.links.new(emissionColorRamp.outputs[0], imageEmissionAdd.inputs[2]) #Emission Color ramp > Image and Emission Add

            node_tree.links.new(imageEmissionAdd.outputs[0], normalizeAlphaImage.inputs[0]) #Image and Emission Add > Normaize alpha image

            node_tree.links.new(normalizeAlphaImage.outputs[0], setAlpha.inputs[1])

            node_tree.links.new(setAlpha.outputs[0], outputNode.inputs[0])

        else:
            bpy.context.scene.render.engine = "CYCLES"
            bpy.context.scene.use_nodes = False
        
        return {'FINISHED'} #this just lets blender know the program finished succsesfully


class RenderKeyframing(bpy.types.Operator):
    """Keyframe working light elements to render one by one"""
    bl_idname = "object.render_keyframes" #make sure to have the "." in the name here
    bl_label = "lights working with ThatsLit! will keyframe to render one by one"
    
    def execute(self, context):   
        
        lightElementNames = ["AR1","AR2","AR3","AR4","AL1","AL2","AL3","AL4","BR1","BR2","BR3","BR4","BL1","BL2","BL3","BL4", "CR1","CR2","CR3","CR4","CL1","CL2","CL3","CL4","DR1","DR2","DR3","DR4","DL1","DL2","DL3","DL4","EL1","EL2","EL3","EL4","ER1","ER2","ER3","ER4","FL1","FL2","FL3","FL4","FR1","FR2","FR3","FR4","GL1","GL2","GL3","GL4","GR1","GR2","GR3","GR4","HL1","HL2","HL3","HL4","HR1","HR2","HR3", "HR4"]
        objectAssignments = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

        obj = bpy.data.objects

        frameCounter = 0 #track our frame
        lightAssignmentsFound = 0 #how many light assignment we were able to find
        matNotFound = 0 #how many materials didnt work

        for object in obj.items(): #for every object
            if obj[object[0]].get('ThatslitID') is not None: #if the property isnt nothing
                try: #try to find it in the name list and add it in the correct position
                    objectAssignments[lightElementNames.index(obj[object[0]].get('ThatslitID'))] = str(obj[object[0]].name)
                    lightAssignmentsFound += 1
                except: #if we couldnt find it in the list just move on
                    continue

        for objectName in objectAssignments: #for all the object names...
            if objectName == "": #if theres no name...
                continue #move on
            else: #if there is a name...
                try: #set the material to be off
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 1
                    #not moving on the another frame so all the materials turn on at the same time at the end
                except: #no material found just move on
                    continue

        #frameCounter += 1

        for objectName in objectAssignments: #for all the object names...
            frameCounter += 1 #add one to the counter so we move onto the next frame
            
            if objectName == "": #if theres no name...
                continue #move on
            else: #if there is a name...
                try: #one frame before turn the light off and set a keyframe. then set the material to illuminate and set a keyframe. on the next frame set the light to be off and add another keyframe
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 1
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_insert(data_path="default_value", frame=frameCounter - 1)
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 0
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_insert(data_path="default_value", frame=frameCounter)
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 1
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_insert(data_path="default_value", frame=frameCounter + 1)
                except: #if we couldnt find the node we needed to animate add to the material not found count
                    matNotFound += 1
                    
        
        frameCounter += 1 #add one to the counter so we move onto the next frame
            
            
        for objectName in objectAssignments: #for all the object names...
            if objectName == "": #if theres no name...
                continue #move on
            else: #if there is a name...
                try: #set the material to be off. on the next frame turn it back on
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 1
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_insert(data_path="default_value", frame=frameCounter)
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 0
                    obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_insert(data_path="default_value", frame=frameCounter + 1)
                    #not moving on the another frame so all the materials turn on at the same time at the end
                except: #no material found just move on
                    continue
        
        bpy.context.scene.frame_end = 64;
        
        return {'FINISHED'} #this just lets blender know the program finished succsesfully

class ClearLightKeyframes(bpy.types.Operator):
    """Clear all Keyframes for working light elements"""
    bl_idname = "object.clear_keyframes" #make sure to have the "." in the name here
    bl_label = "lights working with ThatsLit! will clear keyframes"
    
    def execute(self, context):
        beforeFrameLength = bpy.context.scene.frame_end
        
        bpy.context.scene.frame_end += 5
           
        lightElementNames = ["AR1","AR2","AR3","AR4","AL1","AL2","AL3","AL4","BR1","BR2","BR3","BR4","BL1","BL2","BL3","BL4", "CR1","CR2","CR3","CR4","CL1","CL2","CL3","CL4","DR1","DR2","DR3","DR4","DL1","DL2","DL3","DL4","EL1","EL2","EL3","EL4","ER1","ER2","ER3","ER4","FL1","FL2","FL3","FL4","FR1","FR2","FR3","FR4","GL1","GL2","GL3","GL4","GR1","GR2","GR3","GR4","HL1","HL2","HL3","HL4","HR1","HR2","HR3", "HR4"]
        objectAssignments = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

        obj = bpy.data.objects

        for object in obj.items(): #for every object
            if obj[object[0]].get('ThatslitID') is not None: #if the property isnt nothing
                try: #try to find it in the name list and add it in the correct position
                    objectAssignments[lightElementNames.index(obj[object[0]].get('ThatslitID'))] = str(obj[object[0]].name)
                    lightAssignmentsFound += 1
                except: #if we couldnt find it in the list just move on
                    continue

        for i in range(bpy.context.scene.frame_end): #for all the frames...
            for objectName in objectAssignments: #for all the object names...
                if objectName == "": #if theres no name...
                    continue #move on
                else: #if there is a name...
                    try: #remove the keyframe
                        obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].keyframe_delete("default_value", frame=i)
                        #not moving on the another frame so all the materials turn on at the same time at the end
                    except: #no material found just move on
                        continue

        for objectName in objectAssignments: #for all the object names...
                if objectName == "": #if theres no name...
                    continue #move on
                else: #if there is a name...
                    try: #remove the keyframe
                        obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value = 0
                        #not moving on the another frame so all the materials turn on at the same time at the end
                    except: #no material found just move on
                        continue
        
        bpy.context.scene.frame_end = beforeFrameLength
                    
        return {'FINISHED'} #this just lets blender know the program finished succsesfully
    
class RenderImages(bpy.types.Operator):
    """Render images for working lights"""
    bl_idname = "object.render_images" #make sure to have the "." in the name here
    bl_label = "Are you sure you want to Coninue?"
    
    def draw(self, context):
        layout = self.layout
        
        col = layout.column(align=True)
        row = col.row(align=True)
        row.label(text="This will render all the images that have working lights.")
        row = col.row(align=True)
        row.label(text="Once started blender will be unresponsive until all")
        row = col.row(align=True)
        row.label(text="the images are rendered. Be sure to save your file!")
        
        col = layout.column(align=True)
        row = col.row(align=True)
        row.label(text="I reccomend setting a frame time limit if rendering")
        row = col.row(align=True)
        row.label(text='in cycles. in Render Properties under the "Render"')
        row = col.row(align=True)
        row.label(text='dropdown set the "Time Limit". 0 sec would render')
        row = col.row(align=True)
        row.label(text='until the noise threshold is met.')
    
    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)
    
    def execute(self, context):
        
        lightElementNames = ["AR1","AR2","AR3","AR4","AL1","AL2","AL3","AL4","BR1","BR2","BR3","BR4","BL1","BL2","BL3","BL4", "CR1","CR2","CR3","CR4","CL1","CL2","CL3","CL4","DR1","DR2","DR3","DR4","DL1","DL2","DL3","DL4","EL1","EL2","EL3","EL4","ER1","ER2","ER3","ER4","FL1","FL2","FL3","FL4","FR1","FR2","FR3","FR4","GL1","GL2","GL3","GL4","GR1","GR2","GR3","GR4","HL1","HL2","HL3","HL4","HR1","HR2","HR3", "HR4"]
        objectAssignments = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]

        obj = bpy.data.objects

        getValue = 0

        scene = bpy.context.scene
        fp = scene.render.filepath # get existing output path

        frames = []

        for object in obj.items(): #for every object
            if obj[object[0]].get('ThatslitID') is not None: #if the property isnt nothing
                try: #try to find it in the name list and add it to the correct position in our objectAssignments list
                    objectAssignments[lightElementNames.index(obj[object[0]].get('ThatslitID'))] = str(obj[object[0]].name)
                    lightAssignmentsFound += 1
                except: #if we couldnt find it in the list just move on
                    continue

        for objectName in objectAssignments: #for all the object names...
            if objectName == "": #if theres no name...
                continue #move on
            else: #if there is a name...
                try: #try to get the material value to make sure theres a working material there
                    getValue = obj[objectName].material_slots[0].material.node_tree.nodes['LitMixer'].inputs[0].default_value
                    frames.append(objectAssignments.index(objectName) + 1)
                except: #no material found just move on
                    continue

        #bpy.data.objects["Empty"]["Output1"] = frames


        #Set the existing images to render
        scene.render.image_settings.file_format = 'PNG' # set output format to .png

        for frame_nr in frames:
            
            # set current frame to frame 5
            scene.frame_set(frame_nr)

            # set output path so render won't get overwritten
            scene.render.filepath = fp + str(lightElementNames[frame_nr - 1])
            bpy.ops.render.render(write_still=True) # render still

        # restore the filepath
        scene.render.filepath = fp
        
        return {'FINISHED'} #this just lets blender know the program finished succsesfully

classes = [ #just put all the classes we will be registering here
    CreateNewMaterial, #this is so we dont have to write a command for each one
    MainPanel, #in the register and unregister parts of the code
    MainProperties,
    RenderPanel,
    #AnimatePanel, #dont add this panel yet cause it's not done
    SetObjectAssignment,
    SetRenderingNodes,
    RenderKeyframing,
    ClearLightKeyframes,
    SetMaterialDefaults,
    RenderImages
]

class_register, class_unregister = bpy.utils.register_classes_factory(classes)

def register():
    class_register()
    bpy.types.Scene.LitProperties = PointerProperty(type=MainProperties)


def unregister():
    class_unregister()

if __name__ == "__main__":
    register()