"""Verified Python reference implementations for ToolGallery formula guides.
Live calculators: https://toolgallery.pages.dev/
"""
import math


def monthly_mortgage_payment(principal: float, annual_rate_pct: float, years: int) -> float:
    """Standard fixed-rate amortization formula: M = P * [r(1+r)^n] / [(1+r)^n - 1]."""
    n = years * 12
    r = (annual_rate_pct / 100.0) / 12.0
    if r == 0:
        return principal / n
    factor = (1 + r) ** n
    return principal * (r * factor) / (factor - 1)


def cagr(start_value: float, end_value: float, years: float) -> float:
    """Compound Annual Growth Rate: (End / Start)^(1/n) - 1."""
    return (end_value / start_value) ** (1.0 / years) - 1.0


def saas_ltv(arpa_monthly: float, gross_margin_pct: float, monthly_churn_pct: float) -> float:
    """SaaS Customer Lifetime Value: (ARPA * Gross Margin) / Monthly Churn."""
    return (arpa_monthly * (gross_margin_pct / 100.0)) / (monthly_churn_pct / 100.0)


def wcag_relative_luminance(r: int, g: int, b: int) -> float:
    """WCAG 2.1 relative luminance for 8-bit sRGB channels (0-255)."""
    def chan(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def wcag_contrast_ratio(rgb1: tuple[int, int, int], rgb2: tuple[int, int, int]) -> float:
    """WCAG 2.1 contrast ratio: (L1 + 0.05) / (L2 + 0.05)."""
    l1 = wcag_relative_luminance(*rgb1)
    l2 = wcag_relative_luminance(*rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def base64_encoded_length(raw_bytes: int) -> int:
    """Exact Base64 output length with '=' padding: 4 * ceil(n / 3)."""
    return 4 * math.ceil(raw_bytes / 3)


if __name__ == "__main__":
    print(f"Mortgage ($300k, 6.5%, 30y): ${monthly_mortgage_payment(300000, 6.5, 30):,.2f}/mo")
    print(f"CAGR ($10k -> $25k, 5y): {cagr(10000, 25000, 5)*100:.2f}%")
    print(f"SaaS LTV ($99/mo, 80% GM, 3% churn): ${saas_ltv(99, 80, 3):,.2f}")
    print(f"WCAG Contrast (#000000 vs #FFFFFF): {wcag_contrast_ratio((0,0,0),(255,255,255)):.2f}:1")
    print(f"Base64 Length (100 bytes): {base64_encoded_length(100)} chars")
