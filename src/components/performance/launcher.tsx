"use client";
import {
  Component,
  lazy,
  Suspense,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
const Panel = lazy(() => import("./panel"));
class PanelBoundary extends Component<
  { children: ReactNode; onClose(): void },
  { failed: boolean }
> {
  state = { failed: false };
  static getDerivedStateFromError() {
    return { failed: true };
  }
  componentDidCatch() {
    window.__ufcPerf?.stop();
  }
  render() {
    return this.state.failed ? (
      <div
        role="alert"
        className="fixed top-4 right-4 z-[100] border border-line bg-surface p-4 text-sm"
      >
        Diagnostics unavailable.{" "}
        <button
          className="cursor-pointer underline"
          onClick={this.props.onClose}
        >
          Close
        </button>
      </div>
    ) : (
      this.props.children
    );
  }
}
export function PerformanceLauncher() {
  const [open, setOpen] = useState(false);
  const anchorRef = useRef<HTMLSpanElement>(null);
  const menuRef = useRef<HTMLDivElement>(null);
  const menuButton = useRef<HTMLButtonElement>(null);
  const previousFocus = useRef<HTMLElement | null>(null);
  useEffect(() => {
    const context = (event: MouseEvent) => {
      const target = event.target;
      if (!(target instanceof Element) || !target.closest("main")) return;
      if (
        getSelection()?.toString() ||
        target.closest(
          "a, img, svg, canvas, video, button, input, textarea, select, [role=button], [contenteditable], [data-performance-ui]",
        )
      )
        return;
      // Only layout backgrounds, not text, are eligible.
      if (
        Array.from(target.childNodes).some(
          (node) =>
            node.nodeType === Node.TEXT_NODE && node.textContent?.trim(),
        )
      )
        return;
      event.preventDefault();
      previousFocus.current = document.activeElement as HTMLElement;
      const anchor = anchorRef.current;
      const menu = menuRef.current;
      if (!anchor || !menu) return;
      anchor.style.left = `${event.clientX}px`;
      anchor.style.top = `${event.clientY}px`;
      if (!CSS.supports("position-area: block-end")) {
        menu.style.left = `${Math.max(8, Math.min(event.clientX, innerWidth - 220))}px`;
        menu.style.top = `${Math.max(8, Math.min(event.clientY, innerHeight - 56))}px`;
      }
      if (menu.matches(":popover-open")) menu.hidePopover();
      menu.showPopover();
    };
    const key = (event: KeyboardEvent) => {
      if (event.altKey && event.shiftKey && event.key.toLowerCase() === "d") {
        event.preventDefault();
        previousFocus.current = document.activeElement as HTMLElement;
        setOpen((current) => !current);
      }
    };
    document.addEventListener("contextmenu", context);
    document.addEventListener("keydown", key);
    return () => {
      document.removeEventListener("contextmenu", context);
      document.removeEventListener("keydown", key);
    };
  }, []);
  useEffect(() => {
    const menu = menuRef.current;
    if (!menu) return;
    const onToggle = (event: Event) => {
      if ((event as ToggleEvent).newState === "open") {
        menuButton.current?.focus();
      }
    };
    menu.addEventListener("toggle", onToggle);
    return () => menu.removeEventListener("toggle", onToggle);
  }, []);
  return (
    <>
      <span ref={anchorRef} className="context-anchor" aria-hidden="true" />
      <div
        ref={menuRef}
        popover="auto"
        data-performance-ui
        data-performance-menu
        role="menu"
        aria-label="Page diagnostics"
        className="context-popover w-[212px] border border-line bg-surface p-1 text-[0.8125rem] text-cream shadow-xl"
        onKeyDown={(event) => {
          if (event.key === "Escape") {
            event.stopPropagation();
            menuRef.current?.hidePopover();
            previousFocus.current?.focus({ preventScroll: true });
          }
        }}
      >
        <button
          ref={menuButton}
          type="button"
          role="menuitem"
          className="w-full cursor-pointer px-3 py-2 text-left hover:bg-[#323232]"
          onClick={() => {
            menuRef.current?.hidePopover();
            setOpen(true);
          }}
        >
          Stats for nerds
        </button>
      </div>
      {open && (
        <PanelBoundary onClose={() => setOpen(false)}>
          <Suspense
            fallback={
              <div
                className="fixed top-4 right-4 z-[100] bg-surface p-4"
                role="status"
              >
                Loading diagnostics…
              </div>
            }
          >
            <Panel
              onClose={() => {
                setOpen(false);
                previousFocus.current?.focus({ preventScroll: true });
              }}
            />
          </Suspense>
        </PanelBoundary>
      )}
    </>
  );
}
