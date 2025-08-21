import orjson
from typing import Any, List, Tuple
def load_json_text(path: str) -> str:
    with open(path, "rb") as f:
        return f.read().decode("utf-8", errors="ignore")
def parse_json(path: str) -> Any:
    with open(path, "rb") as f:
        return orjson.loads(f.read())
def _walk(obj: Any, path: str = "$") -> List[Tuple[str, Any]]:
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.extend(_walk(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.extend(_walk(v, f"{path}[{i}]"))
    else:
        out.append((path, obj))
    return out
def to_jsonpath_lines(obj: Any) -> List[str]:
    lines = []
    for p, v in _walk(obj):
        if isinstance(v, (dict, list)):
            continue
        lines.append(f"{p}: {repr(v)}")
    return lines
