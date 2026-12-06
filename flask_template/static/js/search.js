/* Search in the top bar (start screen and reading mode): while the student types, show the
   slides that contain the word under the field, the word in red. The text of every slide comes
   once from /search-index.json and is searched here, in the browser, so search also works on
   the saved copy of the site (Netlify). Same rules as flask_template/search.py.
   Without JavaScript the form still works: it reloads the page with ?q=word. */

const escapeRegExp = (text) => text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

// Split `text` into pieces: [{text, match}], the word marked wherever it appears.
function highlight(text, word) {
    const pieces = [];
    let start = 0;
    for (const found of text.matchAll(new RegExp(escapeRegExp(word), "gi"))) {
        if (found.index > start) pieces.push({ text: text.slice(start, found.index), match: false });
        pieces.push({ text: found[0], match: true });
        start = found.index + found[0].length;
    }
    if (start < text.length) pieces.push({ text: text.slice(start), match: false });
    return pieces;
}

// A short piece of `text` around the first `word`, with "…" where it is cut.
function snippet(text, word, context) {
    const found = text.search(new RegExp(escapeRegExp(word), "i"));
    if (found === -1) {
        const cut = text.slice(0, context * 2);
        return cut + (text.length > cut.length ? "…" : "");
    }
    const end0 = found + word.length;
    let start = Math.max(0, found - context);
    let end = Math.min(text.length, end0 + context);
    // Do not cut a word in half.
    if (start > 0) {
        const space = text.indexOf(" ", start);
        if (space !== -1 && space < found) start = space + 1;
    }
    if (end < text.length) {
        const space = text.lastIndexOf(" ", end - 1);
        if (space !== -1 && space >= end0) end = space;
    }
    return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
}

// The slides on the student's path whose title or text has `word`.
function findSlides(index, word, track) {
    const needle = word.toLowerCase();
    const results = [];
    for (const slide of index.slides) {
        if (!["all", track].includes(slide.track)) continue;
        if (!slide.title.toLowerCase().includes(needle) && !slide.text.toLowerCase().includes(needle)) continue;
        results.push({
            presentation: slide.presentation,
            url: slide.url,
            title: highlight(slide.title, word),
            snippet: highlight(snippet(slide.text, word, index.context), word),
        });
        if (results.length === index.max_results) break;
    }
    return results;
}

document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("[data-search]");
    if (!form) return;

    const input = form.querySelector("[data-search-input]");
    const results = document.querySelector("[data-search-results]");
    const minLength = Number(form.dataset.minLength) || 2;
    let timer = null;
    let latest = 0;

    function pieces(parent, list) {
        list.forEach((piece) => {
            if (piece.match) {
                const mark = document.createElement("mark");
                mark.textContent = piece.text;
                parent.append(mark);
            } else {
                parent.append(piece.text);
            }
        });
    }

    function span(className, list) {
        const element = document.createElement("span");
        element.className = className;
        pieces(element, list);
        return element;
    }

    function show(word, found) {
        results.replaceChildren();
        if (word.length < minLength) return;

        if (found.length === 0) {
            const empty = document.createElement("p");
            empty.className = "search-empty";
            empty.textContent = `Няма слайдове с „${word}“.`;
            results.append(empty);
            return;
        }

        const list = document.createElement("ol");
        list.className = "search-list";
        found.forEach((result) => {
            const link = document.createElement("a");
            link.className = "search-hit";
            link.href = result.url;
            const deck = document.createElement("span");
            deck.className = "search-hit-deck";
            deck.textContent = result.presentation;
            link.append(deck, span("search-hit-title", result.title), span("search-hit-text", result.snippet));
            const item = document.createElement("li");
            item.append(link);
            list.append(item);
        });
        results.append(list);
    }

    // Keep the word in the address, so "back" from a slide shows the same results.
    function remember(word) {
        const url = new URL(window.location.href);
        if (word) url.searchParams.set("q", word);
        else url.searchParams.delete("q");
        window.history.replaceState(null, "", url);
    }

    let index = null;

    async function loadIndex() {
        if (!index) {
            const response = await fetch(form.dataset.searchUrl);
            if (!response.ok) throw new Error("no search index");
            index = await response.json();
        }
        return index;
    }

    async function run() {
        const word = input.value.trim().split(/\s+/).join(" ");
        remember(word);
        if (word.length < minLength) {
            show(word, []);
            return;
        }
        const ask = ++latest;
        try {
            const found = findSlides(await loadIndex(), word, currentTrack());
            // An older search that finishes late must not replace a newer one.
            if (ask === latest) show(word, found);
        } catch {
            // No connection: the button still submits the form.
        }
    }

    input.addEventListener("input", () => {
        clearTimeout(timer);
        timer = setTimeout(run, 180);
    });

    // The results sheet closes with Esc or a click outside, and opens again on focus.
    function reopen() {
        if (!results.querySelector("*")) run();
    }
    input.addEventListener("focus", reopen);
    input.addEventListener("click", reopen);

    input.addEventListener("keydown", (event) => {
        if (event.key !== "Escape") return;
        // Keep the word in the field (the browser would clear it); only close the sheet.
        event.preventDefault();
        results.replaceChildren();
    });

    document.addEventListener("click", (event) => {
        if (!form.contains(event.target) && !results.contains(event.target)) {
            results.replaceChildren();
        }
    });

    form.addEventListener("submit", (event) => {
        event.preventDefault();
        clearTimeout(timer);
        run();
    });
});
