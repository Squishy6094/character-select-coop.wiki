# UI Asset Templates for CoopDX

This page documents the available **UI asset templates** for creating custom characters in *Super Mario 64* using **CoopDX**.

These templates are intended for creators who want to replace UI elements that normally use **Mario’s face or character imagery** (e.g., health meters, icons, and menu transitions).

The blend files were created using **Blender v4.5.6**, so I cannot guarantee they will open in older versions. Newer versions of Blender should be fine.

> No character model or rigging templates are included here. These are strictly for 2D/UI assets.

All templates are created using **Blender** and **Photoshop** and are provided as **layered files** to make editing as accessible as possible.

### Template files can be found here: [Download the Template Repository](https://github.com/Squishy6094/char-select-template)

<sub>Page maintained by Mike Selcouth — Support on [Ko-fi](https://ko-fi.com/mike_selcouth)</sub>

---

## The Goal
By the end of this guide, you will have a set of UI assets that look like this, but for your own custom character:

<img src="https://github.com/user-attachments/assets/046fc230-7030-4ccb-9f72-5cd2bf420afc" width="600" alt="Final Result Preview" />

---

## Terminology & Concepts
If you are new to modding or 3D art, check the terms below.

<details>
<summary><strong>Click to expand Key Terms</strong></summary>

### Software Used
* **Blender:** For 3D modeling and rendering.
* **Adobe Photoshop / Illustrator:** For texture editing.
* *Alternative:* **GIMP** (or any editor that supports layers).

### Glossary

| Term | Definition | Context for this Guide |
| :--- | :--- | :--- |
| **Raster** | Images made of pixels (PNG, JPG). | Used for final game textures. Loses quality if scaled up. |
| **Vector** | Images made of paths (SVG, AI). | Used for base shapes/outlines. Scales infinitely. |
| **SVG** | Scalable Vector Graphics. | Used here to create clean base shapes in Blender. |
| **Mask** | A tool to hide parts of a layer. | White = Visible, Black = Hidden. Don't delete pixels; mask them! |
| **UVs** | 2D map of a 3D object. | Controls how your image texture wraps around the mesh. |
| **Mesh** | The 3D object itself. | We use simple meshes to render the UI icons. |
| **Material** | Settings for surface look. | Connects your texture image to the mesh. |

</details>

---

# Useful Links

If you got to this page from somewhere else, here are some links that could be useful to you!

Main Page for COOPDX: https://sm64coopdx.com/

Character Select Modpage: https://mods.sm64coopdx.com/mods/character-select.149/

Actual Character Template: https://github.com/coop-deluxe/character-template

# Phase 1: Create a Character Silhouette

**Required for:** Power Meter, Course Icon, Transition Screen.

Before starting any specific template, you must create a black silhouette of your character’s head. There are two ways to do this.

### Method A: SVG (Recommended)
This method produces the cleanest results and easiest geometry to work with in Blender.

1.  Create your silhouette in a vector editor (Illustrator, Inkscape).
2.  Fill the shape completely **black**.
3.  Add a **solid outline** around the silhouette.
4.  Convert the outline to a path.
5.  Export as **SVG**.

> **Why the outline?**
> Without an outline, scaling the shape or creating bevels in Blender will create messy, uneven geometry. See the comparison below:

<img src="https://github.com/user-attachments/assets/74b07f8b-7c35-4bc2-92ac-eda0778f7dd2" width="500" alt="Bad vs Good Geometry" />

<img src="https://github.com/user-attachments/assets/60f7b5e3-cfdf-48ba-87ea-d637669e5b70" width="300" alt="SVG Example" />

### Method B: Raster Trace
If you cannot create an SVG, draw the silhouette manually in a raster program (Photoshop/GIMP), import it into Blender as a reference plane, and trace it using Blender's mesh tools.

---

# Phase 2: Core Mesh Setup
**Used for:** Power Meter, Course Icon.

We will create a "Master Mesh" that can be reused to save time.

### 1. Import and Clean
1.  Open Blender.
2.  Import your SVG.
3.  Select the object and check its properties.
    * **Fill:** None (Strokes only).
    * **Resolution:** Lower it! (A lower resolution makes editing easier. Don't go too low, but avoid high density).


<img width="600" alt="Properties" src="https://github.com/user-attachments/assets/40689359-ab75-46e1-b0dd-6cbd80ff6e96" />


<img src="https://github.com/user-attachments/assets/2dacca96-3bfc-4563-a4df-d12587efa501" width="600" alt="Outline Check" />


You should clearly see an **inner shape** (the face) and an **outer loop** (the bevel).

### 2. Convert and Bridge
1.  Right-click the SVG object and **Convert to Mesh**.
2.  Enter **Edit Mode (TAB)**.
3.  **Bridge the loops:** Select vertices on the inner loop and corresponding vertices on the outer loop. Press `F` to create faces (quads).
    * Start at the sharp corners to ensure good topology.
4.  Continue pressing `F` to fill the gap between the outlines.

<img src="https://github.com/user-attachments/assets/cb054ef5-684a-4d90-b826-9674e7956e3c" width="400" alt="Bridging process" />

### 3. Fill the Center
1.  Hold `Alt` + `Left Click` on the innermost edge loop to select it.
2.  Press `F` to fill the center.
    * This creates a large N-Gon. This is acceptable for these flat UI assets.
3.  Right-click in Object Mode and select **Shade Auto Smooth**.

**Save this file.** We will append (import) this mesh into the specific template files below.

---

# Asset 1: Power Meter
<img src="https://github.com/user-attachments/assets/e7fb356a-0b63-4272-9cf3-6b3f164b00f6" width="64" alt="Power Meter Icon" />

**Goal:** Replace Mario's face on the HUD power meter.

### 1. Setup
1.  Open the Power Meter template file.
2.  **Append** the mesh you created in Phase 2.
3.  Use the reference images included in the file to align your mesh with the "POWER" text frame.

<img width="300" alt="Append" src="https://github.com/user-attachments/assets/acd4b0da-a0f4-4163-be75-6754c0c9b39a" />


### 2. Modeling Tweaks
1.  Select the main face of your mesh.
2.  Press `I` to **Inset** slightly.
3.  Press `G`, then `Y` to pull the face forward slightly (adding depth).
4.  (Optional) Bevel the outer edge (`Ctrl + B`) for a smoother light catch.

<img src="https://github.com/user-attachments/assets/c62005d7-d1d4-43e4-b92d-0ed9fe789f90" width="500" alt="Bevel Example" />

### 3. UV & Material
1.  Press `0` (Numpad) for Camera View.
2.  Select the mesh, enter Edit Mode, press `U` -> **Project from View**.
3.  Go to the **UV Editing** tab.
4.  Select the "Wood Texture" material for your mesh.
5.  Move/Scale your UVs until the wood grain looks correct on your face shape.

<img width="800" alt="Material" src="https://github.com/user-attachments/assets/cd751660-fba2-4aec-bcd2-b822d3b587fd" />


### 4. Render
1.  Press `F12` to render.
2.  Save the image and use the provided PSD to finalize the 64x64 texture.

### 5. Using the provided PSD file

The PSD file has the Power text, and every state of the meter separated into their own layers. When you import your render, you will need to put it below each "State", 1-8, and then toggle each layer and save each consecutive image. You should end up with a set of files like this:

<img width="800" alt="power meter examples" src="https://github.com/user-attachments/assets/7041b855-278d-415c-a54c-7ff21b2da15e" />


---

# Asset 2: Course Icon
<img src="https://github.com/user-attachments/assets/d4e784f1-b794-4475-9724-0f3bffee9f38" width="64" alt="Course Icon" />

**Goal:** The wooden icon shown on the course/star select screen.

### 1. Setup
1.  Open the Course Icon template file.
2.  **Append** your silhouette mesh.
3.  Position it in front of the camera using the references.

### 2. The Boolean Cut
We need to "carve" your character into the wood.

1.  **Duplicate the Face:** In Edit Mode, select the front face of your silhouette. Press `Shift + D` (Duplicate), then `P` -> **Separate by Selection**.
2.  **Boolean:** Select the lighter-colored Wood Base mesh. Add a **Boolean Modifier**.
    * Type: **Difference**
    * Object: Your main silhouette mesh.
    * Solver: **Fast** (or Float).
3.  **Apply** the modifier. You should now see a hole in the wood in the shape of your character.

<img width="400" alt="Boolean 1" src="https://github.com/user-attachments/assets/c284fa51-28bd-4aac-b1dd-f02cc89e10c8" />


<img src="https://github.com/user-attachments/assets/dfbffdec-bbcc-4d4f-9b1d-b959795ac203" width="400" alt="Boolean Cut" />

### 3. Filling the Depth
1.  Take the single face you duplicated/separated in Step 1.
2.  Move it back (`G`, `Y`) into the hole.
3.  **Join Objects:** Select the face and the Wood Base, press `Ctrl + J`.
4.  **Bridge:** In Edit Mode, bridge the gap between the cutout edges and your back face to create the inner walls.

<img width="400" alt="Duplicated Face" src="https://github.com/user-attachments/assets/26a126b4-ce04-4409-ac61-06e3d4f32423" />

<img src="https://github.com/user-attachments/assets/6cbf4855-8096-4ac2-a75e-ffc47fb76b99" width="400" alt="Filled Depth" />

### 4. Final UVs
1.  Select both the inner wood mesh and outer wood mesh.
2.  Press `U` -> **Project from View** (while in Camera view).
3.  In the UV tab, press `A` to select ALL. Adjust the islands so the wood grain flows continuously across the whole object.

<img src="https://github.com/user-attachments/assets/ccb70b64-0903-4e0b-8bee-48261486ca80" width ="400" alt="Project from View" />


**Render with `F12` and Save.**

---

# Asset 3: Character Screen Transition
<img src="https://github.com/user-attachments/assets/12fcab65-e7a1-491d-a50d-1edc7e158f99" width="64" alt="Transition Icon" />

**Goal:** The transition wipe shown when collecting a star.
**Tools:** Photoshop / Image Editor (No Blender required).

This asset relies on **Masking** and **Blur**.

<img src="https://github.com/user-attachments/assets/6f91d76f-a92d-4c91-b34a-0160afa105fb"  width="500" alt="Mask Example"/>


1.  Open the provided PSD.
2.  Place your character silhouette on a layer **above** the solid white fill.
3.  **Create a Mask:**
    * Select the white fill layer.
    * Use the Magic Wand to select your silhouette shape.
    * Apply this selection as a mask to the white layer.
4.  **Blur:**
    * Select the mask.
    * Apply **Gaussian Blur**.
    * Target a value of **0.7 - 0.8**.
5.  **Export** as PNG.

> **Tip:** The blur should be subtle. We want soft anti-aliased edges, not a fuzzy blob.

---

# Asset 4: Life Counter
<img src="https://github.com/user-attachments/assets/a9e662ec-2a91-428f-9fbf-066c64c466a4" width="100" alt="Life Counter Example" />

**Goal:** The 3D head icon next to the life count (x4).

### 1. Requirements
You need a 3D mesh of your character’s head.
* *High Poly:* Looks best.
* *Low Poly:* Acceptable if that's all you have.

### 2. Process
1.  Open the Life Icon Blender file.
2.  Import your head mesh.
3.  Position it within the camera frame (Numpad `0`).
4.  **Render (F12).**

### 3. Material Tips
To match the N64 render style:
* Use a simple material.
* Set the **Specular Tint** to a lighter version of your base color.
* Avoid complex PBR shaders; keep it looking "plastic" or "toy-like".

<img src="https://github.com/user-attachments/assets/0e53ee61-1b26-4761-a5bb-e56a5fc3e6b2" width="200" alt="Material Settings" />

# Last Step for UI: Getting the images in the game!

> I will fill this in later once I know how it works. Ideally, there will be a folder with all the UI set up, and all that needs to be done is replacing the files with the custom made ones.

---