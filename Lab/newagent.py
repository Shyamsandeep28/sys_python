#!/usr/bin/env python3
"""A local, agent-like machine performance analyzer powered by an open LLM.

This script behaves like a lightweight agent rather than a simple set of functions:
- it keeps memory of observations,
- it chooses tools to collect more information,
- it asks an open LLM to reason over those observations,
- it produces a final diagnosis and recommendations.

Requirements:
    pip install psutil
    ollama serve
    ollama pull llama3.1

You can override the model with environment variables:
    OLLAMA_MODEL=llama3.1:8b OLLAMA_BASE_URL=http://localhost:11434 python newagent.py
"""

from __future__ import annotations

import json
import os
import platform
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from urllib import request, error

try:
    import psutil
except ImportError as exc:  # pragma: no cover - handled at runtime
    raise SystemExit(
        "psutil is required. Install it with: pip install psutil"
    ) from exc


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")


@dataclass
class AgentMemory:
    observations: List[str] = field(default_factory=list)
    decisions: List[str] = field(default_factory=list)
    final_report: str = ""


class LLMClient:
    def __init__(self, base_url: str, model: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model

    def _post_json(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}/api/chat"
        data = json.dumps(payload).encode("utf-8")
        req = request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with request.urlopen(req, timeout=60) as resp:
                body = resp.read().decode("utf-8")
                return json.loads(body)
        except error.URLError as exc:
            raise RuntimeError(
                "Could not reach Ollama. Start it with 'ollama serve' and ensure the model is available."
            ) from exc

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        payload = {
            "model": self.model,
            "stream": False,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        response = self._post_json(payload)
        message = response.get("message", {})
        content = message.get("content", "")
        if not content:
            raise RuntimeError(f"No content returned from Ollama for model '{self.model}'.")
        return content.strip()


class MachineTools:
    def __init__(self) -> None:
        self.system = platform.system()

    def check_cpu(self) -> str:
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count(logical=True) or "unknown"
        load = None
        if hasattr(os, "getloadavg"):
            try:
                load = os.getloadavg()
            except OSError:
                load = None

        return (
            f"CPU: {cpu_percent}% used; logical cores: {cpu_count}; "
            f"load average: {load if load is not None else 'unavailable'}"
        )

    def check_memory(self) -> str:
        mem = psutil.virtual_memory()
        total_gb = mem.total / (1024 ** 3)
        used_gb = mem.used / (1024 ** 3)
        available_gb = mem.available / (1024 ** 3)
        return (
            f"Memory: {mem.percent}% used; total={total_gb:.2f} GB; "
            f"used={used_gb:.2f} GB; available={available_gb:.2f} GB"
        )

    def check_disk(self) -> str:
        disk = psutil.disk_usage("/")
        total_gb = disk.total / (1024 ** 3)
        used_gb = disk.used / (1024 ** 3)
        free_gb = disk.free / (1024 ** 3)
        return (
            f"Disk: {disk.percent}% used; total={total_gb:.2f} GB; "
            f"used={used_gb:.2f} GB; free={free_gb:.2f} GB"
        )

    def check_network(self) -> str:
        net = psutil.net_io_counters()
        return (
            f"Network: bytes sent={net.bytes_sent} bytes; "
            f"bytes received={net.bytes_recv} bytes"
        )

    def check_processes(self) -> str:
        procs = []
        for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
            try:
                info = proc.info
                procs.append(
                    {
                        "pid": info.get("pid"),
                        "name": info.get("name"),
                        "cpu_percent": info.get("cpu_percent", 0.0),
                        "memory_percent": info.get("memory_percent", 0.0),
                    }
                )
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        procs = sorted(procs, key=lambda p: p["cpu_percent"], reverse=True)[:5]
        if not procs:
            return "Processes: no process data available"

        lines = []
        for p in procs:
            lines.append(
                f"PID={p['pid']}, Name={p['name']}, CPU={p['cpu_percent']:.1f}%, "
                f"Memory={p['memory_percent']:.1f}%"
            )
        return "Processes:\n" + "\n".join(lines)

    def check_uptime(self) -> str:
        seconds = time.time() - psutil.boot_time()
        days = int(seconds // 86400)
        hours = int((seconds % 86400) // 3600)
        mins = int((seconds % 3600) // 60)
        return f"System uptime: {days}d {hours}h {mins}m"

    def tool_list(self) -> List[str]:
        return [
            "check_cpu",
            "check_memory",
            "check_disk",
            "check_network",
            "check_processes",
            "check_uptime",
        ]


class PerformanceAgent:
    def __init__(self, model: str = OLLAMA_MODEL, base_url: str = OLLAMA_BASE_URL) -> None:
        self.llm = LLMClient(base_url=base_url, model=model)
        self.tools = MachineTools()
        self.memory = AgentMemory()
        self.max_steps = 6

    def _record(self, message: str) -> None:
        self.memory.observations.append(message)

    def _call_tool(self, name: str) -> str:
        if not hasattr(self.tools, name):
            raise ValueError(f"Unknown tool: {name}")
        result = getattr(self.tools, name)()
        self._record(f"[{name}] {result}")
        return result

    def _decision_prompt(self, user_request: str) -> str:
        base = "\n".join(self.memory.observations) if self.memory.observations else "No observations yet."
        return f"""
You are a performance-analysis agent for a local machine.

Goal: {user_request}

System metrics observed so far:
{base}

Rules:
1. Use the most relevant tool(s) to gather missing facts.
2. Prefer resource metrics over speculation.
3. Do not invent facts.
4. If enough evidence exists, produce a final diagnosis with findings and remedies.
5. If more facts are needed, choose exactly one next tool from this list:
   check_cpu, check_memory, check_disk, check_network, check_processes, check_uptime
6. Return strict JSON only with two keys:
   - "decision": "call_tool" or "finalize"
   - "tool": tool name or null
   - "analysis": short diagnosis text or empty string
   - "recommendations": short list of recommendations or []
"""

    def _parse_llm_decision(self, text: str) -> Dict[str, Any]:
        text = text.strip()
        if text.startswith("```"):
            text = text.strip("`\n")
            if text.lower().startswith("json"):
                text = text[4:].strip()

        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            # Fallback for models that produce non-JSON explanations.
            return {
                "decision": "finalize",
                "tool": None,
                "analysis": text,
                "recommendations": [],
            }

        parsed.setdefault("decision", "finalize")
        parsed.setdefault("tool", None)
        parsed.setdefault("analysis", "")
        parsed.setdefault("recommendations", [])
        return parsed

    def _synthesize_summary(self, user_request: str) -> str:
        metrics = "\n".join(self.memory.observations)
        prompt = f"""
You are a senior systems analyst.

User request: {user_request}

Observed machine metrics:
{metrics}

Give a compact but useful report with:
1. Overall state of the machine
2. Top 3 findings
3. Likely root causes
4. Specific recommendations
5. Risk level (Low / Medium / High)

Answer as plain text, not JSON.
"""
        return self.llm.chat(
            system_prompt="You are a careful systems performance analyst. Base reports on machine metrics and avoid speculation.",
            user_prompt=prompt,
        )

    def run(self, user_request: str) -> str:
        required_initial_tools = ["check_cpu", "check_memory", "check_disk", "check_uptime"]
        for tool_name in required_initial_tools:
            self._call_tool(tool_name)

        for step in range(self.max_steps):
            decision = self._parse_llm_decision(
                self.llm.chat(
                    system_prompt="You are a structured decision maker for system analysis.",
                    user_prompt=self._decision_prompt(user_request),
                )
            )

            self.memory.decisions.append(json.dumps(decision, ensure_ascii=False))

            if decision.get("decision") == "call_tool":
                tool_name = decision.get("tool")
                if tool_name not in self.tools.tool_list():
                    break
                self._call_tool(tool_name)
                continue

            if decision.get("decision") == "finalize":
                analysis = decision.get("analysis") or "No additional diagnosis was produced."
                self.memory.final_report = analysis
                summary = self._synthesize_summary(user_request)
                return f"{summary}\n\nObserved metrics:\n" + "\n".join(self.memory.observations)

        final_summary = self._synthesize_summary(user_request)
        return f"{final_summary}\n\nObserved metrics:\n" + "\n".join(self.memory.observations)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Analyze local machine performance using an open LLM agent.")
    parser.add_argument(
        "--model",
        default=OLLAMA_MODEL,
        help="Open LLM model name, for example llama3.1 or mistral",
    )
    parser.add_argument(
        "--base-url",
        default=OLLAMA_BASE_URL,
        help="Ollama base URL, for example http://localhost:11434",
    )
    parser.add_argument(
        "--request",
        default="Analyze my machine performance and tell me if it is healthy or under stress.",
        help="User request for the agent",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=6,
        help="Maximum number of agent reasoning steps",
    )
    args = parser.parse_args()

    agent = PerformanceAgent(model=args.model, base_url=args.base_url)
    agent.max_steps = args.max_steps

    print("Starting performance analysis agent...")
    report = agent.run(args.request)
    print("\n=== MACHINE PERFORMANCE REPORT ===\n")
    print(report)


if __name__ == "__main__":
    main()
