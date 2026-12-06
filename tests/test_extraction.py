import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from studiq.utils.validators import validate_youtube_url

def test_youtube_url_validation():
    ok, vid = validate_youtube_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    assert ok is True
    assert vid == "dQw4w9WgXcQ"

    bad, _ = validate_youtube_url("https://example.com/video")
    assert bad is False