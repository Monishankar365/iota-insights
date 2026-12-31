// Homepage anchors remain useful without JavaScript; this opens their disclosure targets.
function revealResearchTarget() {
  const target = document.getElementById(location.hash.slice(1));
  if (target && target.matches('details.research-detail')) {
    target.open = true;
    target.querySelector('summary').focus({ preventScroll: true });
    target.scrollIntoView({ block: 'start' });
  }
}
window.addEventListener('hashchange', revealResearchTarget);
window.addEventListener('DOMContentLoaded', revealResearchTarget);
// Use the visitor's local year and refresh at midnight on New Year's Day.
let copyrightTimer;
function updateCopyrightYear() {
  clearTimeout(copyrightTimer);
  const now = new Date();
  document.querySelectorAll('[data-copyright-year]').forEach((element) => {
    element.textContent = element.dataset.counterYear || now.getFullYear();
  });
  const nextYear = new Date(now.getFullYear() + 1, 0, 1);
  // Daily checks avoid browser timeout limits and accommodate clock changes.
  copyrightTimer = setTimeout(updateCopyrightYear, Math.min(nextYear - now, 86400000));
}
updateCopyrightYear();
window.addEventListener('pageshow', updateCopyrightYear);
document.addEventListener('visibilitychange', updateCopyrightYear);
document.addEventListener('click', (event) => {
  const link = event.target.closest('.research-tile');
  if (link && new URL(link.href).hash === location.hash) revealResearchTarget();
  const mobileLink = event.target.closest('.mobile-nav a');
  if (mobileLink) mobileLink.closest('details').open = false;
});
