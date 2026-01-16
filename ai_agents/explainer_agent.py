import os
from typing import Dict, List, Optional

from gtts import gTTS
from huggingface_hub import InferenceClient

from config.settings import settings
from config.prompts import prompts


class ExplainerAgent:
    """
    Generates:
    - Human readable explanations
    - Beginner friendly documentation
    - Optional voice (TTS) explanations
    """

    def __init__(self):
        self.client = InferenceClient(
            model=settings.REVIEWER_MODEL,
            token=settings.HF_TOKEN if settings.HF_TOKEN else None
        )

    # --------------------------------------------------
    # CODE EXPLANATION
    # --------------------------------------------------

    def explain_code(self, code: str, file_path: str, language: str = "en") -> str:
        print(f"💬 Explaining {file_path}...")

        try:
            safe_code = self._truncate_code(code)

            prompt = prompts.EXPLAINER_PROMPT.format(
                language=self._get_language_name(language),
                code=safe_code
            )

            result = self.client.text_generation(
                prompt,
                max_new_tokens=512,
                temperature=0.5,
                do_sample=True,
                return_full_text=False
            )

            return self._extract_text(result)

        except Exception as e:
            print(f"⚠️ AI explanation failed: {e}")
            return self._generate_basic_explanation(file_path)

    # --------------------------------------------------
    # PROJECT EXPLANATION
    # --------------------------------------------------

    def explain_project(self, project_data: dict, file_manager, output_dir: str) -> Dict:
        print("📚 Generating project explanation...")

        sections = []

        sections.append({
            "section": "Project Overview",
            "text": self._explain_overview(project_data)
        })

        sections.append({
            "section": "Folder Structure",
            "text": self._explain_structure()
        })

        frontend_src = os.path.join(project_data["project_path"], "frontend", "src")
        if file_manager.dir_exists(frontend_src):
            sections.append({
                "section": "Frontend Components",
                "text": self._explain_components(frontend_src, file_manager)
            })

        backend_path = os.path.join(project_data["project_path"], "backend")
        if file_manager.dir_exists(backend_path):
            sections.append({
                "section": "Backend APIs",
                "text": self._explain_apis(project_data)
            })

        sections.append({
            "section": "Database Models",
            "text": self._explain_models(project_data)
        })

        sections.append({
            "section": "How to Run",
            "text": self._explain_how_to_run()
        })

        full_text = "\n\n".join(
            f"{s['section']}:\n{s['text']}" for s in sections
        )

        # Save text explanation
        text_file = os.path.join(output_dir, "EXPLANATION.txt")
        file_manager.write_file(text_file, full_text)

        # Optional voice explanation
        audio_file = None
        if settings.ENABLE_TTS:
            audio_file = os.path.join(output_dir, "explanation.mp3")
            self.create_voice_explanation(full_text, audio_file)

        return {
            "text_file": text_file,
            "audio_file": audio_file,
            "sections": sections
        }

    # --------------------------------------------------
    # VOICE (TTS)
    # --------------------------------------------------

    def create_voice_explanation(self, text: str, output_file: str, language: str = "en") -> Optional[str]:
        try:
            print("🎙️ Creating voice explanation...")
            tts = gTTS(text=text, lang=language, slow=False)
            tts.save(output_file)
            print(f"✅ Voice explanation saved: {output_file}")
            return output_file
        except Exception as e:
            print(f"⚠️ Voice generation failed: {e}")
            return None

    # --------------------------------------------------
    # HELPERS
    # --------------------------------------------------

    def _truncate_code(self, code: str, max_chars: int = 1800) -> str:
        if len(code) <= max_chars:
            return code
        return code[:max_chars] + "\n/* code truncated */"

    def _extract_text(self, result) -> str:
        if isinstance(result, str):
            return result
        if isinstance(result, list) and result:
            return result[0].get("generated_text", "")
        if isinstance(result, dict):
            return result.get("generated_text", "")
        return ""

    def _get_language_name(self, lang_code: str) -> str:
        return {
            "en": "English",
            "te": "Telugu",
            "hi": "Hindi"
        }.get(lang_code, "English")

    # --------------------------------------------------
    # FALLBACK EXPLANATIONS
    # --------------------------------------------------

    def _generate_basic_explanation(self, file_path: str) -> str:
        name = os.path.basename(file_path).lower()

        if "component" in name or name.endswith(".jsx"):
            return "This file defines a React component responsible for rendering part of the UI."
        if "model" in name:
            return "This file defines a MongoDB schema using Mongoose."
        if "route" in name:
            return "This file defines API routes for the backend."
        if "controller" in name:
            return "This file contains business logic for handling API requests."

        return "This file is part of the application."

    # --------------------------------------------------
    # SECTION BUILDERS
    # --------------------------------------------------

    def _explain_overview(self, data: dict) -> str:
        return f"""
Project Name: {data.get('project_name', 'N/A')}

Description:
{data.get('description', 'N/A')}

Features:
{chr(10).join('- ' + f for f in data.get('features', []))}

Tech Stack:
- Frontend: {', '.join(data.get('tech_stack', {}).get('frontend', []))}
- Backend: {', '.join(data.get('tech_stack', {}).get('backend', []))}
- Database: {data.get('tech_stack', {}).get('database', 'MongoDB')}
""".strip()

    def _explain_structure(self) -> str:
        return """
Frontend:
- src/components → Reusable UI components
- src/pages → Route-level pages
- src/services → API calls
- src/utils → Helpers

Backend:
- controllers → Business logic
- models → Database schemas
- routes → API endpoints
- middleware → Auth & request processing
""".strip()

    def _explain_components(self, src_path: str, file_manager) -> str:
        components = file_manager.list_files(os.path.join(src_path, "components"), ".jsx")
        if not components:
            return "No frontend components detected."

        return "\n".join(f"- {os.path.basename(c)}: React component" for c in components[:5])

    def _explain_apis(self, data: dict) -> str:
        apis = data.get("api_endpoints", [])
        if not apis:
            return "API routes are defined using Express."

        return "\n".join(
            f"- {api['method']} {api['path']}" for api in apis
        )

    def _explain_models(self, data: dict) -> str:
        schema = data.get("database_schema", {})
        if not schema:
            return "MongoDB schemas define how data is stored."

        lines = []
        for model, fields in schema.items():
            lines.append(f"{model}:")
            for field in fields:
                lines.append(f"  - {field}")
        return "\n".join(lines)

    def _explain_how_to_run(self) -> str:
        return """
1) Install dependencies
   cd backend && npm install
   cd frontend && npm install

2) Configure environment variables
   Copy .env.example → .env

3) Start backend
   npm run dev

4) Start frontend
   npm run dev

5) Open browser
   http://127.0.0.1:3000
""".strip()
