def get_target_total_from_discount_pct(original_total: float, discount_pct: float) -> float:
    if original_total <= 0:
        return 0.0
    return round(max(0.0, original_total * (1 - discount_pct / 100.0)), 2)


def get_discount_pct_from_target_total(original_total: float, target_total: float) -> float:
    if original_total <= 0:
        return 0.0
    if target_total >= original_total:
        return 0.0
    return round(max(0.0, min(100.0, (1 - target_total / original_total) * 100.0)), 1)


def resolve_summary_inputs(original_total: float, target_total: float | None = None, discount_pct: float | None = None) -> tuple[float, float]:
    if target_total is not None:
        target_total = max(0.0, target_total)
        discount_pct = get_discount_pct_from_target_total(original_total, target_total)
        return round(target_total, 2), discount_pct

    if discount_pct is None:
        discount_pct = 0.0
    discount_pct = max(0.0, min(100.0, discount_pct))
    target_total = get_target_total_from_discount_pct(original_total, discount_pct)
    return target_total, round(discount_pct, 1)


def get_unit_net_from_row(row: dict) -> float:
    price = float(row.get("price", 0.0))
    qty = int(row.get("qty", 0))
    if qty <= 0:
        return 0.0

    if row.get("mode") == "Target amount":
        target_net = float(row.get("target_net", price))
        return target_net / qty

    discount_pct = float(row.get("discount_pct", 0.0))
    return price * (1 - discount_pct / 100.0)


def get_line_total_from_row(row: dict) -> float:
    qty = int(row.get("qty", 0))
    unit_net = get_unit_net_from_row(row)
    return unit_net * qty
