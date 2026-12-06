/* The presentation deck: arrows and keys change the slide.
   Each slide comes in with its headline letter by letter, then the text. */

const TITLE_SPLIT = "[data-split]";

function splitTitle(title) {
    const text = title.textContent.trim();
    title.textContent = "";
    const letters = [];
    // Words stay whole; only the letters inside a word animate one by one.
    text.split(/\s+/).forEach((word, wordIndex) => {
        // A plain space between words (not a no-break space): the line breaks
        // there and the next line does not start indented.
        if (wordIndex > 0) title.appendChild(document.createTextNode(" "));
        const wordEl = document.createElement("span");
        wordEl.className = "word";
        [...word].forEach((letter) => {
            const span = document.createElement("span");
            span.className = "letter";
            span.textContent = letter;
            wordEl.appendChild(span);
            letters.push(span);
        });
        title.appendChild(wordEl);
    });
    return letters;
}

document.addEventListener("DOMContentLoaded", () => {
    const deck = document.querySelector("[data-deck]");
    if (!deck) return;

    const slides = [...deck.querySelectorAll("[data-slide]")];
    if (slides.length === 0) return;

    const current = deck.querySelector("[data-current]");
    const total = deck.querySelector("[data-total]");
    const progress = deck.querySelector("[data-progress]");
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const canAnimate = !reduceMotion && typeof gsap !== "undefined";
    let index = 0;

    // Keep the original headline, so it can be split again next time.
    slides.forEach((slide) => {
        const title = slide.querySelector(TITLE_SPLIT);
        if (title) title.dataset.text = title.textContent.trim();
    });

    if (total) total.textContent = String(slides.length);
    if (progress) progress.style.width = `${(1 / slides.length) * 100}%`;

    // Animate whatever is on screen when the page opens.
    function animateSlide(slide) {
        if (!canAnimate) return;
        const title = slide.querySelector(TITLE_SPLIT);
        const rest = slide.querySelectorAll(".slide-content");
        if (title) {
            title.textContent = title.dataset.text;
            const letters = splitTitle(title);
            gsap.fromTo(
                letters,
                { yPercent: 115, rotate: 5, opacity: 0 },
                {
                    yPercent: 0,
                    rotate: 0,
                    opacity: 1,
                    duration: 0.6,
                    ease: "power4.out",
                    stagger: 0.045,
                }
            );
        }
        gsap.fromTo(
            rest,
            { opacity: 0, y: 24 },
            { opacity: 1, y: 0, duration: 0.5, ease: "power3.out", delay: 0.15 }
        );
    }

    // A long slide is made smaller until it fits the screen, so nothing is cut off.
    function fitSlide(slide) {
        const stage = deck.querySelector(".deck-stage");
        if (!stage) return;
        // Reset what an earlier fit did, then measure the slide at full size.
        slide.style.transform = "";
        slide.style.height = "";
        slide.style.transformOrigin = "";

        const style = getComputedStyle(stage);
        const available =
            stage.clientHeight -
            parseFloat(style.paddingTop) -
            parseFloat(style.paddingBottom);
        const width = stage.clientWidth;
        const needed = slide.offsetHeight;

        if (needed <= available) return;

        // Shrink it, keep it centered, and make the layout box as small as the
        // scaled slide, so the stage has nothing extra to scroll.
        const scale = Math.max(0.35, available / needed);
        const shift = (width * (1 - scale)) / 2;
        slide.style.transformOrigin = "top left";
        slide.style.transform = `translateX(${shift}px) scale(${scale})`;
        slide.style.height = `${needed * scale}px`;
    }

    function fitVisible() {
        const stage = deck.querySelector(".deck-stage");
        if (!stage) return;
        slides.forEach((slide) => {
            if (!slide.hidden) fitSlide(slide);
        });
    }

    function show(next) {
        const clamped = Math.max(0, Math.min(slides.length - 1, next));
        if (clamped === index) return;

        const outgoing = slides[index];
        const incoming = slides[clamped];
        index = clamped;

        outgoing.hidden = true;
        incoming.hidden = false;
        if (current) current.textContent = String(index + 1);
        if (progress) {
            progress.style.width = `${((index + 1) / slides.length) * 100}%`;
        }

        animateSlide(incoming);
        fitSlide(incoming);
        // Let other scripts (the demos) know which slide is on screen now.
        document.dispatchEvent(new CustomEvent("deck:show", { detail: { slide: incoming } }));
    }

    deck.querySelectorAll("[data-dir]").forEach((button) => {
        button.addEventListener("click", () => {
            show(index + Number(button.dataset.dir));
        });
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "ArrowRight" || event.key === " ") {
            event.preventDefault();
            show(index + 1);
        }
        if (event.key === "ArrowLeft") {
            show(index - 1);
        }
    });

    animateSlide(slides[0]);
    fitVisible();

    let resizeTimer;
    window.addEventListener("resize", () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(fitVisible, 150);
    });
});
