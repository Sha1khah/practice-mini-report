"""Decide how healthy the spacecraft is on a given day."""

# (fuel %, oxygen %, power kW): below these numbers we raise an alert.
WARN_LIMITS = (30, 40, 4)
CRITICAL_LIMITS = (15, 20, 2)


def status(fuel_pct, oxygen_pct, power_kw):
    """Return "OK", "WARN" or "CRITICAL" for one day of telemetry."""
    readings = (fuel_pct, oxygen_pct, power_kw)
    if any(r < limit for r, limit in zip(readings, CRITICAL_LIMITS)):
        return "CRITICAL"
    if any(r < limit for r, limit in zip(readings, WARN_LIMITS)):
        return "WARN"
    return "OK"
