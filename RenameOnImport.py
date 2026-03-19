from UM.Extension import Extension
from UM.Application import Application
from UM.Logger import Logger
from UM.Scene.Iterator.DepthFirstIterator import DepthFirstIterator
from UM.Scene.Selection import Selection
import os

# Robust import to handle different Qt versions across Cura releases
try:
    from PyQt6.QtCore import QTimer
except ImportError:
    from PyQt5.QtCore import QTimer

class RenameOnImport(Extension):
    """
    Cura Extension that automatically renames imported 3MF/STL files
    to match their original filename, updating both the internal scene nodes
    and the Cura UI Object List.
    """
    def __init__(self):
        super().__init__()
        
        # Listen for the high-level file load signal
        Application.getInstance().fileLoaded.connect(self._onFileLoaded)
        
        # Persistent timer to allow Cura time to fully generate scene nodes
        self._timer = QTimer()
        self._timer.setSingleShot(True)
        self._timer.setInterval(1500) # 1.5 seconds delay
        self._timer.timeout.connect(self._execute_rename)
        
        self._current_file_path = ""
        self._nodes_before_import = set()
        
        Logger.log("i", "[RenameOnImport] Plugin initialized.")

    def _onFileLoaded(self, file_path):
        """Triggered when a file is loaded or dropped into the Cura workspace."""
        if not file_path:
            return
            
        self._current_file_path = file_path
        
        # Snapshot the scene before the new nodes are fully unpacked and placed
        scene = Application.getInstance().getController().getScene()
        self._nodes_before_import = set(scene.getRoot().getChildren())
        
        Logger.log("i", f"[RenameOnImport] File loaded: {file_path}. Starting 1.5s delay.")
        self._timer.start()

    def _execute_rename(self):
        """Compares the scene snapshot and renames newly added nodes."""
        base_name = os.path.basename(self._current_file_path)
        file_name_no_ext = os.path.splitext(base_name)[0]
        
        try:
            scene = Application.getInstance().getController().getScene()
            current_nodes = set(scene.getRoot().getChildren())
            
            # Isolate newly added nodes by comparing with the pre-import snapshot
            new_nodes = current_nodes - self._nodes_before_import
            
            if not new_nodes:
                Logger.log("w", "[RenameOnImport] No new nodes found. Import delay might be too short.")
                return

            for node in new_nodes:
                Logger.log("i", f"[RenameOnImport] Renaming '{node.getName()}' to '{file_name_no_ext}'")
                
                # 1. Rename the primary container node
                node.setName(file_name_no_ext)
                
                # 2. Rename all internal printable meshes (bypassing generic CAD names)
                for child in DepthFirstIterator(node):
                    if hasattr(child, "getMeshData") and child.getMeshData():
                        child.setName(file_name_no_ext)
                    elif child.getName() and child.getName() != file_name_no_ext:
                        child.setName(file_name_no_ext)
                
                # 3. Force a UI refresh in the Object List
                # Deselecting and reselecting updates the frontend name cache
                if Selection.isSelected(node):
                    Selection.remove(node)
                    Selection.add(node)
                else:
                    Selection.add(node) 
                
            Logger.log("i", "[RenameOnImport] Rename sequence complete.")
                            
        except Exception as e:
            Logger.log("e", f"[RenameOnImport] Error during rename: {str(e)}")

    def _onMenuAction(self):
        """Required by Extension base class, but unused for this automatic plugin."""
        pass