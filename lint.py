#!/usr/bin/env python3
"""Linter for Strands puzzle source code.

Enforces:
1. Every source file lives in a layer directory under src/
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines
4. Uses Python's ast module for parsing
"""

import ast
import sys
from pathlib import Path


# Define layer dependencies (forward-only imports allowed)
LAYER_DEPENDENCIES = {
    "types": ["types"],
    "config": ["types", "config"],
    "utils": ["utils"],
    "providers": ["types", "config", "utils", "providers"],
    "repo": ["types", "config", "repo"],
    "service": ["types", "config", "repo", "providers", "service"],
    "runtime": ["types", "config", "repo", "service", "providers", "runtime"],
    "ui": ["types", "config", "service", "runtime", "providers", "ui"],
}

VALID_LAYERS = set(LAYER_DEPENDENCIES.keys())
ROOT = Path(__file__).parent
SRC_DIR = ROOT / "src"


def get_layer(filepath: Path) -> str | None:
    """Determine the layer directory for a given file path."""
    try:
        rel_path = filepath.relative_to(SRC_DIR)
        parts = rel_path.parts
        if parts:
            layer = parts[0]
            if layer in VALID_LAYERS:
                return layer
    except ValueError:
        pass
    return None


def check_file(filepath: Path) -> list[str]:
    """Check a single file for lint violations."""
    errors = []
    
    # Check line count
    try:
        content = filepath.read_text()
        lines = content.splitlines()
        if len(lines) > 300:
            errors.append(f"{filepath}: exceeds 300 lines ({len(lines)} lines)")
    except Exception as e:
        errors.append(f"{filepath}: error reading file: {e}")
        return errors
    
    # Parse AST to check imports
    try:
        tree = ast.parse(content, filename=str(filepath))
    except SyntaxError as e:
        errors.append(f"{filepath}:{e.lineno or 1}: syntax error: {e.msg}")
        return errors
    
    # Get the file's layer
    layer = get_layer(filepath)
    if layer is None:
        errors.append(f"{filepath}: file not in a valid layer directory")
        return errors
    
    allowed_imports = LAYER_DEPENDENCIES[layer]
    
    # Check all import statements
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                import_name = alias.name.split(".")[0]
                if import_name in VALID_LAYERS and import_name not in allowed_imports:
                    errors.append(
                        f"{filepath}:{node.lineno}: "
                        f"import from '{import_name}' not allowed from layer '{layer}'"
                    )
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                import_name = node.module.split(".")[0]
                if import_name in VALID_LAYERS and import_name not in allowed_imports:
                    errors.append(
                        f"{filepath}:{node.lineno}: "
                        f"import from '{import_name}' not allowed from layer '{layer}'"
                    )
    
    return errors


def main() -> int:
    """Run the linter on all source files."""
    all_errors = []
    
    # Find all Python files under src/
    for filepath in SRC_DIR.rglob("*.py"):
        # Skip __pycache__ directories
        if "__pycache__" in filepath.parts:
            continue
        
        errors = check_file(filepath)
        if errors:
            all_errors.extend(errors)
    
    # Report results
    if all_errors:
        print("Lint failed. Violations found:\n")
        for error in all_errors:
            print(f"  {error}")
        print(f"\n{len(all_errors)} violation(s) found.")
        return 1
    
    print("Lint passed. No violations found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
