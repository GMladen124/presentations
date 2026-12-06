/* A "Копирай" button on every code block of the slides, so a command can be
   copied with one click. Without JavaScript the text is still selectable. */

const COPIED_MS = 1600; // how long the button says "Копирано"

function addCopyButton(block) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy-button";
    button.textContent = "Копирай";
    button.addEventListener("click", async () => {
        const text = block.querySelector("code").textContent.trim();
        try {
            await navigator.clipboard.writeText(text);
            button.textContent = "Копирано ✓";
        } catch {
            // No clipboard (for example on plain http): select the text instead.
            window.getSelection().selectAllChildren(block.querySelector("code"));
            button.textContent = "Натисни Ctrl + C";
        }
        button.classList.add("is-done");
        setTimeout(() => {
            button.textContent = "Копирай";
            button.classList.remove("is-done");
        }, COPIED_MS);
    });
    block.append(button);
}

document.querySelectorAll("[data-copy]").forEach(addCopyButton);
