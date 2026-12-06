/* Search in the top bar (start screen and reading mode): while the student types, ask /search for the
   slides that contain the word and show them under the field, the word in red.
   Without JavaScript the form still works: it reloads the page with ?q=word. */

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

    async function run() {
        const word = input.value.trim();
        remember(word);
        if (word.length < minLength) {
            show(word, []);
            return;
        }
        const ask = ++latest;
        try {
            const response = await fetch(`${form.dataset.searchUrl}?q=${encodeURIComponent(word)}`);
            if (!response.ok) return;
            const data = await response.json();
            // An older answer that arrives late must not replace a newer one.
            if (ask === latest) show(word, data.results);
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
