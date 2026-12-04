// The GFTV links column: GFTV's socials and links, floating down the top left
// of the page (the top right in a right-to-left language), from just below
// the header. It sits inside the sticky header, so it moves with it exactly.
//
// When the whole column fits between the header and the bottom of the screen,
// it stands still. When it does not (a phone, a short window), it is cut off at
// the bottom of the screen and follows the page instead of scrolling by
// itself: at the top of the page it shows its first icon, at the bottom of
// the page its last, and in between it moves in step with the page. It has no
// scroll bar, and a wheel or a finger over it scrolls the page.
//
// It is a box with its overflow hidden, scrolled from here. So tabbing to an
// icon that is cut off scrolls the box, not the page, to show it; it stays
// there until the page next scrolls.

const GAP = 12; // px kept free below the column, at the bottom of the screen

export function initGftvLinks() {
  const nav = document.getElementById('gftvLinks');
  if (!nav) return;

  let ticking = false;
  let held = false; // a tabbed-to icon is being shown

  function update() {
    ticking = false;
    const room = Math.max(0, window.innerHeight - nav.getBoundingClientRect().top - GAP);
    nav.style.setProperty('--links-room', `${Math.floor(room)}px`);
    const overflow = nav.scrollHeight - nav.clientHeight;
    if (held) return;
    if (overflow <= 0) {
      nav.scrollTop = 0;
      return;
    }
    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    const progress = scrollable > 0 ? Math.min(1, Math.max(0, window.scrollY / scrollable)) : 0;
    nav.scrollTop = Math.round(overflow * progress);
  }

  const request = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(update);
  };

  window.addEventListener('scroll', () => {
    held = false;
    request();
  }, { passive: true });
  window.addEventListener('resize', request);
  new ResizeObserver(request).observe(document.body);
  nav.addEventListener('focusin', () => { held = true; });

  update();
}
