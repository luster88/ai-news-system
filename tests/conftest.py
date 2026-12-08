"""テスト共通の準備。ネットワークや実 API を使わないテストだけを置く。"""

import json
from types import SimpleNamespace

import pytest


class FakeClient:
    """Anthropic クライアントの代役。reply は返すテキスト、または送出する例外。"""

    def __init__(self, reply=None, **_kwargs):
        self.reply = reply
        self.calls = []
        self.messages = SimpleNamespace(
            create=self._create,
            batches=SimpleNamespace(create=self._batch_create),
        )

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        if isinstance(self.reply, Exception):
            raise self.reply
        text = self.reply if isinstance(self.reply, str) else json.dumps(self.reply)
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)])

    def _batch_create(self, **_kwargs):
        raise RuntimeError("batches are not available in tests")


@pytest.fixture
def fake_client():
    return FakeClient
