const links = [...document.querySelectorAll(".cv-nav a")];
const sections = links.map(link => document.querySelector(link.hash));

function highlightSection() {
  const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  const target = sections.findIndex(section => section.id === location.hash.slice(1));
  let current = 0;
  sections.forEach((section, index) => {
    if (section.getBoundingClientRect().top <= 40) current = index;
  });
  // The last sections can share the same scroll position on tall screens.
  if (atBottom) {
    current = target >= 0 && sections[target].getBoundingClientRect().top >= 0
      ? target : sections.length - 1;
  }
  links.forEach((link, index) => {
    if (index === current) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
}

window.addEventListener("scroll", highlightSection, { passive: true });
window.addEventListener("resize", highlightSection);
window.addEventListener("hashchange", highlightSection);
highlightSection();
