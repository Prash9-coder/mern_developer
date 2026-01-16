import os
import shutil
import json
from pathlib import Path
from typing import List, Optional


class FileManager:
    def __init__(self):
        # Track unique created files
        self.created_files = set()

    # --------------------------------------------------
    # DIRECTORY OPERATIONS
    # --------------------------------------------------

    def create_directory(self, path: str) -> bool:
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            print(f"📁 Created directory: {path}")
            return True
        except Exception as e:
            print(f"❌ Error creating directory {path}: {e}")
            return False

    def dir_exists(self, path: str) -> bool:
        return os.path.isdir(path)

    def delete_directory(self, path: str) -> bool:
        try:
            if os.path.isdir(path):
                shutil.rmtree(path)
                print(f"🗑️ Deleted directory: {path}")
                return True
            return False
        except Exception as e:
            print(f"❌ Error deleting directory {path}: {e}")
            return False

    # --------------------------------------------------
    # FILE OPERATIONS
    # --------------------------------------------------

    def create_file(self, path: str, content: str = "") -> bool:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)

            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            self.created_files.add(path)
            print(f"📄 Created file: {path}")
            return True
        except Exception as e:
            print(f"❌ Error creating file {path}: {e}")
            return False

    def write_file(self, path: str, content: str) -> bool:
        """Overwrite file safely"""
        return self.create_file(path, content)

    def append_to_file(self, path: str, content: str) -> bool:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)

            with open(path, "a", encoding="utf-8") as f:
                f.write(content)

            self.created_files.add(path)
            print(f"➕ Appended to file: {path}")
            return True
        except Exception as e:
            print(f"❌ Error appending to file {path}: {e}")
            return False

    def read_file(self, path: str, strict: bool = False) -> str:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            print(f"❌ Error reading file {path}: {e}")
            if strict:
                raise
            return ""

    def file_exists(self, path: str) -> bool:
        return os.path.isfile(path)

    def delete_file(self, path: str) -> bool:
        try:
            if os.path.isfile(path):
                os.remove(path)
                print(f"🗑️ Deleted file: {path}")
                return True
            return False
        except Exception as e:
            print(f"❌ Error deleting file {path}: {e}")
            return False

    def copy_file(self, src: str, dst: str) -> bool:
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            print(f"📋 Copied {src} → {dst}")
            return True
        except Exception as e:
            print(f"❌ Error copying file: {e}")
            return False

    # --------------------------------------------------
    # SEARCH / LISTING
    # --------------------------------------------------

    def list_files(self, path: str, extension: Optional[str] = None) -> List[str]:
        try:
            if not os.path.isdir(path):
                return []

            files = []
            for root, _, filenames in os.walk(path):
                if "node_modules" in root or "dist" in root or "build" in root:
                    continue

                for filename in filenames:
                    if extension is None or filename.endswith(extension):
                        files.append(os.path.join(root, filename))

            return files
        except Exception as e:
            print(f"❌ Error listing files in {path}: {e}")
            return []

    def get_all_code_files(self, project_path: str) -> List[str]:
        extensions = (".js", ".jsx", ".py", ".css", ".html", ".ts", ".tsx")
        files = []

        for root, _, filenames in os.walk(project_path):
            if "node_modules" in root or "dist" in root or "build" in root:
                continue

            for filename in filenames:
                if filename.endswith(extensions):
                    files.append(os.path.join(root, filename))

        return files

    # --------------------------------------------------
    # CONTENT MANIPULATION (AI NEEDS THIS)
    # --------------------------------------------------

    def replace_in_file(self, path: str, old: str, new: str) -> bool:
        try:
            content = self.read_file(path)
            if not content:
                return False

            updated = content.replace(old, new)
            self.write_file(path, updated)
            print(f"🔁 Replaced content in {path}")
            return True
        except Exception as e:
            print(f"❌ Error replacing content in {path}: {e}")
            return False

    def ensure_file(self, path: str, default_content: str = "") -> bool:
        if not self.file_exists(path):
            return self.create_file(path, default_content)
        return True

    # --------------------------------------------------
    # JSON HELPERS (CONFIG / STATE FILES)
    # --------------------------------------------------

    def read_json(self, path: str) -> dict:
        try:
            content = self.read_file(path, strict=True)
            return json.loads(content)
        except Exception:
            return {}

    def write_json(self, path: str, data: dict) -> bool:
        try:
            formatted = json.dumps(data, indent=2)
            return self.write_file(path, formatted)
        except Exception as e:
            print(f"❌ Error writing JSON {path}: {e}")
            return False

    # --------------------------------------------------
    # FOLDER STRUCTURE
    # --------------------------------------------------

    def create_folder_structure(self, base_path: str, structure: dict) -> bool:
        try:
            for folder, sub in structure.items():
                folder_path = os.path.join(base_path, folder)
                self.create_directory(folder_path)

                if isinstance(sub, dict) and sub:
                    self.create_folder_structure(folder_path, sub)

            return True
        except Exception as e:
            print(f"❌ Error creating folder structure: {e}")
            return False
