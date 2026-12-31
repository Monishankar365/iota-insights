// Search only the publication entries already rendered on this page.
const publicationSearch = document.querySelector('.publication-search');
if (publicationSearch) {
  const input = publicationSearch.querySelector('input');
  const status = publicationSearch.querySelector('[data-search-status]');
  const sections = Array.from(document.querySelectorAll('.publication-area'));
  const records = Array.from(document.querySelectorAll('[data-publication]')).map(element => ({
    element,
    text: element.textContent.toLocaleLowerCase().replace(/\s+/g, ' ')
  }));
  function searchPublications() {
    const terms = input.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    const matches = new Set();
    for (const record of records) {
      record.element.hidden = !terms.every(term => record.text.includes(term));
      if (!record.element.hidden) matches.add(record.element.dataset.title);
    }
    for (const section of sections) {
      section.hidden = terms.length > 0 && !Array.from(section.querySelectorAll('[data-publication]')).some(record => !record.hidden);
    }
    const count = matches.size;
    status.textContent = terms.length ? (count ? `${count} matching publication${count === 1 ? '' : 's'}` : 'No matching publications.') : '';
  }
  publicationSearch.hidden = false;
  input.addEventListener('input', searchPublications);
  input.addEventListener('search', searchPublications);
  publicationSearch.addEventListener('submit', event => { event.preventDefault(); searchPublications(); });
}
