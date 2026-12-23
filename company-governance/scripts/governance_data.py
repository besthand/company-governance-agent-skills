"""Shared validation for trusted, immutable snapshots of canonical state."""
from datetime import datetime, timezone
from pathlib import Path
import yaml

ANNEX = {f"A.{group}.{i}" for group, size in enumerate((37, 8, 14, 34), 5)
         for i in range(1, size + 1)}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


class StrictLoader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        require(not self.check_event(yaml.AliasEvent), "YAML aliases not supported")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        data = {}
        for key, value in node.value:
            name = self.construct_object(key, deep=deep)
            require(isinstance(name, str) and name not in data, "duplicate/non-string YAML key")
            data[name] = self.construct_object(value, deep=deep)
        return data


def read(root, name):
    path = Path(root)
    require(not path.is_symlink(), "symlink root")
    for part in Path(name).parts:
        path /= part
        require(not path.is_symlink(), f"symlink: {name}")
    require(path.is_file(), f"missing {name}")
    content = path.read_text(encoding="utf-8")
    if path.suffix == ".md":
        lines = content.splitlines()
        require(lines and lines[0] == "---" and "---" in lines[1:], f"missing front matter: {name}")
        content = "\n".join(lines[1:lines.index("---", 1)])
    try:
        data = yaml.load(content, Loader=StrictLoader)
    except (yaml.YAMLError, ValueError, RecursionError) as exc:
        raise ValueError(f"invalid YAML: {name}") from exc
    require(isinstance(data, dict), f"expected mapping: {name}")
    return data


def field(row, key):
    value = row.get(key) if isinstance(row, dict) else None
    require(isinstance(value, str) and value.strip() == value and value
            and value.upper() not in {"TBD", "TO_BE_CONFIRMED", "RECORDED", "PENDING", "*"},
            f"missing/invalid {key}")
    return value


def index(rows, key="id", allow_empty=False):
    require(isinstance(rows, list) and (rows or allow_empty), f"expected list of {key}")
    result = {}
    for row in rows:
        ident = field(row, key)
        require(ident not in result, f"duplicate {key}: {ident}")
        result[ident] = row
    return result


def timestamp(row, key):
    value = row.get(key)
    if isinstance(value, str):
        value = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(isinstance(value, datetime) and value.tzinfo is not None, f"invalid {key}")
    return value.astimezone(timezone.utc)


def current(row, now):
    require(timestamp(row, "issued_at") <= now < timestamp(row, "expires_at"),
            "not yet valid or expired")


def approved(doc):
    meta = doc.get("document_control", {})
    require(meta.get("status") == "ACTIVE" and meta.get("approval_status") == "APPROVED",
            "document not ACTIVE/APPROVED")
    for key in ("id", "owner", "version", "approver", "approval_ref"):
        field(meta, key)
    return meta
