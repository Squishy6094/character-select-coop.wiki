import re
import os

def parse_lua_file(lua_file_path):
    """
    Parses a Lua file to extract functions and their annotations from the _G.charSelect table.
    """
    print(f"Debug: Starting to parse Lua file: {lua_file_path}")

    if not os.path.exists(lua_file_path):
        print(f"Error: File {lua_file_path} does not exist.")
        return None

    with open(lua_file_path, 'r') as lua_file:
        lua_content = lua_file.read()

    print("Debug: Successfully read Lua file content.")

    # Remove comments from the Lua content to avoid false positives
    lua_content_no_comments = re.sub(r"--.*", "", lua_content)  # Remove single-line comments
    lua_content_no_comments = re.sub(r"--\[\[.*?\]\]", "", lua_content_no_comments, flags=re.DOTALL)  # Remove multi-line comments

    print("Debug: Removed comments from Lua content.")

    # Regex to find functions in _G.charSelect
    function_pattern = re.compile(r"function\s+(\w+)")
    functions = function_pattern.findall(lua_content_no_comments)
    print(f"Debug: Found functions: {functions}")

    # Regex to find annotations
    param_pattern = re.compile(r"---@param\s+(.+)")
    return_pattern = re.compile(r"---@return\s+(.+)")
    description_pattern = re.compile(r"---@description\s+(.+)")
    ignore_pattern = re.compile(r"---@ignore\s+(.+)")
    note_pattern = re.compile(r"---@note\s+(.+)")

    documentation = []

    for func in functions:
        print(f"Debug: Processing function: {func}")
        # Find the function block
        func_start = lua_content.find(f"function {func}")
        if func_start == -1:
            # Check for table assignment format: _G.charSelect = {function = local_function}
            table_pattern = re.compile(r"_G\.charSelect\s*=\s*{[^}]*\b" + re.escape(func) + r"\b[^}]*}")
            table_match = table_pattern.search(lua_content)
            if not table_match:
                print(f"Warning: Function {func} not found in _G.charSelect table.")
            if table_match:
                func_start = table_match.start()
            else:
                continue

        func_end = lua_content.find("end", func_start) + 3
        func_block = lua_content[func_start:func_end]
        print(f"Debug: Function block for {func}:\n{func_block}")

        # Extract annotations ABOVE the function definition, stopping at an empty line
        annotation_lines = []
        current_line_start = func_start

        while True:
            current_line_start = lua_content.rfind("\n", 0, current_line_start)
            if current_line_start == -1:
                break  # Reached the start of the file
            line = lua_content[current_line_start:func_start].strip()
            if line == "":
                break  # Stop at the first empty line
            annotation_lines.insert(0, line)
            func_start = current_line_start

        annotation_block = "\n".join(annotation_lines)
        print(f"Debug: Annotation block for {func}:\n{annotation_block}")

        # Check for ignore annotation
        if ignore_pattern.search(annotation_block):
            print(f"Debug: Function {func} is marked to be ignored. Skipping documentation.")
            continue

        params = param_pattern.findall(annotation_block)
        returns = return_pattern.findall(annotation_block)
        description = description_pattern.findall(annotation_block)
        note = note_pattern.findall(annotation_block)

        # Build documentation entry
        doc_entry = {
            "function": func,
            "params": params,
            "returns": returns,
            "description": description[0] if description else "No description provided.",
            "note": note,
        }
        documentation.append(doc_entry)

    print(f"Debug: Completed parsing. Documentation: {documentation}")
    return documentation

def func_to_link(text, functions):
    """
    Converts mentions of Lua functions in the text into markdown links.
    """
    print("Debug: Converting function mentions to markdown links.")
    for func in functions:
        # Replace function mentions with markdown links
        pattern = r"\b" + re.escape(func["function"]) + r"\b"
        replacement = f"[`{func['function']}()`](#{func['function']})"
        text = re.sub(pattern, replacement, text)
    print("Debug: Conversion completed.")
    return text

def write_readme(documentation, output_file_path):
    """
    Writes the extracted documentation to a README file.
    """
    print(f"Debug: Writing documentation to {output_file_path}")

    with open(output_file_path, 'w') as readme_file:
        readme_file.write("# Note Before Reading\n")
        readme_file.write("We highly recommend messing around with our [Character Select Template](https://github.com/Squishy6094/character-select-coop/raw/main/char-select-template.zip) while first reading this doc to get a handle on everything here. DO NOT modify/add any content within the Character Select mod itself, please use the API and an individual mod when adding characters. If you're confused about anything from outside of the Character Select's Documentation, Please refer to [SM64CoopDX's Lua Documentation](https://github.com/coop-deluxe/sm64coopdx/blob/main/docs/lua/lua.md).\n\n")

        for entry in documentation:
            print(f"Debug: Writing documentation for function: {entry['function']}")
            readme_file.write(f"## {entry['function']}\n")
            readme_file.write(f"`charSelect.{entry['function']}` - " + func_to_link(entry['description'], documentation) + "\n\n")

            if entry['params']:
                readme_file.write(f"| Variable | Input Types | Description/Examples |\n")
                readme_file.write(f"| ----- | ----- | ----- |\n")
                for param in entry['params']:
                    # Replace existing "|" with ", " and split at the first 3 spaces
                    param = param.replace("|", "/")
                    parts = param.split(" ", 2)
                    formatted_param = " | ".join(parts) if len(parts) > 3 else " | ".join(parts + [""] * (4 - len(parts)))
                    readme_file.write(f"| " + func_to_link(formatted_param, documentation) + "\n")

            readme_file.write("\n")
            if entry['returns']:
                for ret in entry['returns']:
                    # Split the return description using "--" as a delimiter
                    parts = ret.split("--", 1)
                    formatted_return = f"{parts[0].strip()} - {parts[1].strip()}" if len(parts) > 1 else parts[0].strip()
                    readme_file.write(f"**Returns**: {formatted_return}\n")
            if entry['note']:
                readme_file.write(f"**Notes**:\n")
                for note in entry['note']:
                    readme_file.write(f"> {func_to_link(note, documentation)}\n")
                readme_file.write("\n")

    print(f"Debug: Documentation successfully written to {output_file_path}")


if __name__ == "__main__":
    lua_file_path = "/home/squishy6094/.local/share/sm64coopdx/managed-mods/dev/character-select-coop-dev/o-api.lua"  # Replace with the path to your Lua file
    output_file_path = "/home/squishy6094/.local/share/sm64coopdx/managed-mods/dev/character-select-coop-dev/wiki/character-select-coop.wiki/API-Documentation.md"  # Replace with the desired output file path

    print("Debug: Starting script execution.")
    documentation = parse_lua_file(lua_file_path)
    if documentation:
        write_readme(documentation, output_file_path)
        print(f"Documentation written to {output_file_path}")
    else:
        print("No functions found in the Lua file.")
    print("Debug: Script execution completed.")