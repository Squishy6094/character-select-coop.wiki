A heavily documented tutorial on modeling Custom Characters for Character Select

Dependencies:
- [Blender 3.6 LTS](https://www.blender.org/download/releases/3-6)
- [Fast64 Gart](https://github.com/ManIsCat2/Fast64-Gart)

# The Corrective Scale
In coop, you may notice that taller characters have issues with their positions and legs in some animations. Keeb's Waluigi in excoop used offsets in code to fix this, but there are different methods now. One of these is called the corrective scale. Waluigi and Toad's normal models in coopdx use this. Here's an example of what waluigi would look like with and without it.

| With Corrective Scale | Without Corrective Scale |
|---|---|
| ![withcorrective](https://github.com/user-attachments/assets/7116738a-18b4-45ac-aa82-53fc300a7d87) | ![withoutcorrective](https://github.com/user-attachments/assets/4dbd724a-c79e-4e28-9f72-1ab940104735) |


First, select the measuring tool (blue in image) on the left of your screen.

<img width="72" height="437" alt="tools_blender_1" src="https://github.com/user-attachments/assets/b47d6316-f6c5-4a62-8e07-7a8bb773849f" />

Next, you'll want to hide everything except for your armature and hold the Ctrl key to snap to the bottom of one of your Thigh Bones. Hold down when it snaps and drag to the corresponding Thigh's shoe bone. You'll have to hold Ctrl for during the whole time for it to snap accurately. If done right, it'll look like this:

![leg_snap_measure](https://github.com/user-attachments/assets/29acd71b-5234-4c89-9cfb-1295b8ea3fbe)

Copy this value into this equation, over n:
`(n*0.25)/1.55997`
Now paste this equation with your value over n into the second bone in the armature, scale bone. Completely override it. Blender automatically does the math when you paste the equation, so don't worry about that process. This is where the corrective scale comes in. I've included a corrective scale bone with Mario. He doesn't originally have one, though I thought it'd be simple for people to already have the bone created. (especially because it doesn't affect base game Mario) Now override it with the equation
`0.25 / ((n*0.25)/1.55997)`
Once again with your number plugged in over n.If you are doing this with a character shorter than Mario, you'll find that in the ledge grab animation he's above the edge. Taller characters are below the edge. Without custom animations you can't really accommodate for this, but I'd suggest not having a corrective scale if the character is just a little smaller than Mario.

# Manual File Edits
Before anything, make sure this settings is checked (only included in Fast64 Gart):

<img width="158" height="121" alt="fix_reverts_coop" src="https://github.com/user-attachments/assets/5f67495a-1cdd-46f5-ba67-cb017f2049b3" />

Even after this, the new materials for the sideburn and emblem mess up reverts. Go in the model.inc.c and delete all lines of `gsDPSetRenderMode(G_RM_AA_ZB_OPA_DECAL, G_RM_AA_ZB_OPA_DECAL2),`
and then save the file. Next, go into the geo.inc.c and scroll to the very bottom. Add this line

<img width="592" height="127" alt="mirror_add_material" src="https://github.com/user-attachments/assets/4a16567a-b49e-4b67-897d-8862a5c32fc8" />

Note it won't always be under the name waluigi, it just so happens I exported under that name. just make sure to add a line that says `TRANSPARENT_DECAL` with the other commands.
