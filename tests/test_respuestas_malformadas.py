"""Un HTTP 200 ilegible se informa como ``ProviderError``, nunca como un error de Python crudo."""

from __future__ import annotations

import httpx
import pytest

from puente_llm.errors import ProviderError
from puente_llm.providers import GroqProvider, OllamaProvider
from puente_llm.types import Message

MENSAJES = [Message.user("hola")]


def groq(content: bytes) -> GroqProvider:
    transport = httpx.MockTransport(lambda _: httpx.Response(200, content=content))
    return GroqProvider("clave", client=httpx.Client(base_url="http://x", transport=transport))


def ollama(content: bytes) -> OllamaProvider:
    transport = httpx.MockTransport(lambda _: httpx.Response(200, content=content))
    return OllamaProvider(client=httpx.Client(base_url="http://x", transport=transport))


@pytest.mark.parametrize("content", [b"<html>proxy</html>", b"{}", b"[]", b'{"choices": []}'])
def test_complete_reports_an_unreadable_body(content: bytes) -> None:
    for provider in (groq(content), ollama(content)):
        with pytest.raises(ProviderError, match="formato inesperado"):
            provider.complete(MENSAJES)


def test_stream_reports_an_unreadable_chunk() -> None:
    with pytest.raises(ProviderError, match="formato inesperado"):
        list(groq(b"data: {roto\n\n").stream(MENSAJES))
    with pytest.raises(ProviderError, match="formato inesperado"):
        list(ollama(b"<html>\n").stream(MENSAJES))


def test_list_models_reports_an_unreadable_body() -> None:
    with pytest.raises(ProviderError, match="formato inesperado"):
        ollama(b"[]").list_models()


def test_groq_null_content_is_an_empty_answer() -> None:
    body = b'{"choices": [{"message": {"content": null}}], "usage": null}'

    assert groq(body).complete(MENSAJES).text == ""
