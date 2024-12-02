# Note Before Reading
We highly recommend messing around with our [Character Select Template](https://github.com/Squishy6094/character-select-coop/raw/main/char-select-template.zip) while first reading this doc to get a handle on everything here. DO NOT modify/add any content within the Character Select mod itself, please use the API and an individual mod when adding characters. If you're confused about anything from outside of the Character Select's Documentation, Please refer to [SM64CoopDX's Lua Doumentation](https://github.com/coop-deluxe/sm64coopdx/blob/main/docs/lua/lua.md).

# Functions
## character_add

`_G.charSelect.character_add()` - A function that Adds a Character to the Character Table, has 8 inputs:

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Name | string | Save Name will not contain Special Characters | `"Custom Model"` |
| Description | table/string | Table containing Strings (For manually managing lines) or a single String (Will automatically split into lines) | `{"Custom Description", "Custom Description"}` or `"Custom Description Custom Description"` |
| Credit | string |  | `"Custom Model Creator"` |
| Color | color/table/string/nil | Table containing variables `r`, `g`, and `b` or string containing hex values | `{r = 255, g = 150, b = 150}` or `"ff9696"` |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Forced Character | CharacterType | Character Type, Inputs can be `CT_MARIO`, `CT_LUIGI`, `CT_TOAD`, `CT_WALUIGI`, `CT_WARIO` | `CT_MARIO` |
| Life Icon | TextureInfo | Texture Information Received from `get_texture_info()` | `get_texture_info("armature_icon")` |
| Camera Scale | integer | Zooms the camera based on a multiplier (Default 1.0) | `1.2` |
| Offset | integer | Raises a character vertically (Defaults to 25 if forceChar is 25) | `20` |

**Full Example:**
```lua
_G.charSelect.character_add("Custom Model", {"Custom Model Description", "Custom Model Description"}, "Custom Model Creator", {r = 255, g = 200, b = 200}, E_MODEL_CUSTOM_MODEL, CT_MARIO, get_texture_info("custom-icon"))
```

Note that any of these fields can be left as `nil`, and Character Select will fill in the field for you.

## character_add_costume
`_G.charSelect.character_add_costume()` - A function that adds a costume to an Existing Character, all inputs mimic [`_G.charSelect.character_edit()`](#character_edit)

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Original Character Number | integer | The number/table position of the Character you want to add a costume to, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |
| Name | string | Save Name will not contain Special Characters | `"Custom Model"` |
| Description | table/string | Table containing Strings (For manually managing lines) or a single String (Will automatically split into lines) | `{"Custom Description", "Custom Description"}` or `"Custom Description Custom Description"` |
| Credit | string |  | `"Custom Model Creator"` |
| Color | color/table/string/nil | Table containing variables `r`, `g`, and `b` or string containing hex values | `{r = 255, g = 150, b = 150}` or `"ff9696"` | `{r = 255, g = 150, b = 150}` |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Forced Character | CharacterType | Character Type, Inputs can be `CT_MARIO`, `CT_LUIGI`, `CT_TOAD`, `CT_WALUIGI`, `CT_WARIO` | `CT_MARIO` |
| Life Icon | TextureInfo | Texture Information Received from `get_texture_info()` | `get_texture_info("armature_icon")` |
| Camera Scale | integer | Zooms the camera based on a multiplier (Default 1.0) | `1.2` |
| Offset | integer | Raises a character vertically | `20` |


## character_edit
`_G.charSelect.character_edit()` - A function that Edits an Existing Character, has 1 unique input, all other inputs mimic [`_G.charSelect.character_add()`](#character_add)

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Original Character Number | integer | The number/table position of the Character you want to edit, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |
| Name | string | Save Name will not contain Special Characters | `"Custom Model"` |
| Description | table/string | Table containing Strings (For manually managing lines) or a single String (Will automatically split into lines) | `{"Custom Description", "Custom Description"}` or `"Custom Description Custom Description"` |
| Credit | string |  | `"Custom Model Creator"` |
| Color | color/table/string/nil | Table containing variables `r`, `g`, and `b` or string containing hex values | `{r = 255, g = 150, b = 150}` or `"ff9696"` | `{r = 255, g = 150, b = 150}` |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Forced Character | CharacterType | Character Type, Inputs can be `CT_MARIO`, `CT_LUIGI`, `CT_TOAD`, `CT_WALUIGI`, `CT_WARIO` | `CT_MARIO` |
| Life Icon | TextureInfo | Texture Information Received from `get_texture_info()` | `get_texture_info("armature_icon")` |
| Camera Scale | integer | Zooms the camera based on a multiplier (Default 1.0) | `1.2` |
| Offset | integer | Raises a character vertically | `20` |


## character_edit_costume
`_G.charSelect.character_edit_costume()` - A function that Edits an Existing Costume, has 1 unique input, all other inputs mimic [`_G.charSelect.character_edit()`](#character_edit)

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Original Character Number | integer | The number/table position of the Character you want to edit the costume of, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | 
| Original Costume Number | integer | The number/table position of the Costume you want to edit, this can be found by making a variable equal `_G.charSelect.character_add_costume()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |
| Name | string | Save Name will not contain Special Characters | `"Custom Model"` |
| Description | table/string | Table containing Strings (For manually managing lines) or a single String (Will automatically split into lines) | `{"Custom Description", "Custom Description"}` or `"Custom Description Custom Description"` |
| Credit | string |  | `"Custom Model Creator"` |
| Color | color/table/string/nil | Table containing variables `r`, `g`, and `b` or string containing hex values | `{r = 255, g = 150, b = 150}` or `"ff9696"` | `{r = 255, g = 150, b = 150}` |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Forced Character | CharacterType | Character Type, Inputs can be `CT_MARIO`, `CT_LUIGI`, `CT_TOAD`, `CT_WALUIGI`, `CT_WARIO` | `CT_MARIO` |
| Life Icon | TextureInfo | Texture Information Received from `get_texture_info()` | `get_texture_info("armature_icon")` |
| Camera Scale | integer | Zooms the camera based on a multiplier (Default 1.0) | `1.2` |
| Offset | integer | Raises a character vertically | `20` |

## character_add_voice
`_G.charSelect.character_add_voice()` - A function that adds a voice to a character, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Sound Clip Table | table | A Table with your Character's Sound File Names (Table Shown Below) | `VOICETABLE_CHAR` |

Table Example:
```lua
local VOICETABLE_CHAR = {
    [CHAR_SOUND_ATTACKED] = 'NES-Hit.ogg',
    [CHAR_SOUND_DOH] = 'NES-Bump.ogg',
    [CHAR_SOUND_DROWNING] = 'NES-Die.ogg',
    [CHAR_SOUND_DYING] = 'NES-Die.ogg',
    [CHAR_SOUND_GROUND_POUND_WAH] = 'NES-Squish.ogg',
    [CHAR_SOUND_HAHA] = 'NES-1up.ogg',
    [CHAR_SOUND_HAHA_2] = 'NES-1up.ogg',
    [CHAR_SOUND_HERE_WE_GO] = 'NES-Flagpole.ogg',
    [CHAR_SOUND_HOOHOO] = 'NES-Jump.ogg',
    [CHAR_SOUND_MAMA_MIA] = 'NES-Warp.ogg',
    [CHAR_SOUND_OKEY_DOKEY] = 'NES-1up.ogg',
    [CHAR_SOUND_ON_FIRE] = 'NES-Enemy_Fire.ogg',
    [CHAR_SOUND_OOOF] = 'NES-Hit.ogg',
    [CHAR_SOUND_OOOF2] = 'NES-Hit.ogg',
    [CHAR_SOUND_PUNCH_HOO] = 'NES-Kick.ogg',
    [CHAR_SOUND_PUNCH_WAH] = 'NES-Thwomp.ogg',
    [CHAR_SOUND_PUNCH_YAH] = 'NES-Thwomp.ogg',
    [CHAR_SOUND_SO_LONGA_BOWSER] = 'NES-Bowser_Die.ogg',
    [CHAR_SOUND_TWIRL_BOUNCE] = 'NES-Item.ogg',
    [CHAR_SOUND_WAAAOOOW] = 'NES-Vine.ogg',
    [CHAR_SOUND_WAH2] = 'NES-Kick.ogg',
    [CHAR_SOUND_WHOA] = 'NES-Item.ogg',
    [CHAR_SOUND_YAHOO] = 'NES-Jump.ogg',
    [CHAR_SOUND_YAHOO_WAHA_YIPPEE] = 'NES-Jump.ogg',
    [CHAR_SOUND_YAH_WAH_HOO] = 'NES-Big_Jump.ogg',
    [CHAR_SOUND_YAWNING] = 'NES-Pause.ogg',
}
```
Refer to [SM64CoopDX's Character Sound Constants](https://github.com/coop-deluxe/sm64coopdx/blob/main/docs/lua/constants.md#enum-CharacterSound) for all replaceable sounds

**Required Code:**
For voice clips to work functionally, you require the following code in your script:
```lua
hook_event(HOOK_CHARACTER_SOUND, function (m, sound)
    if _G.charSelect.character_get_voice(m) == VOICETABLE_CHAR then return _G.charSelect.voice.sound(m, sound) end
end)
hook_event(HOOK_MARIO_UPDATE, function (m)
    if _G.charSelect.character_get_voice(m) == VOICETABLE_CHAR then return _G.charSelect.voice.snore(m) end
end)
```

Copy the `if` statements for each character with a voice

Example:
```lua
hook_event(HOOK_CHARACTER_SOUND, function (m, sound)
    if _G.charSelect.character_get_voice(m) == VOICETABLE_CHAR then return _G.charSelect.voice.sound(m, sound) end
    if _G.charSelect.character_get_voice(m) == VOICETABLE_UNLOCKABLE_CHAR then return _G.charSelect.voice.sound(m, sound) end
end)
hook_event(HOOK_MARIO_UPDATE, function (m)
    if _G.charSelect.character_get_voice(m) == VOICETABLE_CHAR then return _G.charSelect.voice.snore(m) end
    if _G.charSelect.character_get_voice(m) == VOICETABLE_UNLOCKABLE_CHAR then return _G.charSelect.voice.snore(m) end
end)
```

Examples of these can be found in the [Character Select Template](https://github.com/Squishy6094/character-select-coop/raw/main/char-select-template.zip
)
## character_add_caps
`_G.charSelect.character_add_caps()` - A function that adds caps to a character, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Cap Table | table | A Table with your Character's Cap Models (Table Shown Below) | `CAPTABLE_CHAR` |

Table Example:
```lua
local CAPTABLE_CHAR = {
    normal = smlua_model_util_get_id("custom_model_cap_normal_geo"),
    wing = smlua_model_util_get_id("custom_model_cap_wing_geo"),
    metal = smlua_model_util_get_id("custom_model_cap_metal_geo"),
    metalWing = smlua_model_util_get_id("custom_model_cap_wing_geo"),
}
```

## character_add_celebration_star
`_G.charSelect.character_add_celebration_star()` - A function that adds a celebration star model to a character, has 3 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Star Model | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Star Icon | TextureInfo | Texture Information Received from `get_texture_info()` | `get_texture_info("armature_icon")` |

## character_add_health_meter
`_G.charSelect.character_add_health_meter()` - A function that adds health meter textures to a character, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Character Number | integer | The number/table position of the Character you want to add a meter to, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | 
| Health Texture Table | table | A Table with your Character's Health Textures (Table Shown Below) | `HEALTH_METER_CHAR` |

```lua
local HEALTH_METER_CHAR= {
    label = {
        left = get_texture_info("hp-back-left"),
        right = get_texture_info("hp-back-right"),
    },
    pie = {
        [1] = get_texture_info("hp-pie-1"),
        [2] = get_texture_info("hp-pie-2"),
        [3] = get_texture_info("hp-pie-3"),
        [4] = get_texture_info("hp-pie-4"),
        [5] = get_texture_info("hp-pie-5"),
        [6] = get_texture_info("hp-pie-6"),
        [7] = get_texture_info("hp-pie-7"),
        [8] = get_texture_info("hp-pie-8"),
    }
}
```

This method is restricted to the default meter format, you can refer to the Disassembled sections in the image below for how to format your health meter ([Spriters Resource Page](https://www.spriters-resource.com/fullview/6841/))

<p align=center> <img src="https://www.spriters-resource.com/resources/sheets/7/6841.png?updated=1595395218" width="720"> </p>

Note: If a texture name is repeated across multiple mods then `get_texture_info` will pull the latest loaded, ensure you rename your textures to accommodate for your character

## character_add_palette_preset
`_G.charSelect.character_add_palette_preset()` - A function that adds a preset palette to a character, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Palette Table | table | A Table with your Character's Palette (Table Shown Below) | `PALETTE_CHAR` |

Table Example:
```lua
local PALETTE_CHAR = {
    [PANTS]  = {r = 0x00, g = 0x00, b = 0xff},
    [SHIRT]  = {r = 0xff, g = 0x00, b = 0x00},
    [GLOVES] = {r = 0xff, g = 0xff, b = 0xff},
    [SHOES]  = {r = 0x72, g = 0x1c, b = 0x0e},
    [HAIR]   = {r = 0x73, g = 0x06, b = 0x00},
    [SKIN]   = {r = 0xfe, g = 0xc1, b = 0x79},
    [CAP]    = {r = 0xff, g = 0x00, b = 0x00},
}
```

Strings can also be used rather than RGB tables

Example: `[PANTS]  = "0000ff",`

## character_add_animations
`_G.charSelect.character_add_animations()` - A function that replaces vanilla animations for a character, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Model Info | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` | `smlua_model_util_get_id("armature_geo")` |
| Animation Table | table | A Table with your Character's Animation Strings (Table Shown Below) | `ANIMTABLE_CHAR` |

Table Example:
```lua
local ANIMTABLE_CHAR = {
    [CHAR_ANIM_SLOW_LEDGE_GRAB] = "CHAR_ANIM_SLOW_LEDGE_GRAB",
    [CHAR_ANIM_FALL_OVER_BACKWARDS] = "CHAR_ANIM_FALL_OVER_BACKWARDS",
    [CHAR_ANIM_BACKWARD_AIR_KB] = "CHAR_ANIM_BACKWARD_AIR_KB",
    [CHAR_ANIM_DYING_ON_BACK] = "CHAR_ANIM_DYING_ON_BACK",
    [CHAR_ANIM_BACKFLIP] = "CHAR_ANIM_BACKFLIP",
    [CHAR_ANIM_CLIMB_UP_POLE] = "CHAR_ANIM_CLIMB_UP_POLE",
    [CHAR_ANIM_GRAB_POLE_SHORT] = "CHAR_ANIM_GRAB_POLE_SHORT",
    [CHAR_ANIM_GRAB_POLE_SWING_PART1] = "CHAR_ANIM_GRAB_POLE_SWING_PART1",
    [CHAR_ANIM_GRAB_POLE_SWING_PART2] = "CHAR_ANIM_GRAB_POLE_SWING_PART2",
    [CHAR_ANIM_HANDSTAND_IDLE] = "CHAR_ANIM_HANDSTAND_IDLE",
    [CHAR_ANIM_HANDSTAND_JUMP] = "CHAR_ANIM_HANDSTAND_JUMP",
    [CHAR_ANIM_START_HANDSTAND] = "CHAR_ANIM_START_HANDSTAND",
    [CHAR_ANIM_RETURN_FROM_HANDSTAND] = "CHAR_ANIM_RETURN_FROM_HANDSTAND",
    [CHAR_ANIM_IDLE_ON_POLE] = "CHAR_ANIM_IDLE_ON_POLE",
    [CHAR_ANIM_A_POSE] = "CHAR_ANIM_A_POSE",
    [CHAR_ANIM_SKID_ON_GROUND] = "CHAR_ANIM_SKID_ON_GROUND",
    [CHAR_ANIM_STOP_SKID] = "CHAR_ANIM_STOP_SKID",
    [CHAR_ANIM_CROUCH_FROM_FAST_LONGJUMP] = "CHAR_ANIM_CROUCH_FROM_FAST_LONGJUMP",
    [CHAR_ANIM_CROUCH_FROM_SLOW_LONGJUMP] = "CHAR_ANIM_CROUCH_FROM_SLOW_LONGJUMP",
    [CHAR_ANIM_FAST_LONGJUMP] = "CHAR_ANIM_FAST_LONGJUMP",
    [CHAR_ANIM_SLOW_LONGJUMP] = "CHAR_ANIM_SLOW_LONGJUMP",
    [CHAR_ANIM_AIRBORNE_ON_STOMACH] = "CHAR_ANIM_AIRBORNE_ON_STOMACH",
    [CHAR_ANIM_WALK_WITH_LIGHT_OBJ] = "CHAR_ANIM_WALK_WITH_LIGHT_OBJ",
    [CHAR_ANIM_RUN_WITH_LIGHT_OBJ] = "CHAR_ANIM_RUN_WITH_LIGHT_OBJ",
    [CHAR_ANIM_SLOW_WALK_WITH_LIGHT_OBJ] = "CHAR_ANIM_SLOW_WALK_WITH_LIGHT_OBJ",
    [CHAR_ANIM_SHIVERING_WARMING_HAND] = "CHAR_ANIM_SHIVERING_WARMING_HAND",
    [CHAR_ANIM_SHIVERING_RETURN_TO_IDLE] = "CHAR_ANIM_SHIVERING_RETURN_TO_IDLE",
    [CHAR_ANIM_SHIVERING] = "CHAR_ANIM_SHIVERING",
    [CHAR_ANIM_CLIMB_DOWN_LEDGE] = "CHAR_ANIM_CLIMB_DOWN_LEDGE",
    [CHAR_ANIM_CREDITS_WAVING] = "CHAR_ANIM_CREDITS_WAVING",
    [CHAR_ANIM_CREDITS_LOOK_UP] = "CHAR_ANIM_CREDITS_LOOK_UP",
    [CHAR_ANIM_CREDITS_RETURN_FROM_LOOK_UP] = "CHAR_ANIM_CREDITS_RETURN_FROM_LOOK_UP",
    [CHAR_ANIM_CREDITS_RAISE_HAND] = "CHAR_ANIM_CREDITS_RAISE_HAND",
    [CHAR_ANIM_CREDITS_LOWER_HAND] = "CHAR_ANIM_CREDITS_LOWER_HAND",
    [CHAR_ANIM_CREDITS_TAKE_OFF_CAP] = "CHAR_ANIM_CREDITS_TAKE_OFF_CAP",
    [CHAR_ANIM_CREDITS_START_WALK_LOOK_UP] = "CHAR_ANIM_CREDITS_START_WALK_LOOK_UP",
    [CHAR_ANIM_CREDITS_LOOK_BACK_THEN_RUN] = "CHAR_ANIM_CREDITS_LOOK_BACK_THEN_RUN",
    [CHAR_ANIM_FINAL_BOWSER_RAISE_HAND_SPIN] = "CHAR_ANIM_FINAL_BOWSER_RAISE_HAND_SPIN",
    [CHAR_ANIM_FINAL_BOWSER_WING_CAP_TAKE_OFF] = "CHAR_ANIM_FINAL_BOWSER_WING_CAP_TAKE_OFF",
    [CHAR_ANIM_CREDITS_PEACE_SIGN] = "CHAR_ANIM_CREDITS_PEACE_SIGN",
    [CHAR_ANIM_STAND_UP_FROM_LAVA_BOOST] = "CHAR_ANIM_STAND_UP_FROM_LAVA_BOOST",
    [CHAR_ANIM_FIRE_LAVA_BURN] = "CHAR_ANIM_FIRE_LAVA_BURN",
    [CHAR_ANIM_WING_CAP_FLY] = "CHAR_ANIM_WING_CAP_FLY",
    [CHAR_ANIM_HANG_ON_OWL] = "CHAR_ANIM_HANG_ON_OWL",
    [CHAR_ANIM_LAND_ON_STOMACH] = "CHAR_ANIM_LAND_ON_STOMACH",
    [CHAR_ANIM_AIR_FORWARD_KB] = "CHAR_ANIM_AIR_FORWARD_KB",
    [CHAR_ANIM_DYING_ON_STOMACH] = "CHAR_ANIM_DYING_ON_STOMACH",
    [CHAR_ANIM_SUFFOCATING] = "CHAR_ANIM_SUFFOCATING",
    [CHAR_ANIM_COUGHING] = "CHAR_ANIM_COUGHING",
    [CHAR_ANIM_THROW_CATCH_KEY] = "CHAR_ANIM_THROW_CATCH_KEY",
    [CHAR_ANIM_DYING_FALL_OVER] = "CHAR_ANIM_DYING_FALL_OVER",
    [CHAR_ANIM_IDLE_ON_LEDGE] = "CHAR_ANIM_IDLE_ON_LEDGE",
    [CHAR_ANIM_FAST_LEDGE_GRAB] = "CHAR_ANIM_FAST_LEDGE_GRAB",
    [CHAR_ANIM_HANG_ON_CEILING] = "CHAR_ANIM_HANG_ON_CEILING",
    [CHAR_ANIM_PUT_CAP_ON] = "CHAR_ANIM_PUT_CAP_ON",
    [CHAR_ANIM_TAKE_CAP_OFF_THEN_ON] = "CHAR_ANIM_TAKE_CAP_OFF_THEN_ON",
    [CHAR_ANIM_QUICKLY_PUT_CAP_ON] = "CHAR_ANIM_QUICKLY_PUT_CAP_ON",
    [CHAR_ANIM_HEAD_STUCK_IN_GROUND] = "CHAR_ANIM_HEAD_STUCK_IN_GROUND",
    [CHAR_ANIM_GROUND_POUND_LANDING] = "CHAR_ANIM_GROUND_POUND_LANDING",
    [CHAR_ANIM_TRIPLE_JUMP_GROUND_POUND] = "CHAR_ANIM_TRIPLE_JUMP_GROUND_POUND",
    [CHAR_ANIM_START_GROUND_POUND] = "CHAR_ANIM_START_GROUND_POUND",
    [CHAR_ANIM_GROUND_POUND] = "CHAR_ANIM_GROUND_POUND",
    [CHAR_ANIM_BOTTOM_STUCK_IN_GROUND] = "CHAR_ANIM_BOTTOM_STUCK_IN_GROUND",
    [CHAR_ANIM_IDLE_WITH_LIGHT_OBJ] = "CHAR_ANIM_IDLE_WITH_LIGHT_OBJ",
    [CHAR_ANIM_JUMP_LAND_WITH_LIGHT_OBJ] = "CHAR_ANIM_JUMP_LAND_WITH_LIGHT_OBJ",
    [CHAR_ANIM_JUMP_WITH_LIGHT_OBJ] = "CHAR_ANIM_JUMP_WITH_LIGHT_OBJ",
    [CHAR_ANIM_FALL_LAND_WITH_LIGHT_OBJ] = "CHAR_ANIM_FALL_LAND_WITH_LIGHT_OBJ",
    [CHAR_ANIM_FALL_WITH_LIGHT_OBJ] = "CHAR_ANIM_FALL_WITH_LIGHT_OBJ",
    [CHAR_ANIM_FALL_FROM_SLIDING_WITH_LIGHT_OBJ] = "CHAR_ANIM_FALL_FROM_SLIDING_WITH_LIGHT_OBJ",
    [CHAR_ANIM_SLIDING_ON_BOTTOM_WITH_LIGHT_OBJ] = "CHAR_ANIM_SLIDING_ON_BOTTOM_WITH_LIGHT_OBJ",
    [CHAR_ANIM_STAND_UP_FROM_SLIDING_WITH_LIGHT_OBJ] = "CHAR_ANIM_STAND_UP_FROM_SLIDING_WITH_LIGHT_OBJ",
    [CHAR_ANIM_RIDING_SHELL] = "CHAR_ANIM_RIDING_SHELL",
    [CHAR_ANIM_WALKING] = "CHAR_ANIM_WALKING",
    [CHAR_ANIM_FORWARD_FLIP] = "CHAR_ANIM_FORWARD_FLIP",
    [CHAR_ANIM_JUMP_RIDING_SHELL] = "CHAR_ANIM_JUMP_RIDING_SHELL",
    [CHAR_ANIM_LAND_FROM_DOUBLE_JUMP] = "CHAR_ANIM_LAND_FROM_DOUBLE_JUMP",
    [CHAR_ANIM_DOUBLE_JUMP_FALL] = "CHAR_ANIM_DOUBLE_JUMP_FALL",
    [CHAR_ANIM_SINGLE_JUMP] = "CHAR_ANIM_SINGLE_JUMP",
    [CHAR_ANIM_LAND_FROM_SINGLE_JUMP] = "CHAR_ANIM_LAND_FROM_SINGLE_JUMP",
    [CHAR_ANIM_AIR_KICK] = "CHAR_ANIM_AIR_KICK",
    [CHAR_ANIM_DOUBLE_JUMP_RISE] = "CHAR_ANIM_DOUBLE_JUMP_RISE",
    [CHAR_ANIM_START_FORWARD_SPINNING] = "CHAR_ANIM_START_FORWARD_SPINNING",
    [CHAR_ANIM_THROW_LIGHT_OBJECT] = "CHAR_ANIM_THROW_LIGHT_OBJECT",
    [CHAR_ANIM_FALL_FROM_SLIDE_KICK] = "CHAR_ANIM_FALL_FROM_SLIDE_KICK",
    [CHAR_ANIM_BEND_KNESS_RIDING_SHELL] = "CHAR_ANIM_BEND_KNESS_RIDING_SHELL",
    [CHAR_ANIM_LEGS_STUCK_IN_GROUND] = "CHAR_ANIM_LEGS_STUCK_IN_GROUND",
    [CHAR_ANIM_GENERAL_FALL] = "CHAR_ANIM_GENERAL_FALL",
    [CHAR_ANIM_GENERAL_LAND] = "CHAR_ANIM_GENERAL_LAND",
    [CHAR_ANIM_BEING_GRABBED] = "CHAR_ANIM_BEING_GRABBED",
    [CHAR_ANIM_GRAB_HEAVY_OBJECT] = "CHAR_ANIM_GRAB_HEAVY_OBJECT",
    [CHAR_ANIM_SLOW_LAND_FROM_DIVE] = "CHAR_ANIM_SLOW_LAND_FROM_DIVE",
    [CHAR_ANIM_FLY_FROM_CANNON] = "CHAR_ANIM_FLY_FROM_CANNON",
    [CHAR_ANIM_MOVE_ON_WIRE_NET_RIGHT] = "CHAR_ANIM_MOVE_ON_WIRE_NET_RIGHT",
    [CHAR_ANIM_MOVE_ON_WIRE_NET_LEFT] = "CHAR_ANIM_MOVE_ON_WIRE_NET_LEFT",
    [CHAR_ANIM_MISSING_CAP] = "CHAR_ANIM_MISSING_CAP",
    [CHAR_ANIM_PULL_DOOR_WALK_IN] = "CHAR_ANIM_PULL_DOOR_WALK_IN",
    [CHAR_ANIM_PUSH_DOOR_WALK_IN] = "CHAR_ANIM_PUSH_DOOR_WALK_IN",
    [CHAR_ANIM_UNLOCK_DOOR] = "CHAR_ANIM_UNLOCK_DOOR",
    [CHAR_ANIM_START_REACH_POCKET] = "CHAR_ANIM_START_REACH_POCKET",
    [CHAR_ANIM_REACH_POCKET] = "CHAR_ANIM_REACH_POCKET",
    [CHAR_ANIM_STOP_REACH_POCKET] = "CHAR_ANIM_STOP_REACH_POCKET",
    [CHAR_ANIM_GROUND_THROW] = "CHAR_ANIM_GROUND_THROW",
    [CHAR_ANIM_GROUND_KICK] = "CHAR_ANIM_GROUND_KICK",
    [CHAR_ANIM_FIRST_PUNCH] = "CHAR_ANIM_FIRST_PUNCH",
    [CHAR_ANIM_SECOND_PUNCH] = "CHAR_ANIM_SECOND_PUNCH",
    [CHAR_ANIM_FIRST_PUNCH_FAST] = "CHAR_ANIM_FIRST_PUNCH_FAST",
    [CHAR_ANIM_SECOND_PUNCH_FAST] = "CHAR_ANIM_SECOND_PUNCH_FAST",
    [CHAR_ANIM_PICK_UP_LIGHT_OBJ] = "CHAR_ANIM_PICK_UP_LIGHT_OBJ",
    [CHAR_ANIM_PUSHING] = "CHAR_ANIM_PUSHING",
    [CHAR_ANIM_START_RIDING_SHELL] = "CHAR_ANIM_START_RIDING_SHELL",
    [CHAR_ANIM_PLACE_LIGHT_OBJ] = "CHAR_ANIM_PLACE_LIGHT_OBJ",
    [CHAR_ANIM_FORWARD_SPINNING] = "CHAR_ANIM_FORWARD_SPINNING",
    [CHAR_ANIM_BACKWARD_SPINNING] = "CHAR_ANIM_BACKWARD_SPINNING",
    [CHAR_ANIM_BREAKDANCE] = "CHAR_ANIM_BREAKDANCE",
    [CHAR_ANIM_RUNNING] = "CHAR_ANIM_RUNNING",
    [CHAR_ANIM_RUNNING_UNUSED] = "CHAR_ANIM_RUNNING_UNUSED",
    [CHAR_ANIM_SOFT_BACK_KB] = "CHAR_ANIM_SOFT_BACK_KB",
    [CHAR_ANIM_SOFT_FRONT_KB] = "CHAR_ANIM_SOFT_FRONT_KB",
    [CHAR_ANIM_DYING_IN_QUICKSAND] = "CHAR_ANIM_DYING_IN_QUICKSAND",
    [CHAR_ANIM_IDLE_IN_QUICKSAND] = "CHAR_ANIM_IDLE_IN_QUICKSAND",
    [CHAR_ANIM_MOVE_IN_QUICKSAND] = "CHAR_ANIM_MOVE_IN_QUICKSAND",
    [CHAR_ANIM_ELECTROCUTION] = "CHAR_ANIM_ELECTROCUTION",
    [CHAR_ANIM_SHOCKED] = "CHAR_ANIM_SHOCKED",
    [CHAR_ANIM_BACKWARD_KB] = "CHAR_ANIM_BACKWARD_KB",
    [CHAR_ANIM_FORWARD_KB] = "CHAR_ANIM_FORWARD_KB",
    [CHAR_ANIM_IDLE_HEAVY_OBJ] = "CHAR_ANIM_IDLE_HEAVY_OBJ",
    [CHAR_ANIM_STAND_AGAINST_WALL] = "CHAR_ANIM_STAND_AGAINST_WALL",
    [CHAR_ANIM_SIDESTEP_LEFT] = "CHAR_ANIM_SIDESTEP_LEFT",
    [CHAR_ANIM_SIDESTEP_RIGHT] = "CHAR_ANIM_SIDESTEP_RIGHT",
    [CHAR_ANIM_START_SLEEP_IDLE] = "CHAR_ANIM_START_SLEEP_IDLE",
    [CHAR_ANIM_START_SLEEP_SCRATCH] = "CHAR_ANIM_START_SLEEP_SCRATCH",
    [CHAR_ANIM_START_SLEEP_YAWN] = "CHAR_ANIM_START_SLEEP_YAWN",
    [CHAR_ANIM_START_SLEEP_SITTING] = "CHAR_ANIM_START_SLEEP_SITTING",
    [CHAR_ANIM_SLEEP_IDLE] = "CHAR_ANIM_SLEEP_IDLE",
    [CHAR_ANIM_SLEEP_START_LYING] = "CHAR_ANIM_SLEEP_START_LYING",
    [CHAR_ANIM_SLEEP_LYING] = "CHAR_ANIM_SLEEP_LYING",
    [CHAR_ANIM_DIVE] = "CHAR_ANIM_DIVE",
    [CHAR_ANIM_SLIDE_DIVE] = "CHAR_ANIM_SLIDE_DIVE",
    [CHAR_ANIM_GROUND_BONK] = "CHAR_ANIM_GROUND_BONK",
    [CHAR_ANIM_STOP_SLIDE_LIGHT_OBJ] = "CHAR_ANIM_STOP_SLIDE_LIGHT_OBJ",
    [CHAR_ANIM_SLIDE_KICK] = "CHAR_ANIM_SLIDE_KICK",
    [CHAR_ANIM_CROUCH_FROM_SLIDE_KICK] = "CHAR_ANIM_CROUCH_FROM_SLIDE_KICK",
    [CHAR_ANIM_SLIDE_MOTIONLESS] = "CHAR_ANIM_SLIDE_MOTIONLESS",
    [CHAR_ANIM_STOP_SLIDE] = "CHAR_ANIM_STOP_SLIDE",
    [CHAR_ANIM_FALL_FROM_SLIDE] = "CHAR_ANIM_FALL_FROM_SLIDE",
    [CHAR_ANIM_SLIDE] = "CHAR_ANIM_SLIDE",
    [CHAR_ANIM_TIPTOE] = "CHAR_ANIM_TIPTOE",
    [CHAR_ANIM_TWIRL_LAND] = "CHAR_ANIM_TWIRL_LAND",
    [CHAR_ANIM_TWIRL] = "CHAR_ANIM_TWIRL",
    [CHAR_ANIM_START_TWIRL] = "CHAR_ANIM_START_TWIRL",
    [CHAR_ANIM_STOP_CROUCHING] = "CHAR_ANIM_STOP_CROUCHING",
    [CHAR_ANIM_START_CROUCHING] = "CHAR_ANIM_START_CROUCHING",
    [CHAR_ANIM_CROUCHING] = "CHAR_ANIM_CROUCHING",
    [CHAR_ANIM_CRAWLING] = "CHAR_ANIM_CRAWLING",
    [CHAR_ANIM_STOP_CRAWLING] = "CHAR_ANIM_STOP_CRAWLING",
    [CHAR_ANIM_START_CRAWLING] = "CHAR_ANIM_START_CRAWLING",
    [CHAR_ANIM_SUMMON_STAR] = "CHAR_ANIM_SUMMON_STAR",
    [CHAR_ANIM_RETURN_STAR_APPROACH_DOOR] = "CHAR_ANIM_RETURN_STAR_APPROACH_DOOR",
    [CHAR_ANIM_BACKWARDS_WATER_KB] = "CHAR_ANIM_BACKWARDS_WATER_KB",
    [CHAR_ANIM_SWIM_WITH_OBJ_PART1] = "CHAR_ANIM_SWIM_WITH_OBJ_PART1",
    [CHAR_ANIM_SWIM_WITH_OBJ_PART2] = "CHAR_ANIM_SWIM_WITH_OBJ_PART2",
    [CHAR_ANIM_FLUTTERKICK_WITH_OBJ] = "CHAR_ANIM_FLUTTERKICK_WITH_OBJ",
    [CHAR_ANIM_WATER_ACTION_END_WITH_OBJ] = "CHAR_ANIM_WATER_ACTION_END_WITH_OBJ",
    [CHAR_ANIM_STOP_GRAB_OBJ_WATER] = "CHAR_ANIM_STOP_GRAB_OBJ_WATER",
    [CHAR_ANIM_WATER_IDLE_WITH_OBJ] = "CHAR_ANIM_WATER_IDLE_WITH_OBJ",
    [CHAR_ANIM_DROWNING_PART1] = "CHAR_ANIM_DROWNING_PART1",
    [CHAR_ANIM_DROWNING_PART2] = "CHAR_ANIM_DROWNING_PART2",
    [CHAR_ANIM_WATER_DYING] = "CHAR_ANIM_WATER_DYING",
    [CHAR_ANIM_WATER_FORWARD_KB] = "CHAR_ANIM_WATER_FORWARD_KB",
    [CHAR_ANIM_FALL_FROM_WATER] = "CHAR_ANIM_FALL_FROM_WATER",
    [CHAR_ANIM_SWIM_PART1] = "CHAR_ANIM_SWIM_PART1",
    [CHAR_ANIM_SWIM_PART2] = "CHAR_ANIM_SWIM_PART2",
    [CHAR_ANIM_FLUTTERKICK] = "CHAR_ANIM_FLUTTERKICK",
    [CHAR_ANIM_WATER_ACTION_END] = "CHAR_ANIM_WATER_ACTION_END",
    [CHAR_ANIM_WATER_PICK_UP_OBJ] = "CHAR_ANIM_WATER_PICK_UP_OBJ",
    [CHAR_ANIM_WATER_GRAB_OBJ_PART2] = "CHAR_ANIM_WATER_GRAB_OBJ_PART2",
    [CHAR_ANIM_WATER_GRAB_OBJ_PART1] = "CHAR_ANIM_WATER_GRAB_OBJ_PART1",
    [CHAR_ANIM_WATER_THROW_OBJ] = "CHAR_ANIM_WATER_THROW_OBJ",
    [CHAR_ANIM_WATER_IDLE] = "CHAR_ANIM_WATER_IDLE",
    [CHAR_ANIM_WATER_STAR_DANCE] = "CHAR_ANIM_WATER_STAR_DANCE",
    [CHAR_ANIM_RETURN_FROM_WATER_STAR_DANCE] = "CHAR_ANIM_RETURN_FROM_WATER_STAR_DANCE",
    [CHAR_ANIM_GRAB_BOWSER] = "CHAR_ANIM_GRAB_BOWSER",
    [CHAR_ANIM_SWINGING_BOWSER] = "CHAR_ANIM_SWINGING_BOWSER",
    [CHAR_ANIM_RELEASE_BOWSER] = "CHAR_ANIM_RELEASE_BOWSER",
    [CHAR_ANIM_HOLDING_BOWSER] = "CHAR_ANIM_HOLDING_BOWSER",
    [CHAR_ANIM_HEAVY_THROW] = "CHAR_ANIM_HEAVY_THROW",
    [CHAR_ANIM_WALK_PANTING] = "CHAR_ANIM_WALK_PANTING",
    [CHAR_ANIM_WALK_WITH_HEAVY_OBJ] = "CHAR_ANIM_WALK_WITH_HEAVY_OBJ",
    [CHAR_ANIM_TURNING_PART1] = "CHAR_ANIM_TURNING_PART1",
    [CHAR_ANIM_TURNING_PART2] = "CHAR_ANIM_TURNING_PART2",
    [CHAR_ANIM_SLIDEFLIP_LAND] = "CHAR_ANIM_SLIDEFLIP_LAND",
    [CHAR_ANIM_SLIDEFLIP] = "CHAR_ANIM_SLIDEFLIP",
    [CHAR_ANIM_TRIPLE_JUMP_LAND] = "CHAR_ANIM_TRIPLE_JUMP_LAND",
    [CHAR_ANIM_TRIPLE_JUMP] = "CHAR_ANIM_TRIPLE_JUMP",
    [CHAR_ANIM_FIRST_PERSON] = "CHAR_ANIM_FIRST_PERSON",
    [CHAR_ANIM_IDLE_HEAD_LEFT] = "CHAR_ANIM_IDLE_HEAD_LEFT",
    [CHAR_ANIM_IDLE_HEAD_RIGHT] = "CHAR_ANIM_IDLE_HEAD_RIGHT",
    [CHAR_ANIM_IDLE_HEAD_CENTER] = "CHAR_ANIM_IDLE_HEAD_CENTER",
    [CHAR_ANIM_HANDSTAND_LEFT] = "CHAR_ANIM_HANDSTAND_LEFT",
    [CHAR_ANIM_HANDSTAND_RIGHT] = "CHAR_ANIM_HANDSTAND_RIGHT",
    [CHAR_ANIM_WAKE_FROM_SLEEP] = "CHAR_ANIM_WAKE_FROM_SLEEP",
    [CHAR_ANIM_WAKE_FROM_LYING] = "CHAR_ANIM_WAKE_FROM_LYING",
    [CHAR_ANIM_START_TIPTOE] = "CHAR_ANIM_START_TIPTOE",
    [CHAR_ANIM_SLIDEJUMP] = "CHAR_ANIM_SLIDEJUMP",
    [CHAR_ANIM_START_WALLKICK] = "CHAR_ANIM_START_WALLKICK",
    [CHAR_ANIM_STAR_DANCE] = "CHAR_ANIM_STAR_DANCE",
    [CHAR_ANIM_RETURN_FROM_STAR_DANCE] = "CHAR_ANIM_RETURN_FROM_STAR_DANCE",
    [CHAR_ANIM_FORWARD_SPINNING_FLIP] = "CHAR_ANIM_FORWARD_SPINNING_FLIP",
    [CHAR_ANIM_TRIPLE_JUMP_FLY] = "CHAR_ANIM_TRIPLE_JUMP_FLY",
}
```

## character_get_current_table
`_G.charSelect.character_get_current_table()` - A function that returns the Current Character's Table, can be used to get name, texture, etc.

Returns the following:
| Variable | Type | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| name | string | Save Name will not contain Special Characters | `"Custom Model"` |
| saveName | string | Internal Name used for Mod Storage | `"Custom Model"` |
| description | table/string | Table containing Strings | `{"Custom Description", "Custom Description"}`|
| credit | string |  | `"Custom Model Creator"` |
| color | table | Table containing variables `r`, `g`, and `b`. Colors use Decimal Format | `{r = 255, g = 150, b = 150}` |
| model | ModelExtendedId | Model Information Received from `smlua_model_util_get_id()` |  |
| forceChar | CharacterType | Character Type, Inputs can be `CT_MARIO`, `CT_LUIGI`, `CT_TOAD`, `CT_WALUIGI`, `CT_WARIO` | `CT_MARIO` |
| lifeIcon | TextureInfo/string | Texture Information Received from `get_texture_info()`, or a single letter. | `?` |
| starIcon | TextureInfo | Texture Information Received from `get_texture_info()` |  |
| camscale | integer | Zooms the camera based on a multiplier (Default 1.0) | `1.2` |

Usage Example: `_G.charSelect.character_get_current_table().name` or `currCharInfo = _G.charSelect.character_get_current_table()`

## character_get_current_number
`_G.charSelect.character_get_current_number()` - A function that returns the Current Character's Number (integer) in the Character Table

Note: To avoid confusion, the previous function name `character_get_current_number` was depreciated as it's functionality was unclear.

## character_set_current_number
`_G.charSelect.character_set_current_number()` - A function that sets the Current Character's Number (integer) from the Character Table, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Character Number | integer | The number/table position of the Character you want to set, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |

Note: Repetitive use of this function will disable scrolling in the Character Select Menu to reduce visual jank, ensure this function is only used for 1 frame if you do not wish to lock out scrolling

## character_get_number_from_string
`_G.charSelect.character_get_number_from_string()` - A function that returns the Current Character's Number (integer) in the Character Table based on the Input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Name | string | Character's Name you're Searching for | `"Custom Model"` |

## character_get_voice
`_G.charSelect.character_get_voice()` - Returns the current character's Voicetable, Primarily when hooking a character's voice

## character_get_life_icon
`_G.charSelect.character_get_life_icon()` - Returns a Character's Life Icon from the Local Index based on the Input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Local Index | integer | Local Index of the Player you want to get an Icon from | `1` |

## character_render_life_icon
`_G.charSelect.character_render_life_icon()` - A function that renders a life icon to the screen based on the input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Local Index | integer | Local Index of the Player you want to render the Icon of | `1` |
| x | integer | The x position of the icon on screen | `20` |
| y | integer | The y position of the icon on screen | `10` |
| scale | integer | The scale of the icon on screen | `2` |

## character_get_star_icon
`_G.charSelect.character_get_star_icon()` - Returns a Character's Star Icon from the Local Index based on the Input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Local Index | integer | Local Index of the Player you want to get a Star Icon from | `1` |

## character_render_star_icon
`_G.charSelect.character_render_star_icon()` - A function that renders a star icon to the screen based on the input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Local Index | integer | Local Index of the Player you want to render the Star Icon of | `1` |
| x | integer | The x position of the icon on screen | `40` |
| y | integer | The y position of the icon on screen | `20` |
| scale | integer | The scale of the icon on screen | `3` |

## character_set_locked
`_G.charSelect.character_set_locked()` - Sets if a specific character is playable

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Character Number | integer | The number/table position of the Character you want to lock, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |
| Unlock Condition | function/bool/nil | Sets the character back to playable, if true is returned | ```lua function () return true end ```
| Notify | bool/nil | Sets if Character Select should send a notification when the character is unlocked (Defaults to `true`) | `false` |

## header_set_texture
`_G.charSelect.header_set_texture()` - A function that sets the Header Texture for the Character Select Menu

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Header Texture | string | Texture of the Header you're using | `get_texture_info("char-select-text")` |

## version_get
`_G.charSelect.version_get()` - A function that returns the current version of the mod in string format

## version_get_full
`_G.charSelect.version_get_full()` - A function that returns the following in table format:

| Variable Name | Valid Input Types | Extra Info |
| ------------- | ------------ | ---------- |
| API | integer | Version of the API, if an overhaul of the API ever happens, this will change from `1`|
| Major Version | integer | Major Version of Character Select , this changes any time a major update is made |
| Minor Version | integer | Minor Version of Character Select , this changes any time a minor update is made |
| In-dev | boolean | Weather the current version is In Development, This will be false in any release of CS |

## is_menu_open
`_G.charSelect.is_menu_open()` - A function that returns either True or False if the Menu is Open or not.

## set_menu_open
`_G.charSelect.set_menu_open()` - A function that either opens or closes the menu, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Menu Open | boolean/nil | True/False weather you want the menu Open/Closed (nil will act as true) | `true` |

## is_options_open
`_G.charSelect.is_options_open()` - A function that returns either True or False if the Menu Options is Open or not.

## get_menu_color
`_G.charSelect.get_menu_color()` - A function that returns the current menu color in table form `{r, g, b}`

## add_option
`_G.charSelect.get_options_status()` - A function that adds an option to the In-Menu Options, has 6 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Name | string |  | `"Custom Toggle"` |
| Default Toggle | integer/nil | What number the toggle should default to (Toggles start at 0 (Off), Defaults to 0) | `1` |
| Max Toggle | integer/nil | What number should the toggle max out at (Defaults to 1) | `2` |
| Toggle Names | table/nil | Table containing name strings for each possible setting (Defaults to {"Off", "On"})| `{"Off", "Half On", "On"}` |
| Description  | table/nil | A table of strings similar to Characters | {"This toggle allows your", "character to feel everything."} |
| Save | boolean/nil | Sets if toggles save data automatically (Defaults to true) | `false` |

Returns the Option Position

## get_option
`_G.charSelect.get_option()` - A function that returns an options data

Inputs:
| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Table Number | integer | The option number you want to get | [Option Table Ref](#optiontableref) |

Returns the following:
| Variable | Type | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| name | string |  | `"Open Binds"` |
| toggle | integer | Current status of to option (alternatively can use `get_options_status`) | 1 |
| toggleSaveName | string | String for saving the toggle to mod storage | `"MenuInput"`|
| toggleDefault | integer | The default status of the toggle when first loading Character Select | `1` |
| toggleMax | integer | The maximum the option can toggle to before looping | `2` |
| toggleNames | table | A table of each toggle's name | `{"None", "Z (Pause Menu)", ommActive and "D-pad Down + R" or "D-pad Down"}` |
| description | table | A table of strings for each line of an option's description | `{"Sets a Bind to Open the Menu", "rather than using the command."}` |

## get_options_status
`_G.charSelect.get_options_status()` - A function that returns the status of an inputted value relative to the option table

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Table Number | integer | The option number you want to get | [Option Table Ref](#optiontableref) |

## set_options_status
`_G.charSelect.set_options_status()` - A function that sets the status of an inputted value, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Table Number | integer | The option number you want to set | [Option Table Ref](#optiontableref) |
| Toggle | integer | What number the toggle should be set to | `0` |

## credit_add
`_G.charSelect.credit_add()` - A function that adds credits to the credits table featured in the options, has 3 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Mod Name | string | The name of your Character Pack | `"Character Select Template"` |
| Credit To | string | The person you want to credit | `"Me"` |
| Credit For | string | What the person did for your pack | `"Codering"` |

## restrict_palettes
`_G.charSelect.restrict_palettes()` - A function that will restrict/unrestrict usage of Preset Palettes, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| restrict | bool/nil | If you want to restrict Preset Palettes, defaults to `true`| `true` |

## restrict_movesets
`_G.charSelect.restrict_movesets()` - A function that will restrict/unrestrict usage of Custom Movesets, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| restrict | bool/nil | If you want to restrict Custom Movesets, defaults to `true`| `true` |

## update_preset_palette
`_G.charSelect.update_preset_palette()` - A function that sets a network player's override palette to their respective Character Select Preset Palette, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Network Player | NetworkPlayer | The Network Player table of the player you want to update | `gNetworkPlayer[0]` |

## dialog_set_replace_name
`_G.charSelect.dialog_set_replace_name()` - A function that sets what Name to replace in dialog, has 1 input

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| name | string | Name to replace in dialog | `"Luigi"` |

# Variables/Tables
## charSelectExists
`_G.charSelectExists` - A variable checking if Character Select is active, which is useful for preventing script errors when the mod isn't on.

Example: `if not _G.charSelectExists then return end`

## voice
`_G.charSelect.voice` - Both `_G.charSelect.voice.sound()` and `_G.charSelect.voice.snore()` are used to hook sound functionalities into other mods, allowing Character Select to access sounds from Packs. Both functions have no real use case outside of doing this.

## controller
`_G.charSelect.controller` - Used to access controller inputs while the menu is open, functions similarly to `gMarioStates[0].controller`.

## optionTableRef
`_G.charSelect.optionTableRef` - Used to access option table positions

```
_G.charSelect.optionTableRef.openInputs = 1
_G.charSelect.optionTableRef.notification = 2
_G.charSelect.optionTableRef.menuColor = 3
_G.charSelect.optionTableRef.anims = 4
_G.charSelect.optionTableRef.inputLatency = 5
_G.charSelect.optionTableRef.localModels = 6
_G.charSelect.optionTableRef.debugInfo = 7
_G.charSelect.optionTableRef.resetSaveData = 8
```

## enablePlayerList
`_G.charSelect.enablePlayerList` - A variable that enables the playerlist and modlist, set it to `false` to disable them.

# Hooks

## hook_allow_menu_open
`_G.charSelect.hook_allow_menu_open()` - A function that allows you to hook a function to prevent the menu from opening.

Provide a function you'd like to hook as an argument.

Example:
```lua
luigiisdead = true
c = true
function allow_menu()
    if luigiisdead and c then
        return false
    end
end

_G.charSelect.hook_allow_menu_open(allow_menu)
```

## hook_render_in_menu
`_G.charSelect.hook_render_in_menu()` - A function that allows you to hook a function to render HUD elements behind transitions, has 2 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Function | function | A function that will be hooked to render inside the menu (Example Below) | `render_in_menu` |
| Render Behind Text | boolean/nil | Sets weather the function will render before text and borders | `true` |

Example:
```lua
function render_in_menu()
    djui_hud_set_resolution(RESOLUTION_N64)
    djui_hud_set_font(FONT_MENU)
    djui_hud_print_text("API Documentation", 10, 10, 1)
end

_G.charSelect.hook_render_in_menu(render_in_menu)
```

## character_hook_moveset
`_G.charSelect.character_hook_moveset()` - A function that allows you to hook a function to update a player when they're playing as a specific character, has 3 inputs

| Variable Name | Valid Input Types | Extra Info | Example |
| ------------- | ------------ | ---------- | ------- |
| Original Character Number | integer | The number/table position of the Character you want to edit, this can be found using `_G.charSelect.character_get_number_from_string()` or making a variable equal `_G.charSelect.character_add()` | `_G.charSelect.character_get_number_from_string("Custom Model")` |
| Event Hook | LuaHookedEventType/integer | The type of update method to use out of a list of supported hooks below | `HOOK_MARIO_UPDATE` |
| Function | function | A function that will be hooked to update when playing as a character | `rosalina_update` |

Supported Hooks:
```lua
HOOK_MARIO_UPDATE
HOOK_BEFORE_MARIO_UPDATE
HOOK_BEFORE_PHYS_STEP
HOOK_ALLOW_PVP_ATTACK
HOOK_ON_PVP_ATTACK
HOOK_ON_INTERACT
HOOK_ALLOW_INTERACT
HOOK_ON_SET_MARIO_ACTION
HOOK_BEFORE_SET_MARIO_ACTION
HOOK_ON_DEATH
HOOK_ON_HUD_RENDER
HOOK_ON_HUD_RENDER_BEHIND
```

Example:
```lua
function mario_update(m)
    m.vel.y = 10
end

_G.charSelect.character_hook_moveset(1, HOOK_MARIO_UPDATE, mario_update)
```

# Tips on API Usage
Helpful info for common and uncommon API use cases

## Localizing Assets
Before adding most information to a character, you'll want to localize its assets before adding the character. This ensures that the model will have been loaded on all clients and will properly sync between clients. This is especially important for Unlockable Characters

Example:
```lua
local E_MODEL_CUSTOM_MODEL = smlua_model_util_get_id("custom_model_geo")
local TEX_CUSTOM_ICON = get_texture_info("exclamation-icon")

if _G.charSelectExists then
    CT_CHAR = _G.charSelect.character_add(nil, nil, nil, nil, E_MODEL_CUSTOM_MODEL, nil, TEX_CUSTOM_ICON)
end
```

## Storing Character Table Positions
You can store a character's placement in the character table by storing `_G.charSelect.character_get_number_from_string()` to a local variable after adding the character instead of using the function every frame. (Characters will never change positions in the table once added)

Examples: `local myCharPlacement = _G.charSelect.character_get_number_from_string("Custom Model")` or `myCharPlacement = _G.charSelect.character_add(nil, nil, nil, nil, nil, nil)`

This can be used to easily edit your character when necessary.

Example: `_G.charSelect.character_edit(myCharPlacement, nil, nil, nil, nil, nil, nil)`

## Unlockable Characters
A character can be "unlockable" by setting a condition and then running [`_G.charSelect.character_add()`](/API-doc.md#_gcharselectcharacter_add) once.

Example:
```lua
local unlockedCharacter = false
local unlockableCharPlacement = 0

local function mario_update()
    if unlockedCharacter == true and unlockableCharPlacement == 0 then
        unlockableCharPlacement = _G.charSelect.character_add("Unlockable", nil, nil, nil, nil, nil, nil)
    end
end
```
This function doesn't loop due to the `unlockableCharPlacement` being set, thus only running once. (Character locations will never be under `2`)

## Muted Character Voice
A character can have a muted voice by having their input table be `nil`, This can be hooked as usual causing no voice lines to play

Example: `VOICETABLE_CHAR = {nil}`