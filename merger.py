#!/usr/bin/env python3
import json
import yaml
import sys
from pathlib import Path
from typing import Any, Dict

def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    result = base.copy()

    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value

    return result

def load_config(path: str) -> Dict[str, Any]:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with open(p, 'r') as f:
        if p.suffix in ['.yaml', '.yml']:
            return yaml.safe_load(f) or {}
        elif p.suffix == '.json':
            return json.load(f)
        else:
            raise ValueError(f"Unsupported file format: {p.suffix}")

def save_config(data: Dict[str, Any], path: str, format: str = None):
    p = Path(path)

    if format is None:
        format = p.suffix[1:]

    with open(p, 'w') as f:
        if format in ['yaml', 'yml']:
            yaml.dump(data, f, default_flow_style=False, sort_keys=False)
        elif format == 'json':
            json.dump(data, f, indent=2)
        else:
            raise ValueError(f"Unsupported output format: {format}")

def main():
    if len(sys.argv) < 3:
        print("Usage: config-merger <base.yaml> <override.yaml> [output.yaml]")
        sys.exit(1)

    base_path = sys.argv[1]
    override_path = sys.argv[2]
    output_path = sys.argv[3] if len(sys.argv) > 3 else "merged.yaml"

    try:
        base = load_config(base_path)
        override = load_config(override_path)

        merged = deep_merge(base, override)

        save_config(merged, output_path)

        print(f"Successfully merged configs to {output_path}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
