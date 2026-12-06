from flask_template import content, demos


def test_demo_steps_become_a_list():
    settings, steps = demos.parse_demo(
        "title: Mac\nprompt: $\nkeys: Cmd + Space\nsearch: Terminal\nopen: Terminal\n"
    )
    assert settings == {"title": "Mac", "prompt": "$"}
    assert [step["kind"] for step in steps] == ["keys", "search", "open"]
    assert "<kbd>Cmd</kbd> + <kbd>Space</kbd>" in steps[0]["caption"]


def test_output_lines_in_a_row_are_one_step():
    _, steps = demos.parse_demo("type: ping x\noutput: a\noutput: b\nkeys: Ctrl + C\n")
    assert [step["kind"] for step in steps] == ["type", "output", "keys"]
    assert steps[1]["lines"] == ["a", "b"]


def test_a_note_follows_the_caption():
    _, steps = demos.parse_demo("output: /Users/maria | your folder\n")
    assert "/Users/maria" in steps[0]["caption"]
    assert "your folder" in steps[0]["caption"]


def test_demo_text_is_escaped():
    html = demos.render_demo("title: <b>x</b>\ntype: echo <hi>\n")
    assert "<b>x</b>" not in html
    assert "echo &lt;hi&gt;" in html


def test_demo_blocks_in_a_slide_share_one_row(tmp_path):
    path = tmp_path / "test.md"
    path.write_text(
        "# Заглавие\n\n## A1. Слайд\n`track: all`\n\nТекст.\n\n"
        "```demo\ntitle: Windows\nkeys: Win\n```\n\n"
        "```demo\ntitle: Mac\nkeys: Cmd + Space\n```\n\n"
        "**Цел:** терминалът е отворен.\n",
        encoding="utf8",
    )
    html = content.parse_file(path)["slides"][0]["html"]
    assert html.count('<div class="demo-row">') == 1
    assert html.count("data-demo>") == 2
    assert "language-demo" not in html
    assert (
        '<p class="slide-goal"><span>Цел</span> <span>терминалът е отворен.</span></p>'
        in html
    )


def test_close_step_and_window_open_from_the_start():
    html = demos.render_demo(
        "type: git --version\noutput: not found\nclose: терминала\n"
        "open: Терминал\ntype: git --version\n"
    )
    assert "Затвори <b>терминала</b>" in html
    # The window is used before the first "open", so it shows from the start.
    assert '<div class="demo-window" data-step="" data-window>' in html


def test_window_waits_for_open_when_it_comes_first():
    html = demos.render_demo("keys: Win\nopen: PowerShell\ntype: pwd\n")
    assert '<div class="demo-window" data-step="1" data-window>' in html
