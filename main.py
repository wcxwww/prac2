import json
import sys
import os
import urllib.request
import tempfile
import subprocess

MMDC_PATH = r"C:\Users\Пользователь\AppData\Roaming\npm\mmdc.cmd"

try:
    with open("config.json", "r", encoding="utf-8") as f:
        cfg = json.load(f)
except Exception as e:
    print("Ошибка чтения config.json:", e)
    sys.exit(1)


def get_str(name):
    v = cfg.get(name)
    if not isinstance(v, str) or not v.strip():
        print(f"Ошибка: '{name}' пустой или отсутствует")
        sys.exit(1)
    return v.strip()


package_name = get_str("package_name")
repo = get_str("repo")
repo_mode = get_str("repo_mode")
version = get_str("version")
output = get_str("output")

if not output.lower().endswith(".svg"):
    print("Ошибка: 'output' должен оканчиваться на .svg")
    sys.exit(1)


def read_cargo_toml(path):
    if path.startswith("http://") or path.startswith("https://"):
        try:
            with urllib.request.urlopen(path) as resp:
                return resp.read().decode("utf-8")
        except Exception as e:
            print("Ошибка загрузки Cargo.toml:", e)
            sys.exit(1)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print("Ошибка чтения Cargo.toml:", e)
        sys.exit(1)


cargo_text = read_cargo_toml(repo)


def parse_dependencies(text):
    deps = []
    lines = text.splitlines()
    in_deps = False
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            if line in ("[dependencies]", "[workspace.dependencies]", "[dev-dependencies]"):
                in_deps = True
            else:
                in_deps = False
            continue
        if in_deps and "=" in line:
            name = line.split("=", 1)[0].strip()
            if name:
                deps.append(name)
    return deps


def build_mermaid(root, deps_list):
    def clean(name):
        return name.replace("-", "_").replace(".", "_").replace("@", "_")

    root_id = clean(root)
    lines = ["graph TD"]
    for d in deps_list:
        dep_id = clean(d)
        lines.append(f"    {root_id} --> {dep_id}")
    return "\n".join(lines)


def render_mermaid(mermaid_str, svg_path):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mmd", mode="w", encoding="utf-8")
    tmp.write(mermaid_str)
    tmp_path = tmp.name
    tmp.close()
    try:
        result = subprocess.run([MMDC_PATH, "-i", tmp_path, "-o", svg_path])
        if result.returncode != 0:
            print("Ошибка: mermaid-cli завершился с ошибкой:", result.returncode)
            sys.exit(1)
    except Exception as e:
        print("Ошибка при запуске mmdc:", e)
        sys.exit(1)
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


deps = parse_dependencies(cargo_text)
root_node = f"{package_name}@{version}"
mermaid_text = build_mermaid(root_node, deps)

print("DEPS =", deps)
print("MERMAID GRAPH:")
print(mermaid_text)

render_mermaid(mermaid_text, output)
