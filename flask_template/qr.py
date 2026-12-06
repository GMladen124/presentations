"""Draw a QR code for a link as an SVG picture, ready to put in a page.

The squares are drawn black; style.css recolours them (`.qr-code path`)
with the design tokens.
"""

import io

import segno


def qr_svg(url):
    """Return the QR code for `url` as an inline <svg> string."""
    out = io.BytesIO()
    segno.make(url, error="m").save(
        out,
        kind="svg",
        xmldecl=False,
        svgns=True,
        nl=False,
        light=None,
        border=2,
        omitsize=True,
        svgclass="qr-code",
        lineclass=None,
    )
    return out.getvalue().decode()
