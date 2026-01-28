[text](url)# Notes/Info
This page documents the available **UI asset templates** for creating custom characters in *Super Mario 64* using **CoopDX**.

These templates are intended for creators who want to replace or customize UI elements that normally use **Mario’s face or character imagery**, such as health meters, icons, and menu transitions. No character model or rigging templates are included.

All templates are created using **Blender** and **Photoshop**, and are provided as **layered files** to make editing as accessible as possible. Some familiarity with these tools is helpful, but each asset will have its own step-by-step guide.


All template files can be found in the  
[Character Select Template Repository](https://github.com/Squishy6094/char-select-template)

<sub>Page is maintained by Mike Selcouth — Support on [Ko-fi](https://ko-fi.com/mike_selcouth)</sub>

By the end of it all, you should have a set of UI assets that look like this, but for your own custom characters! 

<img width="1209" height="735" alt="image" src="https://github.com/user-attachments/assets/5fb93e75-8840-4197-b06b-6a25a3000f9e" />

<details>
<summary><strong>Familiar Terms & Concepts</strong></summary>

This page uses some common art, 3D, and modding terminology. You do not need to be an expert, but understanding these basics will make the templates and tutorials much easier to follow.

**Software Used**
The templates and tutorials are created using:
- **Blender**
- **Adobe Photoshop**
- **Adobe Illustrator**

Alternatives such as **GIMP** can be used, as long as the editor supports layered files. You don't need to use the same software I did except in the case of Blender.

---

**Raster**
A **raster image** is made of pixels.
- Examples: PNG, JPG, PSD
- Used for all final in-game textures
- Loses quality if scaled up too much

All exported assets for the game will be raster images.

---

**Vector**
A **vector image** is made of shapes and paths instead of pixels.
- Examples: SVG, AI
- Can be scaled without losing quality
- Often used for clean shapes, icons, or guides

Vectors are usually converted to raster images before final export.

---

**SVG**
**(Scalable Vector Graphics)** files are vector-based.
- Used for precise outlines or base shapes
- Can be imported into Photoshop or Blender
- Not used directly by the game

If an SVG is included, it is meant as a starting point or reference.

---

**Layers**
Layers allow different parts of an image to be edited separately.
- Templates include labeled layers and groups
- Editing on separate layers is strongly recommended
- Avoid flattening unless the guide tells you to

Keeping layers intact makes fixes and revisions much easier.

---

**Masks**
Masks control visibility without deleting pixels.
- White = visible
- Black = hidden
- Used to keep artwork within safe areas

Masks are common in UI templates and should usually be left intact.

---

**UVs / UV Mapping**
**UVs** control how a 2D image is applied to a 3D mesh.
- Relevant for Blender-based templates
- You may need to create a simple mesh and project UVs onto an image
- Only minor UV editing is required

The goal is simply to make sure the texture appears correctly on the mesh.  
You do not need advanced UV knowledge for these tutorials.

---

**Mesh**
A **mesh** is the 3D shape an image is applied to.
- Made of vertices, edges, and faces
- Used in Blender to preview UI assets correctly
- Usually very simple for these templates

Meshes used here are for setup and rendering, not gameplay models.

---

**Materials**
A **material** tells Blender how a texture is displayed on a mesh.
- Connects an image to the mesh
- Already mostly set up in provided files
- Usually requires minimal changes

You will mainly be swapping images, not building materials from scratch.

---

**Canvas Size**
The **canvas size** is the resolution of the image.
- Templates use exact sizes required by the game
- Do not resize unless instructed
- Incorrect sizes can cause visual issues in-game

---

**Transparency**
Transparency allows parts of an image to be invisible.
- Appears as a checkerboard pattern
- Requires formats like PNG
- Important for UI and icons

Transparency should always be preserved unless stated otherwise.

---

**Guides & Safe Areas**
Guides show where important content should stay.
- Not included in final exports
- Prevent cropping or misalignment
- Usually hidden before exporting

---

**Exporting**
Exporting creates the final file used by the game.
- Follow format and settings exactly
- Do not apply scaling or filters during export
- Only export what the guide specifies


</details>


## Shared First Step: Create a Character Silhouette

Before starting any individual template, you should create a black silhouette of your character’s head.

The preferred method is using an **SVG**.
If you are unfamiliar with SVGs, a Mario example is provided so you can study or practice with it.

### Recommended Method (SVG)

1. Create your silhouette in a vector editor (Illustrator or Inkscape).
2. Fill the shape completely black.
3. Add an outline around the silhouette.
4. Export the file as an SVG.

<img width="940" height="798" alt="image" src="https://github.com/user-attachments/assets/ef1f4cb5-be85-4704-b79e-b4f2917fe1dd" />


The outline is extremely important.
Without it, scaling the shape in Blender or creating inner bevels will result in uneven geometry.

<img width="1254" height="677" alt="image" src="https://github.com/user-attachments/assets/47a9b494-c38b-4265-814b-199f4aaa9ece" />

The left mesh showcases what will happen if you try to scale from a single curve. The right side mesh shows how its done "properly".

### Alternative Method (No SVG)

If you cannot create an SVG:
- Draw the silhouette manually
- Import it into Blender
- Trace it using Blender’s mesh tools

If you create:
- One clean SVG silhouette
- One acceptable head mesh

You can complete **all assets** with minimal extra work.

If you are unsure about proportions or style:
- Compare against the provided Mario assets
- Match scale before adjusting anything else

Also, be open to feedback! People in servers and other places will definitely help if you are trying to match a specific look.

##Creating the mesh for the Health Meter and Course Icon

Once the SVG is done, you can import it into Blender. Once you complete this step, you can append the mesh you made to reuse it and save work. 

<img width="611" height="685" alt="image" src="https://github.com/user-attachments/assets/89cd224f-da72-4c6a-8502-d3a1bc199f0a" />


<img width="1212" height="762" alt="image" src="https://github.com/user-attachments/assets/8cd1c8e6-08c9-4d84-971e-eadf0aaf5180" />

If you are using the provided Mario SVG, you can follow along exactly. Once imported, select the SVG object and check its properties:

Make sure the SVG has no fill
The shape should only consist of strokes / outlines
Lower the SVG resolution. a lower resolution creates cleaner, easier-to-edit geometry. Don't make it look too crunchy though.

At this stage, you should clearly see:
An inner shape, which defines the flat face
An outer outline, which will define the bevel

<img width="1302" height="744" alt="image" src="https://github.com/user-attachments/assets/2dacca96-3bfc-4563-a4df-d12587efa501" />

With the SVG selected, right-click and convert it to a mesh.

Enter Edit Mode (TAB) and inspect the geometry.
You should see two distinct edge loops:

The inner loop (face)
The outer loop (bevel)

If the shape looks overly dense, undo and reduce the SVG resolution further before converting again. For some parts, you will need to edit the mesh manually. 

<img width="674" height="529" alt="image" src="https://github.com/user-attachments/assets/0b960ee6-159f-42c1-9e02-215bb055c038" />

After you have cleaned up the mesh a little bit, you will start bridging the vertices between the two outlines. For every sharp corner in your shape, select the two vertices that make up the corner and press F to fill, and create an edge. 

<img width="1092" height="871" alt="image" src="https://github.com/user-attachments/assets/42cb9d06-f83c-49d8-be39-847c4b99738a" />

Then, select four of the vertices, and press F to fill again, and you should see a quad. Then, select one of the edges, and keep pressing F to fill in the rest of the shape. 

<img width="803" height="815" alt="image" src="https://github.com/user-attachments/assets/cb054ef5-684a-4d90-b826-9674e7956e3c" />

you can just keep pressing F to fill, you might have to undo and add vertices so the fill stays even. The end result should look something like this: 

<img width="867" height="823" alt="image" src="https://github.com/user-attachments/assets/a9f57b86-f6ca-4b81-a049-e481a5e77276" />

After that, you can hold ALT and left click the inner edge, and press F to fill. This will create a massive N-Gon, but it will become a single face you can pull forward or backward to change the depth of the shape. This one shape is what we will use to finish the Power Meter and Course Icon.

<img width="898" height="840" alt="image" src="https://github.com/user-attachments/assets/99bdcb8e-691f-46d6-a17e-78b5a1858cff" />






# Health Meter

<img width="64" height="64" alt="8" src="https://github.com/user-attachments/assets/e7fb356a-0b63-4272-9cf3-6b3f164b00f6" />

The in-game "Power" Meter displayed during gameplay. 

This template is designed to replace Mario’s health meter with a character-specific version while preserving readability and compatibility with CoopDX.

**Template Notes:**

Step-by-step instructions are provided below.

---

# Course Icon

<img width="64" height="64" alt="Cs default" src="https://github.com/user-attachments/assets/d4e784f1-b794-4475-9724-0f3bffee9f38" />

The character icon shown during course and mission selection.

The Course Icon uses the **same silhouette** as the Power Meter.

If you completed the Power Meter tutorial, most of the work is already done.




Because this asset is small on-screen, clean shapes matter more than surface detail.

<!-- Image suggestion:
Final Course Icon next to in-game mission select screen
-->

---


Step-by-step instructions are provided below.

---

# Character Screen Transition

<img width="64" height="64" alt="mario" src="https://github.com/user-attachments/assets/12fcab65-e7a1-491d-a50d-1edc7e158f99" />

The transition screen shown when collecting a power star, or other related screens.


**Template Notes:**


Step-by-step instructions are provided below.

---

# Life Counter

<img width="48" height="16" alt="life counter full example" src="https://github.com/user-attachments/assets/a9e662ec-2a91-428f-9fbf-066c64c466a4" />

The character icon shown next to the player’s remaining lives.

This template replaces Mario’s life icon with a character-specific image while maintaining visibility and consistency with the original UI.

**Template Notes:**


Step-by-step instructions are provided below.

---