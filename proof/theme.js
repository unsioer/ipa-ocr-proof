(() => {
    const key = 'ipa-ocr-proof.theme';
    const modes = ['auto', 'light', 'dark'];
    const system = matchMedia('(prefers-color-scheme: dark)');
    function apply(value) {
        const mode = modes.includes(value) ? value : 'auto';
        document.documentElement.dataset.theme = mode;
        document.documentElement.dataset.scheme = mode === 'auto' ? (system.matches ? 'dark' : 'light') : mode;
        const select = document.getElementById('theme-mode');
        if (select) select.value = mode;
    }
    function restore() {
        try { apply(localStorage.getItem(key)); }
        catch { apply('auto'); }
    }
    restore();
    system.addEventListener('change', () => apply(document.documentElement.dataset.theme));
    document.addEventListener('DOMContentLoaded', () => {
        const select = document.getElementById('theme-mode');
        if (!select) return;
        select.value = document.documentElement.dataset.theme;
        select.addEventListener('change', () => {
            apply(select.value);
            try { localStorage.setItem(key, select.value); }
            catch { /* The selection still applies to this page. */ }
        });
    });
    window.addEventListener('storage', event => {
        if (event.key === key || event.key === null) restore();
    });
    window.addEventListener('pageshow', event => { if (event.persisted) restore(); });
})();
