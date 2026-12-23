from pathlib import Path

from voice_prices.scrapers.soniox import parse

FIXTURE = Path(__file__).parent / "fixtures" / "soniox.txt"


def test_parse_ignores_speech_translation_section_after_tts():
    text = FIXTURE.read_text()
    extra = (
        "Speech translation API pricing Async (file) Real-time (streaming) "
        "Input audio tokens Duration of audio $1.50 per 1M tokens $2.00 per 1M tokens "
        "Input text tokens Context $3.50 per 1M tokens $4.00 per 1M tokens "
        "Output text tokens Translated $3.50 per 1M tokens $4.00 per 1M tokens "
    )
    updated = text.replace("How the pricing works", extra + "How the pricing works", 1)
    rows = parse(updated)
    assert len(rows) == 10
    assert [r.product for r in rows if r.category == "tts"] == [
        "tts-input-text-tokens",
        "tts-output-audio-tokens",
    ]
