// Travel page: search inside "View all destinations". The dotted map itself is static SVG.
(() => {
  const search = document.getElementById('travel-place-search');
  if (!search) return;
  const count = document.getElementById('travel-visible-count');
  const regions = [...document.querySelectorAll('.travel-region')];
  const total = regions.reduce((sum, region) => sum + region.querySelectorAll('li').length, 0);

  search.addEventListener('input', () => {
    const query = search.value.trim().toLocaleLowerCase();
    let shown = 0;
    regions.forEach(region => {
      let found = 0;
      region.querySelectorAll('li').forEach(item => {
        const matches = !query || item.dataset.placeName.includes(query);
        item.hidden = !matches;
        if (matches) found++;
      });
      region.hidden = !found;
      region.open = !!found && !!query;
      shown += found;
    });
    count.textContent = query ? `${shown} of ${total} labels` : `${total} labels`;
  });

  // Open the list when someone lands on #destinations.
  const destinations = document.getElementById('destinations');
  if (destinations && location.hash === '#destinations') destinations.open = true;
})();
