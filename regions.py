"""
Region -> supported spoken language(s), per CALL-E's documented Phase 1
coverage (github.com/CALLE-AI/call-e-integrations README, "Supported Regions
and Languages"). Used to pick a default `locale` for the recipient when the
caller only supplies a phone number / country.

Keep this in sync if CALL-E adds regions - it's intentionally a flat table,
not a call to an external service, so it works offline and in mock mode.
"""

from typing import NamedTuple


class RegionInfo(NamedTuple):
    region: str
    languages: list[str]       # human-readable, for display
    default_locale: str        # BCP-47 locale to send to CALL-E


REGION_TABLE: dict[str, RegionInfo] = {
    "US": RegionInfo("US", ["English"], "en-US"),
    "SG": RegionInfo("SG", ["English"], "en-SG"),
    "MY": RegionInfo("MY", ["English"], "en-MY"),
    "IN": RegionInfo("IN", ["English", "Hindi", "Telugu", "Malayalam", "Tamil", "Kannada"], "en-IN"),
    "AE": RegionInfo("AE", ["English", "Arabic"], "ar-AE"),
    "AU": RegionInfo("AU", ["English"], "en-AU"),
    "CA": RegionInfo("CA", ["English"], "en-CA"),
    "GB": RegionInfo("GB", ["English"], "en-GB"),
    "VN": RegionInfo("VN", ["Vietnamese"], "vi-VN"),
    "DE": RegionInfo("DE", ["English", "German"], "de-DE"),
    "JP": RegionInfo("JP", ["Japanese"], "ja-JP"),
    "FR": RegionInfo("FR", ["French"], "fr-FR"),
    "MX": RegionInfo("MX", ["Spanish"], "es-MX"),
    "BR": RegionInfo("BR", ["Portuguese"], "pt-BR"),
    "ID": RegionInfo("ID", ["English"], "en-ID"),
    "PH": RegionInfo("PH", ["English"], "en-PH"),
    "KE": RegionInfo("KE", ["English"], "en-KE"),
}


class UnsupportedRegionError(ValueError):
    pass


def resolve_locale(region: str, preferred_locale: str | None = None) -> RegionInfo:
    """
    Look up the CALL-E-supported locale for a recipient region.
    If the caller already knows the exact locale they want (e.g. "en-IN" vs
    a Hindi variant), that's respected as long as the region is supported;
    otherwise we fall back to the region's documented default.
    """
    region = region.upper()
    info = REGION_TABLE.get(region)
    if info is None:
        raise UnsupportedRegionError(
            f"CALL-E does not currently support region '{region}'. "
            f"Supported regions: {', '.join(sorted(REGION_TABLE))}"
        )
    if preferred_locale:
        return RegionInfo(info.region, info.languages, preferred_locale)
    return info
