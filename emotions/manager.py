import json
import os
import time
from typing import Dict, List, Optional

ONTOLOGY_FILE = "emotions/ontology.json"
INDEX_FILE = "emotions/indexes.json"


class EmotionOntology:
    """
    Онтология эмоций в виде дерева:
    {
      "version": 1,
      "root": {
        "Enthusiastic": {
          "description": "...",
          "children": {
            "Scientific Enthusiasm": {
              "description": "...",
              "children": {...}
            }
          }
        },
        ...
      }
    }

    Индексы:
    {
      "EMOTION_INDEX_BASE": {"Enthusiastic": 2, ...},
      "EMOTION_INDEX_SUB": {"Enthusiastic/Scientific Enthusiasm": 101, ...}
    }
    """

    def __init__(self,
                 ontology_path: str = ONTOLOGY_FILE,
                 index_path: str = INDEX_FILE):
        self.ontology_path = ontology_path
        self.index_path = index_path
        self.ontology = {"version": 1, "root": {}}
        self.indexes = {"EMOTION_INDEX_BASE": {}, "EMOTION_INDEX_SUB": {}}
        self._load()

    def _load(self):
        if os.path.exists(self.ontology_path):
            with open(self.ontology_path, "r", encoding="utf-8") as f:
                self.ontology = json.load(f)
        if os.path.exists(self.index_path):
            with open(self.index_path, "r", encoding="utf-8") as f:
                self.indexes = json.load(f)

    def _save(self):
        tmp_o = self.ontology_path + ".tmp"
        with open(tmp_o, "w", encoding="utf-8") as f:
            json.dump(self.ontology, f, ensure_ascii=False, indent=2)
        os.replace(tmp_o, self.ontology_path)

        tmp_i = self.index_path + ".tmp"
        with open(tmp_i, "w", encoding="utf-8") as f:
            json.dump(self.indexes, f, ensure_ascii=False, indent=2)
        os.replace(tmp_i, self.index_path)

    def ensure_base(self, base_emotions: List[str]):
        """Регистрирует базовые эмоции и индексы, если их нет."""
        changed = False
        for name in base_emotions:
            if name not in self.indexes["EMOTION_INDEX_BASE"]:
                next_idx = 0
                if self.indexes["EMOTION_INDEX_BASE"]:
                    next_idx = max(self.indexes["EMOTION_INDEX_BASE"].values()) + 1
                self.indexes["EMOTION_INDEX_BASE"][name] = next_idx
                if name not in self.ontology["root"]:
                    self.ontology["root"][name] = {"description": "", "children": {}}
                changed = True
        if changed:
            self._save()

    def ensure_sub_index(self, path: str) -> int:
        """Назначает стабильный индекс для пути подэмоции вида A/B/C."""
        if path not in self.indexes["EMOTION_INDEX_SUB"]:
            next_idx = 100
            if self.indexes["EMOTION_INDEX_SUB"]:
                next_idx = max(self.indexes["EMOTION_INDEX_SUB"].values()) + 1
            self.indexes["EMOTION_INDEX_SUB"][path] = next_idx
            self._save()
        return self.indexes["EMOTION_INDEX_SUB"][path]

    def has_path(self, path: List[str]) -> bool:
        node = self.ontology["root"]
        for p in path:
            if p not in node:
                return False
            node = node[p]["children"]
        return True

    def add_node(self, path: List[str], description: str = "") -> str:
        """
        Добавляет узел по пути (создавая промежуточные узлы при необходимости).
        Возвращает строковый путь A/B/C.
        """
        node = self.ontology["root"]
        for i, seg in enumerate(path):
            if seg not in node:
                node[seg] = {"description": "", "children": {}}
            if i == len(path) - 1 and description:
                node[seg]["description"] = description
            node = node[seg]["children"]
        full = "/".join(path)
        self.ensure_sub_index(full)
        self._save()
        return full

    def children(self, path: List[str]) -> List[str]:
        node = self.ontology["root"]
        for p in path:
            if p not in node:
                return []
            node = node[p]["children"]
        return list(node.keys())

    def all_leaf_paths(self) -> List[str]:
        res = []
        def dfs(node: Dict, path: List[str]):
            for name, meta in node.items():
                if meta["children"]:
                    dfs(meta["children"], path + [name])
                else:
                    res.append("/".join(path + [name]))
        dfs(self.ontology["root"], [])
        return res

    def random_frontier(self) -> List[str]:
        """
        Возвращает набор «фронтов расширения»: листовые пути и короткие пути (база/1 уровень),
        чтобы углублять и расширять.
        """
        leaves = self.all_leaf_paths()
        shortlist = []
        # базовые эмоции и их первые уровни — также кандидаты
        for base in self.ontology["root"].keys():
            shortlist.append(base)
            for c in self.children([base]):
                shortlist.append(base + "/" + c)
        # объединяем с листьями
        all_candidates = list(set(leaves + shortlist))
        return all_candidates

    def backup(self, suffix: str = None):
        t = suffix or time.strftime("%Y%m%d_%H%M%S")
        o_b = f"{self.ontology_path}.{t}.bak"
        i_b = f"{self.index_path}.{t}.bak"
        with open(o_b, "w", encoding="utf-8") as f:
            json.dump(self.ontology, f, ensure_ascii=False, indent=2)
        with open(i_b, "w", encoding="utf-8") as f:
            json.dump(self.indexes, f, ensure_ascii=False, indent=2)
