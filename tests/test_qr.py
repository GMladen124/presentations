from flask_template.qr import qr_svg


def test_qr_svg_is_an_inline_picture():
    svg = qr_svg("http://localhost:8000/presentation/x")
    assert svg.startswith("<svg ")
    assert 'class="qr-code"' in svg
    assert "<?xml" not in svg


def test_qr_svg_differs_per_link():
    assert qr_svg("http://a.example/1") != qr_svg("http://a.example/2")
