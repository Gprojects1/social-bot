import asyncio
import json
import random
import time
from typing import List, Dict

from emotions.prompts import EMOTION_SPLIT_SYSTEM_PROMPT, emotion_split_user_prompt
from emotions.manager import EmotionOntology
# Используем ваш клиент LLM
from utils.gpt_client import gpt_request

# Базовые эмоции, которые должны быть в корне (ваш список)
EMOTIONS = [
    "Trusting", "Kind-hearted", "Enthusiastic", "Respectful", "Supportive",
    "Confident", "Responsible", "Bold", "Open", "Eager to learn",
    "Sincere", "Encouraging", "Vulnerable", "Praiseworthy", "Goal-oriented",
    "Inspiring", "Mocking", "Disrespectful", "Distrustful", "Confrontational",
    "Unkind", "Insecure", "Serious", "Amused", "Resilient", "Determined",
    "Loyal", "Competitive", "Humble", "Prideful", "Empathetic", "Indifferent",
    "Curious", "Defensive", "Cooperative", "Playful", "Cautious", "Friendly",
    "Grateful", "Indebted", "Dutiful", "Expectant", "Benevolent",
    "Slightly Superior", "Patient", "Suspicious", "Pragmatic", "Admiring",
    "Hesitant", "Unaware", "Neutral", "Inspired", "Flattered", "Surprised",
    "Protective", "Nurturing", "Dependent", "Secure", "Obedient", "Driven",
    "Focused"
]


class EmotionExpander:
    def __init__(self,
                 sleep_between_nodes: float = 2.0,
                 sleep_between_cycles: float = 10.0,
                 max_nodes_per_cycle: int = 5):
        self.ont = EmotionOntology()
        self.ont.ensure_base(EMOTIONS)
        self.sleep_between_nodes = sleep_between_nodes
        self.sleep_between_cycles = sleep_between_cycles
        self.max_nodes_per_cycle = max_nodes_per_cycle

    def _parse_llm_list(self, text: str) -> List[Dict]:
        text = text.strip()
        # Удаляем случайные код-блоки
        if text.startswith("```"):
            lines = []
            in_block = False
            for line in text.splitlines():
                if line.strip().startswith("```"):
                    in_block = not in_block
                    continue
                if in_block:
                    lines.append(line)
            text = "\n".join(lines).strip()

        # Ищем массив
        s = text.find("[")
        e = text.rfind("]")
        if s == -1 or e == -1 or e <= s:
            return []
        payload = text[s:e+1]
        try:
            data = json.loads(payload)
            if isinstance(data, list):
                # приводим к виду [{"name":..., "description":...}, ...]
                clean = []
                for item in data:
                    if not isinstance(item, dict):
                        continue
                    name = str(item.get("name", "")).strip()
                    desc = str(item.get("description", "")).strip()
                    if name:
                        clean.append({"name": name, "description": desc})
                return clean
        except json.JSONDecodeError:
            # Пытаемся поправить частные проблемы: лишние запятые
            payload2 = payload.replace(", ]", "]").replace(",]", "]").replace(", }", "}").replace(",}", "}")
            try:
                data = json.loads(payload2)
                if isinstance(data, list):
                    clean = []
                    for item in data:
                        if not isinstance(item, dict):
                            continue
                        name = str(item.get("name", "")).strip()
                        desc = str(item.get("description", "")).strip()
                        if name:
                            clean.append({"name": name, "description": desc})
                    return clean
            except Exception:
                return []
        return []

    async def expand_node_once(self, node_path: str):
        """
        Расширяет один узел: запрашивает 3–7 новых подузлов и добавляет те, которых ещё нет.
        """
        existing = node_path.split("/") if node_path else []
        # Получаем список уже существующих детей
        children = self.ont.children(existing) if node_path else list(self.ont.ontology["root"].keys())

        system_prompt = EMOTION_SPLIT_SYSTEM_PROMPT
        user_prompt = emotion_split_user_prompt(node_path or "ROOT", children)

        resp = await gpt_request(user_prompt, system_prompt)
        if not resp:
            return 0

        proposals = self._parse_llm_list(resp)
        if not proposals:
            return 0

        added = 0
        for item in proposals:
            name = item["name"]
            desc = item.get("description", "")
            # фильтрация явных дублей/плохих имён
            if any(ch.lower() == name.lower() for ch in children):
                continue
            # не допускаем кавычки/бэктики
            if any(sym in name for sym in ['"', "`"]):
                continue

            if node_path:
                full_path = (node_path + "/" + name).split("/")
            else:
                # корневой уровень — добавляем как базовый? Нет: базу фиксируем,
                # здесь расширяем только подузлы, поэтому если node_path пуст,
                # перескочим (или можно поддержать расширение корня при желании).
                continue

            if not self.ont.has_path(full_path):
                self.ont.add_node(full_path, desc)
                added += 1
                # Обновим локальный список детей, чтобы не генерить дубль в том же заходе
                children.append(name)
                # Небольшая задержка между добавлениями
                await asyncio.sleep(0.2)

        return added

    async def cycle_once(self):
        """
        Один цикл: выбираем узлы-кандидаты и пытаемся их расширить.
        """
        # Сохраняем бэкап раз в N циклов можно тоже
        candidates = self.ont.random_frontier()
        random.shuffle(candidates)

        processed = 0
        total_added = 0

        for node in candidates:
            if processed >= self.max_nodes_per_cycle:
                break
            added = await self.expand_node_once(node)
            processed += 1
            total_added += added
            await asyncio.sleep(self.sleep_between_nodes)
        return total_added

    async def run_forever(self):
        """
        Бесконечный процесс: расширяет онтологию, засыпает, повторяет.
        """
        print("🚀 EmotionExpander started. Press Ctrl+C to stop.")
        cycle_num = 0
        try:
            while True:
                cycle_num += 1
                t0 = time.time()
                added = await self.cycle_once()
                dt = time.time() - t0
                print(f"🔁 Cycle {cycle_num}: added={added}, took={dt:.1f}s, sleeping {self.sleep_between_cycles}s")
                await asyncio.sleep(self.sleep_between_cycles)
        except asyncio.CancelledError:
            print("🛑 Expander cancelled.")
        except KeyboardInterrupt:
            print("🛑 Expander stopped by user.")
        finally:
            self.ont.backup()
            print("💾 Ontology and indexes backed up.")


async def main():
    expander = EmotionExpander(
        sleep_between_nodes=1.5,
        sleep_between_cycles=8.0,
        max_nodes_per_cycle=6
    )
    await expander.run_forever()


if __name__ == "__main__":
    asyncio.run(main())
