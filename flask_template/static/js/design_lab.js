// Design lab: switch the design previews between phone and computer size.
// "Computer" draws each preview at a real desktop width and shrinks it to fit its column.

const DESKTOP_WIDTH = 1280;
const grid = document.querySelector("[data-lab-grid]");
const sizeButtons = document.querySelectorAll("[data-lab-size]");

function fitFrames() {
    const desktop = grid.dataset.size === "desktop";
    for (const frame of document.querySelectorAll("[data-lab-frame]")) {
        const iframe = frame.querySelector("iframe");
        const scale = desktop ? frame.clientWidth / DESKTOP_WIDTH : 1;
        iframe.style.width = desktop ? `${DESKTOP_WIDTH}px` : "";
        iframe.style.height = desktop ? `${frame.clientHeight / scale}px` : "";
        iframe.style.transform = desktop ? `scale(${scale})` : "";
    }
}

function setSize(size) {
    grid.dataset.size = size;
    for (const button of sizeButtons) {
        button.setAttribute("aria-pressed", String(button.dataset.labSize === size));
    }
    fitFrames();
}

if (grid) {
    for (const button of sizeButtons) {
        button.addEventListener("click", () => setSize(button.dataset.labSize));
    }
    window.addEventListener("resize", fitFrames);
}
