// MG-SCR-DRAFT-001 — Batch Rename Selected Layers (DRAFT — UNTESTED)
// ⚠️ DESKTOP ONLY: Requires Adobe After Effects on Windows or macOS.
// ⚠️ STATUS: draft. Syntax-checked outside AE only; NOT yet run inside
//    After Effects. Do not claim compatibility until the Test record in
//    the companion .md doc is filled after a real in-AE run.
//
// Purpose: rename selected layers in the active comp to
//          "<prefix>_<NNN>" in top-to-bottom timeline order.
// ES3-safe by design (ExtendScript): no let/const, no arrow functions,
// no template literals, no modules.

(function () {
    if (typeof app === "undefined" || !app.project) {
        return; // Not inside After Effects — nothing to do (keeps linters quiet).
    }

    var comp = app.project.activeItem;
    if (!comp || !(comp instanceof CompItem)) {
        alert("MG-SCR-DRAFT-001: افتح كومب نشطاً أولاً (Open an active comp first).");
        return;
    }

    var selected = comp.selectedLayers;
    if (!selected || selected.length === 0) {
        alert("MG-SCR-DRAFT-001: حدّد طبقة واحدة على الأقل (Select at least one layer).");
        return;
    }

    var prefix = "MG_LAYER";
    var pad = 3;

    function padNumber(n, width) {
        var s = String(n);
        while (s.length < width) { s = "0" + s; }
        return s;
    }

    app.beginUndoGroup("MG-SCR-DRAFT-001 Batch Rename");
    try {
        for (var i = 0; i < selected.length; i++) {
            // selectedLayers order follows the timeline (top -> bottom).
            selected[i].name = prefix + "_" + padNumber(i + 1, pad);
        }
    } catch (e) {
        app.endUndoGroup();
        alert("MG-SCR-DRAFT-001: توقف عند الطبقة " + (i + 1) + " — " + e.toString());
        return;
    }
    app.endUndoGroup();
})();
