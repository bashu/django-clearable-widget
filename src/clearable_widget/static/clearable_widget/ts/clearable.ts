// js/clearable.js is compiled from ts/clearable.ts: edit the TypeScript and
// run `just tsc`; do not edit the generated JavaScript by hand.

// Declares the global this script exposes, so `window.clearable = ...` is
// type-checked. Type-only: erased from the compiled output.
interface Window {
    clearable: (root?: ParentNode) => void;
}

(() => {
    const editable = (field: HTMLInputElement): boolean => !field.readOnly && !field.disabled;

    const toggle = (field: HTMLInputElement, helper: HTMLButtonElement): void => {
        helper.hidden = !field.value || !editable(field);
    };

    const clear = (field: HTMLInputElement, helper: HTMLButtonElement): void => {
        // The field may have become readonly or disabled since the last toggle.
        if (!editable(field)) {
            toggle(field, helper);
            return;
        }
        helper.hidden = true;
        field.value = "";
        field.focus();
        // As for a user edit, so listeners on the field see the new value;
        // cleared.clearable last, after they have run. All bubble, so they
        // also reach the form, and the document when there is no form.
        field.dispatchEvent(new Event("input", { bubbles: true }));
        field.dispatchEvent(new Event("change", { bubbles: true }));
        field.dispatchEvent(
            new CustomEvent<HTMLInputElement>("cleared.clearable", {
                detail: field,
                bubbles: true,
            }),
        );
    };

    const handleEdit = (event: Event): void => {
        if (!(event.target instanceof HTMLInputElement)) {
            return;
        }
        // Only the holder's own field: a cloned formset row renames it, so it
        // is found by its place in the holder, not by its name.
        const holder = event.target.closest(".clear-holder");
        const helper = holder?.querySelector<HTMLButtonElement>(".clear-helper");
        if (helper && holder?.querySelector("input") === event.target) {
            toggle(event.target, helper);
        }
    };

    const handleClick = (event: Event): void => {
        if (!(event.target instanceof Element)) {
            return;
        }
        const helper = event.target.closest<HTMLButtonElement>(".clear-helper");
        const field = helper?.closest(".clear-holder")?.querySelector("input");
        if (helper && field) {
            clear(field, helper);
        }
    };

    const clearable = (root?: ParentNode): void => {
        const scope = root ?? document;
        const holders = Array.from(scope.querySelectorAll(".clear-holder"));
        if (scope instanceof Element && scope.matches(".clear-holder")) {
            holders.push(scope);
        }
        holders.forEach((holder) => {
            const field = holder.querySelector("input");
            const helper = holder.querySelector<HTMLButtonElement>(".clear-helper");
            if (field && helper) {
                toggle(field, helper);
            }
        });
    };

    const ready = (callback: () => void): void => {
        if (document.readyState === "loading") {
            document.addEventListener("DOMContentLoaded", callback);
        } else {
            callback();
        }
    };

    // Listen on the document rather than on each field and control, so fields
    // added after page load (cloned formset rows, ajax) work without binding.
    ["input", "change"].forEach((type) => document.addEventListener(type, handleEdit));
    document.addEventListener("click", handleClick);

    // Show the control of pre-filled fields: the markup renders it hidden.
    ready(() => clearable());

    // Exposed for pages that set a field's value from a script, which fires no
    // input event, e.g. window.clearable(row) after filling in a row.
    window.clearable = clearable;
})();
