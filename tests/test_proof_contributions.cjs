const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

test('touch selects the nearest day and keeps details visible after pointer leave', () => {
    const actions = {};
    const lines = {};
    const days = [46, 132, 218].map((x, index) => ({
        x, date: String(index + 1), totalCells: index, totalEvents: index * 2, items: [],
    }));
    const svg = {
        addEventListener(event, fn) { actions[event] = fn; },
        getBoundingClientRect() { return {left: 20, width: 290}; },
    };
    const guide = {
        setAttribute(key, value) { lines[key] = value; },
        removeAttribute(key) { delete lines[key]; },
    };
    const details = {};
    const tip = {hidden: true, style: {}, appendChild(element) {
        details[element.className] = element.textContent;
    }};
    const wrap = {
        dataset: {chart: JSON.stringify({width: 580, days})},
        getBoundingClientRect() { return {left: 20, width: 290}; },
        querySelector(selector) {
            return {'.contrib-chart': svg, '.chart-guide': guide, '.chart-tooltip': tip}[selector];
        },
    };
    vm.runInNewContext(readFileSync(join(__dirname, '../proof/contributions.js'), 'utf8'), {
        document: {querySelector: () => wrap, createElement: () => ({})},
        window: {matchMedia: () => ({matches: true})},
    });

    actions.pointermove({pointerType: 'touch', clientX: 88});
    assert.equal(tip.hidden, true);
    actions.click({clientX: 88});
    actions.pointerleave();
    assert.equal(tip.hidden, false);
    assert.equal(lines.x1, '132');
    assert.equal(details['chart-tip-total'], '当日总计 1 格（2 次）');
    actions.click({clientX: 140});
    assert.equal(lines.x1, '218');
    actions.keydown({key: 'ArrowLeft', preventDefault() {}});
    assert.equal(lines.x1, '132');
    actions.keydown({key: 'ArrowLeft', preventDefault() {}});
    assert.equal(details['chart-tip-total'], '当日总计 0 格（0 次）');
    actions.keydown({key: 'Escape'});
    assert.equal(tip.hidden, true);
});
