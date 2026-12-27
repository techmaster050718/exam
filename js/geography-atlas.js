(function () {
  'use strict';
  const ns = 'http://www.w3.org/2000/svg';
  let view = { x: -180, y: -90, w: 360, h: 180 };
  let markerElements = [];
  let labelElements = [];

  document.addEventListener('DOMContentLoaded', async () => {
    App.initTheme();
    const theme = document.getElementById('theme-toggle');
    const updateTheme = () => { theme.textContent = App.getTheme() === 'dark' ? '☀️' : '🌙'; };
    updateTheme();
    theme.addEventListener('click', () => { App.toggleTheme(); updateTheme(); });
    App.applyBranding().catch(console.error);

    const svg = document.getElementById('atlas');
    const list = document.getElementById('atlas-list');
    const info = document.getElementById('atlas-info');
    const renderView = () => svg.setAttribute('viewBox', `${view.x} ${view.y} ${view.w} ${view.h}`);
    const zoom = factor => {
      const w = Math.min(360, Math.max(8, view.w * factor));
      const h = w / 2;
      view = { x: view.x + (view.w - w) / 2, y: view.y + (view.h - h) / 2, w, h };
      renderView();
    };
    const setView = next => { view = next; renderView(); };

    document.getElementById('zoom-in').onclick = () => zoom(.7);
    document.getElementById('zoom-out').onclick = () => zoom(1.4);
    document.getElementById('reset-map').onclick = () => setView({ x: -180, y: -90, w: 360, h: 180 });
    document.getElementById('atlas-world').onclick = () => setView({ x: -180, y: -90, w: 360, h: 180 });
    document.getElementById('atlas-india').onclick = () => setView({ x: 61, y: -38, w: 62, h: 31 });
    document.getElementById('fullscreen').onclick = () => {
      const container = document.getElementById('atlas-container');
      if (document.fullscreenElement) document.exitFullscreen();
      else if (container.requestFullscreen) container.requestFullscreen().catch(console.error);
    };
    document.getElementById('blank-map').onclick = event => {
      const visible = event.currentTarget.textContent !== 'Blank practice';
      event.currentTarget.textContent = visible ? 'Blank practice' : 'Show labels';
      labelElements.forEach(item => item.style.display = visible ? '' : 'none');
    };

    svg.addEventListener('wheel', event => { event.preventDefault(); zoom(event.deltaY < 0 ? .8 : 1.25); }, { passive: false });
    let drag = null;
    svg.addEventListener('pointerdown', event => { drag = { x: event.clientX, y: event.clientY }; svg.setPointerCapture(event.pointerId); });
    svg.addEventListener('pointermove', event => {
      if (!drag) return;
      const rect = svg.getBoundingClientRect();
      const scale = Math.min(rect.width / view.w, rect.height / view.h);
      view.x -= (event.clientX - drag.x) / scale;
      view.y -= (event.clientY - drag.y) / scale;
      drag = { x: event.clientX, y: event.clientY };
      renderView();
    });
    svg.addEventListener('pointerup', () => { drag = null; });
    svg.addEventListener('pointercancel', () => { drag = null; });

    for (let x = -180; x <= 180; x += 30) {
      const line = document.createElementNS(ns, 'path');
      line.setAttribute('d', `M ${x} -90 V 90`);
      line.setAttribute('class', 'atlas-grid');
      svg.appendChild(line);
    }
    for (let y = -90; y <= 90; y += 30) {
      const line = document.createElementNS(ns, 'path');
      line.setAttribute('d', `M -180 ${y} H 180`);
      line.setAttribute('class', 'atlas-grid');
      svg.appendChild(line);
    }

    const countryGroup = document.createElementNS(ns, 'g');
    const stateGroup = document.createElementNS(ns, 'g');
    const riverGroup = document.createElementNS(ns, 'g');
    const markerGroup = document.createElementNS(ns, 'g');
    countryGroup.id = 'country-layer';
    stateGroup.id = 'state-layer';
    riverGroup.id = 'river-layer';
    markerGroup.id = 'marker-layer';
    svg.append(countryGroup, stateGroup, riverGroup, markerGroup);

    function ringPath(ring) {
      return ring.map(([lon, lat], i) => `${i ? 'L' : 'M'} ${lon} ${-lat}`).join(' ') + ' Z';
    }
    function geometryPath(geometry) {
      if (!geometry) return '';
      if (geometry.type === 'Polygon') return geometry.coordinates.map(ringPath).join(' ');
      if (geometry.type === 'MultiPolygon') return geometry.coordinates.map(polygon => polygon.map(ringPath).join(' ')).join(' ');
      if (geometry.type === 'LineString') return geometry.coordinates.map(([lon, lat], i) => `${i ? 'L' : 'M'} ${lon} ${-lat}`).join(' ');
      if (geometry.type === 'MultiLineString') return geometry.coordinates.map(line => line.map(([lon, lat], i) => `${i ? 'L' : 'M'} ${lon} ${-lat}`).join(' ')).join(' ');
      return '';
    }
    function renderGeometry(feature, group, className) {
      const pathData = geometryPath(feature.geometry);
      if (!pathData) return null;
      const path = document.createElementNS(ns, 'path');
      path.setAttribute('d', pathData);
      path.setAttribute('class', className);
      group.appendChild(path);
      return path;
    }

    try {
      const countries = await App.fetchJSON('data/geography-countries-110m.geojson');
      countries.features.forEach(feature => {
        const path = renderGeometry(feature, countryGroup, 'atlas-polygon');
        if (!path) return;
        const name = feature.properties.NAME_EN || feature.properties.ADMIN || feature.properties.NAME;
        path.setAttribute('tabindex', '0');
        path.setAttribute('role', 'button');
        path.setAttribute('aria-label', name);
        path.onclick = () => info.replaceChildren(App.el('h3', {}, name), App.el('p', {}, 'Country boundary from Natural Earth 1:110m public-domain data.'));
      });
    } catch (error) { console.warn('Country boundaries unavailable', error); }
    try {
      const states = await App.fetchJSON('data/geography-state-lines-110m.geojson');
      states.features.forEach(feature => renderGeometry(feature, stateGroup, 'atlas-state-line'));
    } catch (error) { console.warn('State boundary lines unavailable', error); }

    const catalogButtons = [];
    const riverButtons = [];
    try {
      const rivers = await App.fetchJSON('data/geography-rivers-110m.geojson');
      rivers.features.filter(feature => feature.geometry?.type === 'LineString' && feature.properties?.name).forEach(feature => {
        const path = document.createElementNS(ns, 'path');
        path.setAttribute('d', geometryPath(feature.geometry));
        path.setAttribute('class', 'atlas-river');
        path.setAttribute('tabindex', '0');
        path.setAttribute('role', 'button');
        path.setAttribute('aria-label', feature.properties.name);
        const selectRiver = () => {
          document.querySelectorAll('.atlas-river.selected').forEach(item => item.classList.remove('selected'));
          path.classList.add('selected');
          info.replaceChildren(
            App.el('h3', {}, feature.properties.name),
            App.el('p', {}, 'Natural Earth 1:110m generalized river or lake centerline'),
            App.el('p', {}, 'Natural Earth feature ID: ' + feature.properties.ne_id),
            App.el('p', {}, 'Use location search for detailed exam notes.')
          );
        };
        path.onclick = selectRiver;
        path.onkeydown = event => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); selectRiver(); } };
        riverGroup.appendChild(path);
        const button = App.el('button', { className: 'btn btn-outline', type: 'button' }, feature.properties.name);
        button.onclick = selectRiver;
        riverButtons.push({ name: feature.properties.name, button });
      });
    } catch (error) { console.warn('River layer unavailable', error); }

    const featureCatalog = await App.fetchJSON('data/geography-atlas-features.json');
    featureCatalog.features.forEach(feature => {
      const [lon, lat] = feature.coordinates;
      const marker = document.createElementNS(ns, 'circle');
      marker.setAttribute('cx', lon);
      marker.setAttribute('cy', -lat);
      marker.setAttribute('r', feature.type === 'river' ? 1.2 : 1.5);
      marker.setAttribute('class', 'atlas-marker');
      marker.setAttribute('tabindex', '0');
      marker.setAttribute('role', 'button');
      marker.setAttribute('aria-label', feature.name);
      markerElements.push(marker);
      const label = document.createElementNS(ns, 'text');
      label.setAttribute('x', lon + 1.5);
      label.setAttribute('y', -lat - 1);
      label.setAttribute('class', 'atlas-label');
      label.textContent = feature.name;
      labelElements.push(label);

      const selectFeature = () => {
        markerElements.forEach(item => item.classList.remove('selected'));
        marker.classList.add('selected');
        const r = feature.revision;
        const revisionLink = 'revision.html?module=' + (feature.type === 'river' ? 'indian-geography-revision' : 'physical-geography-revision');
        info.replaceChildren(
          App.el('h3', {}, feature.name),
          App.el('p', {}, 'Type: ' + feature.type),
          App.el('p', {}, 'Origin/source: ' + r.origin),
          App.el('p', {}, 'Mouth/outflow: ' + r.mouth),
          App.el('p', {}, 'Direction/course: ' + r.direction),
          App.el('p', {}, 'Tributaries/related features: ' + r.tributaries),
          App.el('p', {}, 'Exam facts: ' + r.examFacts),
          App.el('p', {}, 'Common trap: ' + r.trap),
          App.el('p', {}, 'Source: ' + r.source)
        );
        const actions = App.el('div', { className: 'atlas-actions' });
        actions.appendChild(App.el('a', { className: 'btn btn-outline', href: revisionLink }, 'View revision'));
        actions.appendChild(App.el('a', { className: 'btn btn-outline', href: 'subject.html?subject=geography' }, 'Practice geography'));
        const bookmark = App.el('button', { className: 'btn btn-outline', type: 'button' }, 'Bookmark');
        bookmark.onclick = () => {
          const key = 'lakshya_geography_bookmarks';
          const saved = JSON.parse(localStorage.getItem(key) || '[]');
          if (!saved.includes(feature.id)) saved.push(feature.id);
          localStorage.setItem(key, JSON.stringify(saved));
          bookmark.textContent = 'Bookmarked';
        };
        actions.appendChild(bookmark);
        info.appendChild(actions);
      };
      marker.onclick = selectFeature;
      marker.onkeydown = event => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); selectFeature(); } };
      markerGroup.append(marker, label);
      const button = App.el('button', { className: 'btn btn-outline', type: 'button' }, feature.name);
      button.onclick = () => { setView({ x: lon - 10, y: -lat - 5, w: 20, h: 10 }); selectFeature(); };
      catalogButtons.push({ name: feature.name, button });
    });

    function setLabelVisibility(visible) { labelElements.forEach(item => item.style.display = visible ? '' : 'none'); }
    function setLayerVisibility(id, visible) { document.getElementById(id).style.display = visible ? '' : 'none'; }
    [
      ['countries', 'country-layer'],
      ['state-lines', 'state-layer'],
      ['rivers', 'river-layer'],
      ['markers', 'marker-layer']
    ].forEach(([name, id]) => {
      document.getElementById('layer-' + name).addEventListener('change', event => setLayerVisibility(id, event.target.checked));
    });
    document.getElementById('layer-labels').addEventListener('change', event => setLabelVisibility(event.target.checked));

    const allButtons = catalogButtons.concat(riverButtons);
    function filter() {
      const query = document.getElementById('atlas-search').value.trim().toLowerCase();
      const found = allButtons.filter(item => item.name.toLowerCase().includes(query));
      list.replaceChildren(...found.map(item => item.button));
      if (!found.length) list.textContent = 'No matching locations in the verified atlas layer.';
    }
    document.getElementById('atlas-search').addEventListener('input', filter);
    filter();
  });
})();
