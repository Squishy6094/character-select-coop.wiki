# Notes/Info
This page documents the available **UI asset templates** for creating custom characters in *Super Mario 64* using **CoopDX**.

These templates are intended for creators who want to replace or customize UI elements that normally use **Mario’s face or character imagery**, such as health meters, icons, and menu transitions. No character model or rigging templates are included.

All templates are created using **Blender** and **Photoshop**, and are provided as **layered files** to make editing as accessible as possible. Some familiarity with these tools is helpful, but each asset will have its own step-by-step guide.


All template files can be found in the  
[Character Select Template Repository](https://github.com/Squishy6094/char-select-template)

<sub>Page is maintained by Mike Selcouth — Support on [Ko-fi](https://ko-fi.com/mike_selcouth)</sub>

## Familiar Terms & Concepts

This page uses some common art, 3D, and modding terminology. You do not need to be an expert, but understanding these basics will make the templates and tutorials much easier to follow.

### Software Used
The templates and tutorials are created using:
- **Blender** (3D setup, meshes, cameras, and UV projection)
- **Adobe Photoshop** (texture editing and final exports)
- **Adobe Illustrator** (vector-based shapes and guides)

You do **not** need Adobe software specifically. Alternatives such as **GIMP** (for PSD files) and other image editors that support layers can be used.  
Note that layered files **cannot** be opened in simple editors like MS Paint.

---

### Raster
A **raster image** is made of pixels.
- Examples: PNG, JPG
- Used for all final in-game textures
- Loses quality if scaled up too much

All exported assets for the game will be raster images.

---

### Vector
A **vector image** is made of points and paths instead of pixels.
- Examples: SVG, AI
- Can be scaled without losing quality
- Often used for clean shapes, icons, or guides

Vectors are usually converted to raster images before final export.

---

### SVG
**SVG (Scalable Vector Graphics)** files are vector-based.
- Used for precise outlines or base shapes
- Can be imported into Photoshop or Blender
- Not used directly by the game

An SVG of Mario's head will be included in most templates, SVG makes it easiest to work with the base shape.

---

### Layers
Layers allow different parts of an image to be edited separately.
- Templates include labeled layers and groups
- Editing on separate layers is strongly recommended
- Avoid flattening where you can so you can edit things later

Keeping layers intact makes fixes and revisions much easier.

---

### Masks
Masks control visibility without deleting pixels.
- White = visible
- Black = hidden
- Used to keep artwork within safe areas

Masks are common in UI templates and should usually be left intact.

---

### UVs / UV Mapping
**UVs** control how a 2D image is applied to a 3D mesh.
- Relevant for Blender-based templates
- You will need to create a simple mesh and project UVs onto an image
- Only minor UV editing is required

The goal is simply to make sure the texture appears correctly on the mesh.  
You do not need advanced UV knowledge for these tutorials.

---

### Mesh
A **mesh** is the 3D shape an image is applied to.
- Made of vertices, edges, and faces
- Used in Blender to preview UI assets correctly
- Usually very simple for these templates

Meshes used here are for setup and rendering, not gameplay models.

---

### Materials
A **material** tells Blender how a texture is displayed on a mesh.
- Connects an image to the mesh
- Already mostly set up in provided files
- Usually requires minimal changes

You will mainly be swapping images, not building materials from scratch.

---

### Canvas Size
The **canvas size** is the resolution of the image.
- Templates use exact sizes required by the game
- Do not resize unless instructed
- Incorrect sizes can cause visual issues in-game

---

### Transparency
Transparency allows parts of an image to be invisible.
- Appears as a checkerboard pattern
- Requires formats like PNG
- Important for UI and icons

Transparency should always be preserved unless stated otherwise.

---

### Guides & Safe Areas
Guides show where important content should stay.
- Not included in final exports
- Prevent cropping or misalignment
- Usually hidden before exporting

---

### Exporting
Exporting creates the final file used by the game.
- Follow format and settings exactly
- Do not apply scaling or filters during export
- Only export what the guide specifies

Incorrect export settings are one of the most common issues.


# Health Meter

The in-game "Power" Meter displayed during gameplay.

This template is designed to replace Mario’s health meter with a character-specific version while preserving readability and compatibility with CoopDX.

**Template Notes:**

Step-by-step instructions are provided below.

---

# Course Icon

The character icon shown during course and mission selection.

This template is intended to help create clear, readable icons that represent a character at a glance without overwhelming detail.

**Template Notes:**


Step-by-step instructions are provided below.

---

# Character Screen Transition

The transition screen shown when collecting a power star, or other related screens.


**Template Notes:**


Step-by-step instructions are provided below.

---

# Life Counter

The character icon shown next to the player’s remaining lives.

This template replaces Mario’s life icon with a character-specific image while maintaining visibility and consistency with the original UI.

**Template Notes:**


Step-by-step instructions are provided below.

---