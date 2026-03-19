# Rename On Import (Cura Plugin)

Tired of importing a `.3mf` file only to see it show up in Cura as `Extrude (2)`, `Body1`, or `Component1`? 

**Rename On Import** is a lightweight, automatic plugin for UltiMaker Cura that instantly renames newly imported objects and their internal meshes to match the actual name of the file you dropped into the workspace.

## ✨ Features
* **Fully Automatic:** No buttons to click. Just drag, drop, and watch the name update.
* **3MF & STL Support:** Deeply traverses 3MF group containers to rename the actual printable meshes inside.
* **UI Auto-Refresh:** Forces Cura's Object List to instantly update its cached names so you don't have to click away and back again.
* **Snapshot Detection:** Intelligently detects exactly which items were just added to the build plate, bypassing Cura's internal metadata quirks.

## ⚙️ Compatibility
* **UltiMaker Cura:** 5.0 and higher (Specifically tested on Cura 5.11 / SDK 8.11).
* **OS:** Windows, macOS, Linux.

## 🚀 Installation

Currently, this plugin requires a quick manual installation.

1. **Find your Cura Configuration Folder:**
   Open Cura, go to the top menu, and select **Help -> Show Configuration Folder**.
   * *Windows:* `%APPDATA%\cura\<version>\`
   * *macOS:* `~/Library/Application Support/cura/<version>/`
   * *Linux:* `~/.local/share/cura/<version>/`

2. **Navigate to the Plugins folder:**
   Inside the configuration folder, open the `plugins` folder.

3. **Install the files:**
   Create a new folder named exactly `RenameOnImport`. Download the files from this repository and place them inside. 
   
   ⚠️ **Important:** Make sure your folder structure looks exactly like this (do not double-nest the folders!):
   ```text
   cura/<version>/plugins/RenameOnImport/RenameOnImport/
   ├── __init__.py
   ├── RenameOnImport.py
   └── plugin.json