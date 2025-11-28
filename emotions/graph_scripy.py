import json
import sys
from collections import defaultdict
from pyvis.network import Network
from pathlib import Path


def load_indexes(json_path: str):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    base = data.get("EMOTION_INDEX_BASE", {})
    sub = data.get("EMOTION_INDEX_SUB", {})
    return base, sub


def path_parts(path: str):
    # "Secure/Financial Stability/Investment Confidence" -> ["Secure","Financial Stability","Investment Confidence"]
    return [p.strip() for p in path.split("/") if p.strip()]


def ensure_nodes_for_path(parts, add_node):
    # Для пути ["A","B","C"] создать узлы A, A/B, A/B/C и ребра A->A/B, A/B->A/B/C
    full_nodes = []
    for i in range(len(parts)):
        node_id = "/".join(parts[: i + 1])
        full_nodes.append(node_id)
        add_node(node_id, depth=i)
        if i > 0:
            parent_id = "/".join(parts[:i])
            yield parent_id, node_id  # edge parent->child


def build_graph(base_index: dict, sub_index: dict, html_out: str = "emotions_graph.html"):
    net = Network(height="900px", width="100%", bgcolor="#ffffff", font_color="#222")
    net.set_options("""
    {
    "physics": {
        "enabled": true,
        "solver": "forceAtlas2Based",
        "stabilization": { "iterations": 200 },
        "forceAtlas2Based": {
        "gravitationalConstant": -30,
        "centralGravity": 0.01,
        "springLength": 120,
        "springConstant": 0.05
        }
    },
    "nodes": { "shape": "dot", "scaling": { "min": 6, "max": 28 } },
    "edges": { "color": { "color":"#95a5c6" }, "arrows": "to", "smooth": { "type": "dynamic" } },
    "interaction": { "hover": true, "navigationButtons": true, "multiselect": true }
    }
    """)


    # Цвета по глубине
    depth_colors = {
        0: "#5b8ff9",  # base
        1: "#5ad8a6",
        2: "#f6bd16",
        3: "#e8684a",
        4: "#6dc8ec",
        5: "#9270ca",
    }

    # Хранилище узлов и их степеней
    nodes_added = {}
    degree = defaultdict(int)

    def add_node(node_id: str, depth: int):
        if node_id in nodes_added:
            # Обновим depth, если теперь глубже (для цвета)
            nodes_added[node_id]["depth"] = min(nodes_added[node_id]["depth"], depth)
            return

        # label — последний сегмент пути
        label = node_id.split("/")[-1] if "/" in node_id else node_id
        color = depth_colors.get(depth, "#cccccc")
        size = 12  # потом подстроим по degree
        nodes_added[node_id] = {"label": label, "depth": depth, "color": color, "size": size}

    # 1) Добавим все базовые эмоции (глубина 0)
    for base_name in base_index.keys():
        add_node(base_name, depth=0)

    # 2) Построим дерево по подэмоциям
    edges = set()
    for sub_path in sub_index.keys():
        parts = path_parts(sub_path)
        for parent, child in ensure_nodes_for_path(parts, add_node):
            edge_id = (parent, child)
            if edge_id not in edges:
                edges.add(edge_id)

    # 3) Подсчёт степеней (degree)
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1

    # 4) Добавляем узлы в граф с размером от степени
    min_size, max_size = 8, 28
    max_deg = max(degree.values()) if degree else 1

    for node_id, meta in nodes_added.items():
        d = degree.get(node_id, 1)
        size = int(min_size + (max_size - min_size) * (d / max_deg))
        net.add_node(
            node_id,
            label=meta["label"],
            title=node_id,
            color=meta["color"],
            size=size
        )

    # 5) Добавляем рёбра
    for u, v in edges:
        net.add_edge(u, v)

    net.write_html(html_out, open_browser=False, notebook=False)
    print(html_out)

    print(f"Saved: {html_out}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python build_emotions_graph.py emotions_index.json [emotions_graph.html]")
        sys.exit(1)

    json_path = sys.argv[1]
    html_out = sys.argv[2] if len(sys.argv) >= 3 else "emotions_graph.html"

    if not Path(json_path).exists():
        print(f"File not found: {json_path}")
        sys.exit(1)

    base_index, sub_index = load_indexes(json_path)
    build_graph(base_index, sub_index, html_out)


if __name__ == "__main__":
    main()
