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
    let selectedIdx = -1;
    if (window.matchMedia('(hover: none)').matches) wrap.dataset.touch = '';

    function renderTooltip(idx) {
        const day = days[idx];
        if (!day) return;
        tip.textContent = '';
        const head = document.createElement('div');
        head.className = 'chart-tip-date';
        head.textContent = day.date;
        tip.appendChild(head);

        const total = document.createElement('div');
        total.className = 'chart-tip-total';
        total.textContent = `当日总计 ${day.totalCells.toLocaleString()} 格（${day.totalEvents.toLocaleString()} 次）`;
        tip.appendChild(total);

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
            left = anchorX - tipW - margin;
        }
        left = Math.max(8, Math.min(left, wrapRect.width - tipW - 8));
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

    function dayAt(clientX) {
        const rect = svg.getBoundingClientRect();
        const x = (clientX - rect.left) * data.width / rect.width;
        return days.reduce((nearest, day, idx) =>
            Math.abs(day.x - x) < Math.abs(days[nearest].x - x) ? idx : nearest, 0);
    }

    svg.addEventListener('pointermove', (event) => {
        if (event.pointerType === 'mouse' && !('touch' in wrap.dataset)) show(dayAt(event.clientX));
    });
    svg.addEventListener('pointerdown', (event) => {
        if (event.pointerType === 'touch') wrap.dataset.touch = '';
    });
    svg.addEventListener('click', (event) => {
        selectedIdx = dayAt(event.clientX);
        show(selectedIdx);
    });
    svg.addEventListener('pointerleave', () => {
        if (selectedIdx >= 0) show(selectedIdx);
        else hide();
    });
    svg.addEventListener('keydown', (event) => {
        if (event.key === 'Escape') {
            selectedIdx = -1;
            hide();
            return;
        }
        let next = activeIdx < 0 ? days.length - 1 : activeIdx;
        if (event.key === 'ArrowLeft' && activeIdx >= 0) next--;
        else if (event.key === 'ArrowRight' && activeIdx >= 0) next++;
        else if (!['ArrowLeft', 'ArrowRight', 'Enter', ' '].includes(event.key)) return;
        event.preventDefault();
        selectedIdx = Math.min(days.length - 1, Math.max(0, next));
        show(selectedIdx);
    });
})();
