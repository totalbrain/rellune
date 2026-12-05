from __future__ import annotations

import hashlib
import json
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import Any, Iterator

from .models import ContentPart, Conversation, Message, Provenance


def _text(value: Any) -> str | None:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        pieces = [_text(item) for item in value]
        return "".join(piece for piece in pieces if piece is not None)
    if isinstance(value, dict):
        for key in ("text", "content", "parts", "value"):
            if key in value:
                result = _text(value[key])
                if result is not None:
                    return result
    return None


def _source_id(record: dict[str, Any]) -> str | None:
    for key in ("id", "conversation_id", "uuid", "message_id"):
        value = record.get(key)
        if value is not None:
            return str(value)
    return None


class Adapter(ABC):
    provider: str
    version = "0.1"

    @abstractmethod
    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[tuple[Conversation, Provenance]]:
        raise NotImplementedError

    def _provenance(self, run_id: str, fingerprint: str, source_record: str, warnings: list[str]) -> Provenance:
        return Provenance(self.provider, run_id, fingerprint, source_record, warnings, captured_at=datetime.now(timezone.utc).isoformat())

    @staticmethod
    def _parts(value: Any, warnings: list[str]) -> list[ContentPart]:
        if isinstance(value, str):
            return [ContentPart("text", value)]
        text = _text(value)
        if text is not None:
            if not isinstance(value, str):
                warnings.append("message content was normalized from a structured value")
            return [ContentPart("text", text, preservation={"original_type": type(value).__name__})]
        warnings.append("unsupported message content preserved as unknown")
        return [ContentPart("unknown", value, preservation={"reason": "unsupported-content"})]

    def _message(self, record: dict[str, Any], conversation_id: str, order: int, run_id: str, fingerprint: str, source_record: str) -> tuple[Message, Provenance]:
        warnings: list[str] = []
        raw_role = str(record.get("role") or record.get("author", {}).get("role") or "unknown")
        role = raw_role if raw_role in {"user", "assistant", "system", "tool"} else "unknown"
        if role == "unknown":
            warnings.append(f"unmapped message role preserved: {raw_role}")
        source_id = _source_id(record)
        message_id = hashlib.sha256(f"{conversation_id}|{source_id or order}|{raw_role}|{json.dumps(record, sort_keys=True, default=str)}".encode()).hexdigest()[:24]
        provenance = self._provenance(run_id, fingerprint, source_record, warnings)
        message = Message(message_id, conversation_id, role, order, self._parts(record.get("content", record.get("text")), warnings), source_id=source_id, created_at=record.get("create_time") or record.get("created_at"), updated_at=record.get("update_time") or record.get("updated_at"), parent_message_id=record.get("parent_id") or record.get("parent_message_id"), source_role=raw_role if role == "unknown" else None, extensions={"source": record} if warnings else {}, provenance_id=provenance.source_record)
        return message, provenance


class ChatGPTAdapter(Adapter):
    provider = "chatgpt"

    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[Conversation]:
        if not isinstance(document, list):
            raise ValueError("ChatGPT export must be a JSON array")
        for index, record in enumerate(document):
            if not isinstance(record, dict):
                continue
            source_id = _source_id(record)
            local_id = hashlib.sha256(f"chatgpt|{source_id or index}".encode()).hexdigest()[:24]
            warnings: list[str] = []
            provenance = self._provenance(run_id, fingerprint, f"conversations[{index}]", warnings)
            messages: list[Message] = []
            mapping = record.get("mapping")
            if isinstance(mapping, dict):
                def node_time(item: tuple[str, Any]) -> tuple[Any, str]:
                    node = item[1] if isinstance(item[1], dict) else {}
                    message = node.get("message") if isinstance(node.get("message"), dict) else {}
                    timestamp = message.get("create_time")
                    return (timestamp is None, str(timestamp or ""), item[0])

                nodes = sorted(mapping.items(), key=node_time)
                for order, (node_id, node) in enumerate(nodes):
                    raw = node.get("message") if isinstance(node, dict) else None
                    if not isinstance(raw, dict):
                        continue
                    raw = {**raw, "id": raw.get("id", node_id), "parent_id": raw.get("parent_id", node.get("parent"))}
                    message, message_provenance = self._message(raw, local_id, order, run_id, fingerprint, f"conversations[{index}].mapping[{node_id}]")
                    warnings.extend(message_provenance.mapping_warnings)
                    messages.append(message)
            elif isinstance(record.get("messages"), list):
                for order, raw in enumerate(record["messages"]):
                    if isinstance(raw, dict):
                        message, message_provenance = self._message(raw, local_id, order, run_id, fingerprint, f"conversations[{index}].messages[{order}]")
                        warnings.extend(message_provenance.mapping_warnings)
                        messages.append(message)
            else:
                warnings.append("conversation has no supported mapping or messages collection")
            yield Conversation(local_id, "local-account", self.provider, record.get("title"), source_id, record.get("create_time") or record.get("created_at"), record.get("update_time") or record.get("updated_at"), messages, extensions={"source": {k: v for k, v in record.items() if k not in {"mapping", "messages"}}}, provenance_id=provenance.source_record), provenance


class GrokAdapter(Adapter):
    provider = "grok"

    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[Conversation]:
        records = document.get("conversations", document) if isinstance(document, dict) else document
        if not isinstance(records, list):
            raise ValueError("Grok export must be a JSON array or an object with conversations")
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                continue
            source_id = _source_id(record)
            local_id = hashlib.sha256(f"grok|{source_id or index}".encode()).hexdigest()[:24]
            warnings: list[str] = []
            provenance = self._provenance(run_id, fingerprint, f"conversations[{index}]", warnings)
            raw_messages = record.get("messages") or record.get("turns") or []
            if not isinstance(raw_messages, list):
                raise ValueError(f"Grok conversation {index} messages must be an array")
            messages = []
            for order, raw in enumerate(raw_messages):
                if isinstance(raw, dict):
                    message, message_provenance = self._message(raw, local_id, order, run_id, fingerprint, f"conversations[{index}].messages[{order}]")
                    warnings.extend(message_provenance.mapping_warnings)
                    messages.append(message)
            yield Conversation(local_id, "local-account", self.provider, record.get("title") or record.get("name"), source_id, record.get("created_at"), record.get("updated_at"), messages, extensions={"source": {k: v for k, v in record.items() if k not in {"messages", "turns"}}}, provenance_id=provenance.source_record), provenance

