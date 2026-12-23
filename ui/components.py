"""Small reusable UI helpers."""
import customtkinter as ctk


def normalize_font_weight(weight):
    # Tk accepts only normal and bold font weights. Map common design-system
    # names before they reach Tk so widget creation cannot fail in callbacks.
    if not isinstance(weight, str):
        raise ValueError("Font weight must be a string")
    weight = {"medium": "normal", "semibold": "bold"}.get(weight.lower(), weight.lower())
    if weight not in {"normal", "bold"}:
        raise ValueError("Font weight must be normal, medium, semibold, or bold")
    return weight


def make_label(parent, text, size=14, weight="normal", **kwargs):
    weight = normalize_font_weight(weight)
    return ctk.CTkLabel(parent, text=text, font=ctk.CTkFont(size=size, weight=weight), **kwargs)
