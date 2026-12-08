"use client";
import { useCallback, useEffect, useId, useRef, useState } from "react";
import type { Division } from "@/lib/domain/selection";
import { en } from "@/messages/en";
export function CategoryDropdown({
  divisions,
  active,
  onChange,
  disabled,
}: {
  divisions: Division[];
  active: string;
  onChange: (id: string) => void;
  disabled: boolean;
}) {
  const [open, setOpen] = useState(false);
  const trigger = useRef<HTMLButtonElement>(null);
  const popover = useRef<HTMLDivElement>(null);
  const items = useRef<(HTMLButtonElement | null)[]>([]);
  const wasOpenOnPointerDown = useRef(false);
  const menuId = useId();
  const triggerId = `${menuId}-trigger`;
  const selected = divisions.findIndex((d) => d.id === active);
  const focusIndex = useRef(selected);
  const placeFallback = useCallback(() => {
    const el = popover.current,
      btn = trigger.current;
    if (!el || !btn || CSS.supports("position-area: block-end")) return;
    const rect = btn.getBoundingClientRect();
    el.style.left = `${rect.left}px`;
    el.style.top = `${rect.bottom + 6}px`;
    el.style.width = `${rect.width}px`;
  }, []);
  const show = (index = selected) => {
    const el = popover.current;
    if (disabled || !el) return;
    focusIndex.current = Math.max(0, index);
    placeFallback();
    if (!el.matches(":popover-open")) el.showPopover();
    setOpen(true);
    items.current[focusIndex.current]?.focus();
  };
  const close = (focus = false) => {
    const el = popover.current;
    if (el?.matches(":popover-open")) el.hidePopover();
    setOpen(false);
    if (focus) trigger.current?.focus();
  };
  useEffect(() => {
    const el = popover.current;
    if (!el) return;
    const onToggle = (event: Event) => {
      setOpen((event as ToggleEvent).newState === "open");
    };
    el.addEventListener("toggle", onToggle);
    return () => el.removeEventListener("toggle", onToggle);
  }, []);
  useEffect(() => {
    if (disabled) {
      const el = popover.current;
      if (el?.matches(":popover-open")) el.hidePopover();
    }
  }, [disabled]);
  useEffect(() => {
    focusIndex.current = Math.max(0, selected);
  }, [selected]);
  return (
    <div className="relative z-[45] mb-[7px] min-h-[54px] text-[0.625rem] tracking-[1.2px]">
      <button
        ref={trigger}
        id={triggerId}
        type="button"
        aria-label={en.category}
        aria-describedby={`${menuId}-value`}
        aria-haspopup="menu"
        aria-expanded={open && !disabled}
        aria-controls={open && !disabled ? menuId : undefined}
        disabled={disabled}
        onPointerDown={() => {
          wasOpenOnPointerDown.current =
            !!popover.current?.matches(":popover-open");
        }}
        onClick={() => {
          if (wasOpenOnPointerDown.current) {
            wasOpenOnPointerDown.current = false;
            close();
            return;
          }
          if (popover.current?.matches(":popover-open")) close();
          else show();
        }}
        onKeyDown={(event) => {
          if (event.key === "ArrowDown" || event.key === "ArrowUp") {
            event.preventDefault();
            show(event.key === "ArrowUp" ? divisions.length - 1 : selected);
          }
        }}
        className="division-trigger flex min-h-[47px] w-full cursor-pointer items-center gap-3 border border-control-border bg-control-bg px-[14px] text-left enabled:hover:border-cream disabled:cursor-default disabled:opacity-70"
      >
        <span className="text-[0.5rem] tracking-[.9px] text-muted">
          WEIGHT DIVISION
        </span>
        <span id={`${menuId}-value`} className="text-xs uppercase">
          {divisions[selected]?.label}
        </span>
        <span aria-hidden="true" className="ml-auto text-xl">
          ⌄
        </span>
      </button>
      <div
        ref={popover}
        id={menuId}
        popover="auto"
        role="menu"
        aria-labelledby={open ? triggerId : undefined}
        className="division-popover border border-panel-border max-h-[min(420px,45dvh)] overflow-y-auto overscroll-contain bg-surface-elevated p-[6px] shadow-[0_18px_45px_#0009]"
        onKeyDown={(event) => {
          const index = items.current.indexOf(
            document.activeElement as HTMLButtonElement,
          );
          let next: number | undefined;
          if (event.key === "ArrowDown") next = (index + 1) % divisions.length;
          if (event.key === "ArrowUp")
            next = (index - 1 + divisions.length) % divisions.length;
          if (event.key === "Home") next = 0;
          if (event.key === "End") next = divisions.length - 1;
          if (next !== undefined) {
            event.preventDefault();
            items.current[next]?.focus();
          }
          if (event.key === "Escape") {
            event.preventDefault();
            event.stopPropagation();
            close(true);
          }
          if (event.key === "Tab") close();
        }}
      >
        <div role="group" aria-label="Divisions">
          {divisions.map((division, index) => (
            <button
              key={division.id}
              type="button"
              role="menuitemradio"
              ref={(node) => {
                items.current[index] = node;
              }}
              tabIndex={-1}
              data-division-option={division.id}
              aria-checked={active === division.id}
              onClick={() => {
                close(true);
                if (division.id !== active) onChange(division.id);
              }}
              className="flex w-full cursor-pointer items-center gap-3 border-0 bg-transparent px-[10px] py-[15px] text-left text-[0.6875rem] tracking-[.8px] uppercase hover:bg-[#323232] focus-visible:bg-[#323232] aria-checked:bg-[#30302f]"
            >
              <span>{division.label}</span>
              <small className="ml-auto text-[0.5625rem] text-muted">
                {division.weightLb ?? "—"} LB
              </small>
              {division.id === active && (
                <span aria-hidden="true" className="text-accent">
                  ✓
                </span>
              )}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
export function CategoryHeading({ division }: { division: Division }) {
  return (
    <h1
      className="mt-2 flex flex-wrap items-baseline gap-[25px] font-display font-bold text-[clamp(2.6875rem,1.5rem+3.279vw,4.75rem)] leading-none tracking-[-1px] uppercase text-balance"
      id="division-heading"
      data-motion="category-heading"
    >
      {division.label}
      <span className="text-[1.75rem] font-normal tracking-normal text-[#b0aca6]">
        {division.weightLb ?? "—"}{" "}
        <small className="font-body text-[0.6875rem]">LB</small>
      </span>
    </h1>
  );
}
