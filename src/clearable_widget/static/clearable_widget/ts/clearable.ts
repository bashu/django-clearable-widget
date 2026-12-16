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

    const bind = (field: HTMLInputElement): void => {
        const holder = field.parentNode;
        if (!holder) {
            return;
        }
        const helper = holder.querySelector<HTMLButtonElement>(".clear-helper");
        if (!helper || field.dataset.clearableBound) {
            return;
        }
        field.dataset.clearableBound = "true";

        helper.addEventListener("click", () => {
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
        });

        ["change", "input"].forEach((type) => {
            field.addEventListener(type, () => toggle(field, helper));
        });

        // Match the helper's visibility to the field's initial value, since
        // it otherwise stays hidden (per the "hidden" attribute in the markup)
        // until the user's first keystroke -- wrong for pre-filled fields.
        toggle(field, helper);
    };

    const clearable = (root?: ParentNode): void => {
        (root ?? document).querySelectorAll<HTMLInputElement>(".clear-holder input").forEach(bind);
    };

    const ready = (callback: () => void): void => {
        if (document.readyState === "loading") {
            document.addEventListener("DOMContentLoaded", callback);
        } else {
            callback();
        }
    };

    ready(() => clearable());

    // Exposed so consumers can (re-)bind fields added after page load, e.g.
    // a formset row inserted via AJAX: clearable(newRowElement).
    window.clearable = clearable;
})();
