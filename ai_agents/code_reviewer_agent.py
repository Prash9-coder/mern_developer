import re
import json
from typing import Dict, List

from huggingface_hub import InferenceClient

from config.settings import settings
from config.prompts import prompts


class CodeReviewer:
    """
    Performs:
    - Fast static analysis (always ON)
    - Optional AI-based deep review (feature-flagged)
    """

    ENABLE_AI_REVIEW = False  # 🔁 turn ON only if needed

    def __init__(self):
        self.client = InferenceClient(
            model=settings.REVIEWER_MODEL,
            token=settings.HF_TOKEN if settings.HF_TOKEN else None
        )

    # --------------------------------------------------
    # FILE REVIEW
    # --------------------------------------------------

    def review_file(self, file_path: str, code: str) -> Dict:
        print(f"👁️ Reviewing {file_path}...")

        static_issues = self._static_analysis(code, file_path)

        ai_review = None
        if self.ENABLE_AI_REVIEW:
            ai_review = self._ai_review(file_path, code)

        return {
            "file": file_path,
            "static_analysis": static_issues,
            "ai_review": ai_review,
            "score": self._calculate_score(static_issues)
        }

    # --------------------------------------------------
    # STATIC ANALYSIS
    # --------------------------------------------------

    def _static_analysis(self, code: str, file_path: str) -> Dict[str, List[str]]:
        issues = {
            "security": [],
            "performance": [],
            "best_practices": [],
            "bugs": []
        }

        # ---------------- SECURITY ----------------

        if re.search(r"\beval\s*\(", code):
            issues["security"].append("Use of eval() is dangerous")

        if re.search(r"(password|secret|token)\s*=\s*['\"]", code, re.IGNORECASE):
            issues["security"].append("Possible hardcoded secret")

        if "dangerouslySetInnerHTML" in code:
            issues["security"].append("Potential XSS risk: dangerouslySetInnerHTML")

        # ---------------- PERFORMANCE ----------------

        if file_path.endswith(".jsx"):
            if re.search(r"onClick=\{\s*\([^)]*\)\s*=>", code):
                issues["performance"].append(
                    "Inline arrow function in JSX may cause re-renders"
                )

        # ---------------- BEST PRACTICES ----------------

        if file_path.endswith((".js", ".jsx")):
            if "console.log(" in code:
                issues["best_practices"].append(
                    "console.log() should be removed or replaced with logger"
                )

            if re.search(r"\bvar\s+", code):
                issues["best_practices"].append("Avoid var, use let or const")

            # avoid matching ===
            if re.search(r"[^=]==[^=]", code):
                issues["best_practices"].append("Use === instead of ==")

        # ---------------- BUG DETECTION ----------------

        if "this.state" in code:
            if re.search(r"this\.state\.\w+\s*=", code):
                issues["bugs"].append("Direct mutation of state detected")

        return issues

    # --------------------------------------------------
    # AI REVIEW (OPTIONAL)
    # --------------------------------------------------

    def _ai_review(self, file_path: str, code: str) -> Dict:
        try:
            prompt = prompts.REVIEWER_PROMPT.format(
                file_path=file_path,
                code=code[:2000]
            )

            result = self.client.text_generation(
                prompt,
                max_new_tokens=512,
                temperature=0.2,
                do_sample=True,
                return_full_text=False
            )

            text = self._extract_text(result)

            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return {"raw_feedback": text}

        except Exception as e:
            return {"error": str(e)}

    # --------------------------------------------------
    # SCORING
    # --------------------------------------------------

    def _calculate_score(self, issues: Dict) -> int:
        score = 100

        score -= len(issues.get("security", [])) * 25
        score -= len(issues.get("bugs", [])) * 20
        score -= len(issues.get("performance", [])) * 10
        score -= len(issues.get("best_practices", [])) * 5

        return max(0, score)

    # --------------------------------------------------
    # PROJECT REVIEW
    # --------------------------------------------------

    def review_project(self, project_path: str, file_manager) -> Dict:
        print("📊 Reviewing entire project...")

        reviews = []
        total_score = 0

        code_files = file_manager.get_all_code_files(project_path)

        for file_path in code_files:
            try:
                code = file_manager.read_file(file_path)
                review = self.review_file(file_path, code)
                reviews.append(review)
                total_score += review["score"]
            except Exception as e:
                print(f"⚠️ Skipped {file_path}: {e}")

        file_count = len(reviews)
        avg_score = round(total_score / file_count, 2) if file_count else 0

        return {
            "overall_score": avg_score,
            "files_reviewed": file_count,
            "file_reviews": reviews,
            "summary": self._generate_summary(reviews)
        }

    # --------------------------------------------------
    # SUMMARY
    # --------------------------------------------------

    def _generate_summary(self, reviews: List[Dict]) -> Dict:
        summary = {
            "total_security_issues": 0,
            "total_performance_issues": 0,
            "total_best_practice_issues": 0,
            "total_bugs": 0,
            "critical_issues": []
        }

        for review in reviews:
            static = review.get("static_analysis", {})

            sec = static.get("security", [])
            perf = static.get("performance", [])
            best = static.get("best_practices", [])
            bugs = static.get("bugs", [])

            summary["total_security_issues"] += len(sec)
            summary["total_performance_issues"] += len(perf)
            summary["total_best_practice_issues"] += len(best)
            summary["total_bugs"] += len(bugs)

            summary["critical_issues"].extend(sec + bugs)

        return summary

    # --------------------------------------------------
    # HELPERS
    # --------------------------------------------------

    def _extract_text(self, result) -> str:
        if isinstance(result, str):
            return result
        if isinstance(result, list) and result:
            return result[0].get("generated_text", "")
        if isinstance(result, dict):
            return result.get("generated_text", "")
        return ""
