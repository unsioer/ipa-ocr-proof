(() => {
    const wrap = document.querySelector('.chart-wrap[data-chart]');
    if (!wrap) return;
    const svg = wrap.querySelector('.contrib-chart');
    const tip = wrap.querySelector('.chart-tooltip');
    const guide = wrap.querySelector('.chart-guide');
    if (!svg || !tip) return;

    let data;
    try {
        data = JSON.parse(wrap.dataset.chart || '{}');
    } catch {
        return;
    }
    const days = Array.isArray(data.days) ? data.days : [];
    if (!days.length) return;

    let activeIdx = -1;

    function renderTooltip(idx) {
        const day = days[idx];
        if (!day) return;
        tip.textContent = '';
        const head = document.createElement('div');
        head.className = 'chart-tip-date';
        head.textContent = day.date;
        tip.appendChild(head);

        if (!day.items || !day.items.length) {
            const empty = document.createElement('div');
            empty.className = 'chart-tip-empty';
            empty.textContent = '当日无活跃记录';
            tip.appendChild(empty);
        } else {
            for (const item of day.items) {
                const row = document.createElement('div');
                row.className = 'chart-tip-row';

                const dot = document.createElement('span');
                dot.className = 'legend-swatch';
                dot.style.background = item.color;

                const name = document.createElement('span');
                name.className = 'chart-tip-name';
                name.textContent = item.name;

                const val = document.createElement('span');
                val.className = 'chart-tip-val';
                val.textContent = `${item.cells.toLocaleString()} 格（${item.events.toLocaleString()} 次）`;

                row.append(dot, name, val);
                tip.appendChild(row);
            }
        }
        tip.hidden = false;

        if (guide) {
            guide.setAttribute('x1', String(day.x));
            guide.setAttribute('x2', String(day.x));
            guide.removeAttribute('hidden');
        }
    }

    function positionTooltip(idx) {
        const day = days[idx];
        if (!day) return;
        const svgRect = svg.getBoundingClientRect();
        const wrapRect = wrap.getBoundingClientRect();
        const ratio = day.x / (data.width || 580);
        const anchorX = (svgRect.left - wrapRect.left) + svgRect.width * ratio;
        const tipW = tip.offsetWidth || 180;
        const margin = 12;
        let left = anchorX + margin;
        if (left + tipW > wrapRect.width - 8) {
            left = Math.max(8, anchorX - tipW - margin);
        }
        tip.style.left = `${Math.round(left)}px`;
        tip.style.top = '14px';
    }

    function show(idx) {
        if (idx < 0 || idx >= days.length) return;
        if (idx !== activeIdx) {
            activeIdx = idx;
            renderTooltip(idx);
        }
        positionTooltip(idx);
    }

    function hide() {
        activeIdx = -1;
        tip.hidden = true;
        if (guide) guide.setAttribute('hidden', '');
    }

    svg.addEventListener('pointermove', (event) => {
        const target = event.target.closest('[data-day-index]');
        if (!target) return;
        const idx = Number(target.getAttribute('data-day-index'));
        if (Number.isInteger(idx)) show(idx);
    });

    svg.addEventListener('pointerleave', hide);
})();
