import re
from typing import List, Dict, Optional


class ErrorParser:
    """
    Parses raw errors from:
    - Terminal (Node, npm, Vite, Express)
    - Browser console
    - Runtime exceptions

    Converts them into structured error objects
    that AI agents can understand and fix.
    """

    # --------------------------------------------------
    # PUBLIC API
    # --------------------------------------------------

    def parse(
        self,
        raw_text: Optional[str] = None,
        browser_errors: Optional[List[dict]] = None,
        source: str = "terminal"
    ) -> List[Dict]:
        """
        Main entry point

        Returns list of structured errors:
        {
            type,
            message,
            file,
            line,
            stack,
            source,
            category,
            severity
        }
        """

        parsed_errors: List[Dict] = []

        if source == "browser" and browser_errors:
            for err in browser_errors:
                parsed = self._parse_browser_error(err)
                if parsed:
                    parsed_errors.append(parsed)

        if raw_text:
            parsed_errors.extend(self._parse_text_errors(raw_text, source))

        return parsed_errors

    # --------------------------------------------------
    # TERMINAL / TEXT ERRORS
    # --------------------------------------------------

    def _parse_text_errors(self, text: str, source: str) -> List[Dict]:
        errors = []

        lines = text.splitlines()
        block = "\n".join(lines)

        # --- Common error detectors ---
        detectors = [
            self._detect_module_not_found,
            self._detect_syntax_error,
            self._detect_reference_error,
            self._detect_type_error,
            self._detect_mongoose_error,
            self._detect_port_in_use,
            self._detect_env_error,
            self._detect_build_error,
        ]

        for detector in detectors:
            detected = detector(block, source)
            if detected:
                errors.append(detected)

        # Fallback: generic runtime error
        if not errors and "error" in block.lower():
            errors.append(self._generic_error(block, source))

        return errors

    # --------------------------------------------------
    # BROWSER ERRORS
    # --------------------------------------------------

    def _parse_browser_error(self, err: dict) -> Optional[Dict]:
        try:
            return {
                "type": "BrowserError",
                "message": err.get("message", ""),
                "file": err.get("source", ""),
                "line": err.get("line", None),
                "stack": err.get("stack", ""),
                "source": "browser",
                "category": "frontend",
                "severity": "high"
            }
        except Exception:
            return None

    # --------------------------------------------------
    # ERROR DETECTORS
    # --------------------------------------------------

    def _detect_module_not_found(self, text: str, source: str) -> Optional[Dict]:
        match = re.search(r"Cannot find module '(.+?)'", text)
        if match:
            return {
                "type": "ModuleNotFound",
                "message": f"Module not found: {match.group(1)}",
                "file": None,
                "line": None,
                "stack": text,
                "source": source,
                "category": "dependency",
                "severity": "high",
                "module": match.group(1)
            }
        return None

    def _detect_syntax_error(self, text: str, source: str) -> Optional[Dict]:
        if "SyntaxError" in text:
            return {
                "type": "SyntaxError",
                "message": self._extract_message(text),
                "file": self._extract_file(text),
                "line": self._extract_line(text),
                "stack": text,
                "source": source,
                "category": "code",
                "severity": "high"
            }
        return None

    def _detect_reference_error(self, text: str, source: str) -> Optional[Dict]:
        if "ReferenceError" in text:
            return {
                "type": "ReferenceError",
                "message": self._extract_message(text),
                "file": self._extract_file(text),
                "line": self._extract_line(text),
                "stack": text,
                "source": source,
                "category": "code",
                "severity": "high"
            }
        return None

    def _detect_type_error(self, text: str, source: str) -> Optional[Dict]:
        if "TypeError" in text:
            return {
                "type": "TypeError",
                "message": self._extract_message(text),
                "file": self._extract_file(text),
                "line": self._extract_line(text),
                "stack": text,
                "source": source,
                "category": "code",
                "severity": "high"
            }
        return None

    def _detect_mongoose_error(self, text: str, source: str) -> Optional[Dict]:
        if "Mongoose" in text or "MongoError" in text:
            return {
                "type": "DatabaseError",
                "message": self._extract_message(text),
                "file": None,
                "line": None,
                "stack": text,
                "source": source,
                "category": "database",
                "severity": "high"
            }
        return None

    def _detect_port_in_use(self, text: str, source: str) -> Optional[Dict]:
        if "EADDRINUSE" in text or "address already in use" in text.lower():
            return {
                "type": "PortInUse",
                "message": "Port already in use",
                "file": None,
                "line": None,
                "stack": text,
                "source": source,
                "category": "runtime",
                "severity": "medium"
            }
        return None

    def _detect_env_error(self, text: str, source: str) -> Optional[Dict]:
        if "process.env" in text or "undefined environment variable" in text.lower():
            return {
                "type": "EnvError",
                "message": "Environment variable missing or undefined",
                "file": self._extract_file(text),
                "line": None,
                "stack": text,
                "source": source,
                "category": "config",
                "severity": "medium"
            }
        return None

    def _detect_build_error(self, text: str, source: str) -> Optional[Dict]:
        if "Failed to compile" in text or "Build failed" in text:
            return {
                "type": "BuildError",
                "message": self._extract_message(text),
                "file": self._extract_file(text),
                "line": None,
                "stack": text,
                "source": source,
                "category": "build",
                "severity": "high"
            }
        return None

    # --------------------------------------------------
    # GENERIC FALLBACK
    # --------------------------------------------------

    def _generic_error(self, text: str, source: str) -> Dict:
        return {
            "type": "UnknownError",
            "message": self._extract_message(text),
            "file": self._extract_file(text),
            "line": self._extract_line(text),
            "stack": text,
            "source": source,
            "category": "unknown",
            "severity": "low"
        }

    # --------------------------------------------------
    # HELPERS
    # --------------------------------------------------

    def _extract_message(self, text: str) -> str:
        for line in text.splitlines():
            if "Error" in line:
                return line.strip()
        return text.splitlines()[0] if text else ""

    def _extract_file(self, text: str) -> Optional[str]:
        match = re.search(r"\((.*?):\d+:\d+\)", text)
        return match.group(1) if match else None

    def _extract_line(self, text: str) -> Optional[int]:
        match = re.search(r":(\d+):\d+", text)
        if match:
            try:
                return int(match.group(1))
            except ValueError:
                return None
        return None
