from io import BytesIO
from unittest.mock import MagicMock, patch
import httpx
import pytest
from PIL import Image
import duogpt_safety as s


def png():
    buf = BytesIO()
    Image.new("RGB", (3, 3), (20, 50, 70)).save(buf, format="PNG")
    return buf.getvalue()


def test_load_key_is_read_only(monkeypatch, tmp_path):
    path = tmp_path / "api_key.json"
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert s.load_api_key(path) is None and not path.exists()
    path.write_text("{bad")
    assert s.load_api_key(path) is None
    path.write_text('{"api_key":"legacy-test"}')
    before = path.read_bytes()
    monkeypatch.setenv("OPENAI_API_KEY", " environment-test ")
    assert s.load_api_key(path) == "environment-test"
    assert before == path.read_bytes()


@pytest.mark.parametrize("url", ["http://a.blob.core.windows.net/a", "https://evil.invalid/a",
    "https://user:secret@a.blob.core.windows.net/a", "https://a.blob.core.windows.net.evil.invalid/a",
    "https://127.0.0.1/a", "https://a.blob.core.windows.net:123/a"])
def test_bad_image_urls(url):
    with pytest.raises(ValueError):
        s.validate_image_url(url)


def test_download_without_auth_and_validates_redirect():
    seen = []
    def handler(request):
        seen.append(str(request.url))
        assert "Authorization" not in request.headers
        if request.url.path == "/start":
            return httpx.Response(302, headers={"Location":"/final"})
        return httpx.Response(200, content=png())
    client = httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=False)
    with patch.object(s.httpx,"Client",return_value=client) as factory:
        assert s.download_generated_image("https://test.blob.core.windows.net/start") == png()
        assert factory.call_args.kwargs["auth"] is None
    assert len(seen) == 2


def test_untrusted_redirect_is_not_contacted():
    seen = []
    def handler(request):
        seen.append(str(request.url))
        return httpx.Response(302, headers={"Location":"https://evil.invalid/image.png"})
    client = httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=False)
    with patch.object(s.httpx,"Client",return_value=client):
        with pytest.raises(ValueError):
            s.download_generated_image("https://test.blob.core.windows.net/start")
    assert len(seen) == 1


def test_size_limit(monkeypatch):
    monkeypatch.setattr(s,"MAX_IMAGE_BYTES",8)
    client = httpx.Client(transport=httpx.MockTransport(lambda req: httpx.Response(200, content=png())))
    with patch.object(s.httpx,"Client",return_value=client):
        with pytest.raises(ValueError,match="download limit"):
            s.download_generated_image("https://test.blob.core.windows.net/image.png")


def test_markup_is_escaped_and_spreadsheet_formula_neutralised():
    assert s.plain_qt_text('<img src="file:///private">\nhi') == '&lt;img src=&quot;file:///private&quot;&gt;<br>hi'
    for v in ["=1+1","+3"," -2","@SUM(1)","\tvalue"]:
        assert s.safe_spreadsheet_cell(v) == "'"+v
    assert s.safe_spreadsheet_cell("normal")=="normal"


def test_actual_primary_qt_entry_and_embedded_panel(monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    monkeypatch.setenv("OPENAI_API_KEY", "dummy-not-a-real-key")
    from PyQt5.QtWidgets import QApplication
    from DuoGPT6 import ChatGPTConvoApp
    app = QApplication.instance() or QApplication([])
    with patch("requests.post", side_effect=AssertionError("network forbidden")):
        window = ChatGPTConvoApp()
        window.update_convo_box("<b>literal</b>")
        app.processEvents()
        assert "<b>literal</b>" in window.convo_box.toPlainText()
        embedded = window.gpt_all6_ui
        assert embedded.api_key_manager.api_key == "dummy-not-a-real-key"
        embedded.append_response('<img src="file:///secret">')
        assert '<img' in embedded.response_text.toPlainText()
        window.close()


def test_excel_cell_does_not_become_formula(tmp_path):
    import pandas as pd
    import openpyxl
    target = tmp_path / "safe.xlsx"
    pd.DataFrame({"post":["=1+1"]}).map(s.safe_spreadsheet_cell).to_excel(target, index=False)
    cell = openpyxl.load_workbook(target).active["A2"]
    assert cell.data_type == "s" and cell.value == "'=1+1"
