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

    const allSlides = [...deck.querySelectorAll("[data-slide]")];
    if (allSlides.length === 0) return;

    // The arrows only walk the slides for everyone and for the chosen path.
    function onTrack() {
        const track = deck.dataset.track || "all";
        return allSlides.filter((slide) => ["all", track].includes(slide.dataset.track || "all"));
    }

    // Pick the path and the opening slide here too: the saved copy of the site
    // (Netlify) is the same page for everyone, without a server reading cookies.
    const visible = allSlides.find((slide) => !slide.hidden);
    let track = currentTrack();
    // A link to a Python or Node.js slide opens that slide's path.
    if (visible && !["all", track].includes(visible.dataset.track)) track = visible.dataset.track;
    deck.dataset.track = track;

    let slides = onTrack();

    const slugOf = (slide) => (slide.dataset.url || "").split("/").pop();
    let start = visible;
    // Opened without a slide in the link: go back to the last slide seen.
    if (deck.hasAttribute("data-resume")) {
        const last = readCookie(`slide_${deck.dataset.presentation}`);
        start = slides.find((slide) => slugOf(slide) === last) || start;
    }
    if (!slides.includes(start)) start = slides[0];
    allSlides.forEach((slide) => {
        slide.hidden = slide !== start;
    });

    const current = deck.querySelector("[data-current]");
    const total = deck.querySelector("[data-total]");
    const progress = deck.querySelector("[data-progress]");
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const canAnimate = !reduceMotion && typeof gsap !== "undefined";
    let index = Math.max(0, slides.indexOf(start));

    // Keep the original headline, so it can be split again next time.
    allSlides.forEach((slide) => {
        const title = slide.querySelector(TITLE_SPLIT);
        if (title) title.dataset.text = title.textContent.trim();
    });

    function updateCounter() {
        if (current) current.textContent = String(index + 1);
        if (total) total.textContent = String(slides.length);
        if (progress) {
            progress.style.width = `${((index + 1) / slides.length) * 100}%`;
        }
    }

    updateCounter();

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

    const phone = window.matchMedia("(max-width: 899px)");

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
        // On a phone shrinking far makes the text too small to read: shrink a
        // little, and the rest scrolls inside the stage (the bars stay put).
        const smallest = phone.matches ? 0.8 : 0.35;
        const scale = Math.max(smallest, available / needed);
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

    // Remember the slide on screen, so the deck opens there next time.
    function remember(slide) {
        const name = deck.dataset.presentation;
        const slug = slugOf(slide);
        if (!name || !slug) return;
        saveCookie(`slide_${name}`, slug);
    }

    // Opened from the plain link and sent back to the last slide: show that
    // slide's own link in the address bar.
    const opened = slides[index];
    if (opened && opened.dataset.url && location.pathname !== opened.dataset.url) {
        history.replaceState(null, "", opened.dataset.url + location.search);
    }
    if (opened) remember(opened);

    function show(next) {
        const clamped = Math.max(0, Math.min(slides.length - 1, next));
        if (clamped === index) return;

        const incoming = slides[clamped];
        index = clamped;

        allSlides.forEach((slide) => {
            slide.hidden = slide !== incoming;
        });
        updateCounter();
        // The address shows this slide's own link, ready to copy and share.
        if (incoming.dataset.url) {
            history.replaceState(null, "", incoming.dataset.url + location.search);
        }

        remember(incoming);
        animateSlide(incoming);
        fitSlide(incoming);
        // A new slide starts at its top, even if the last one was scrolled.
        deck.querySelector(".deck-stage").scrollTop = 0;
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

    // Picking a path ("Избирам Python"): remember it and change the arrows,
    // without loading the page again. Without JavaScript the link does the same.
    deck.querySelectorAll("[data-track-pick]").forEach((link) => {
        link.addEventListener("click", (event) => {
            event.preventDefault();
            const track = link.dataset.trackPick;
            const onScreen = slides[index];
            saveCookie("track", track);
            deck.dataset.track = track;
            slides = onTrack();
            index = Math.max(0, slides.indexOf(onScreen));
            updateCounter();
        });
    });

    // "Път: Python" in the top bar goes back to the slide where the path is picked.
    const trackLink = deck.querySelector("[data-track-link]");
    if (trackLink) {
        trackLink.addEventListener("click", (event) => {
            const target = slides.findIndex((slide) => slide.dataset.url === trackLink.pathname);
            if (target === -1) return;
            event.preventDefault();
            show(target);
        });
    }

    animateSlide(slides[index]);
    fitVisible();

    let resizeTimer;
    window.addEventListener("resize", () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(fitVisible, 150);
    });
});
