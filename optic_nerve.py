# =================================================================
# optic_nerve.py — PRANA SPECTRAL LEDGER (The Optic Nerve) v1.3
# © 2026 Antony Iliev Velkov 
# "Blockchain Prism" — visualizes the market as a continuous light beam
# =================================================================
import hashlib
import numpy as np
from collections import deque
from typing import Dict, Any, List

def clamp(val: float, min_val: float = 0.0, max_val: float = 1.0) -> float:
    """Safeguard boundary enforcement for spectral values."""
    return max(min_val, min(max_val, float(val)))


class PhotonBlock:
    def __init__(self, index: int, market_data: Dict[str, Any], previous_sig: str):
        self.index = index
        self.timestamp = market_data.get("ts", 0)
        self.previous_sig = previous_sig

        # Core spectral properties
        self.wavelength = self._calc_wavelength(market_data)
        self.entropy = market_data.get("system", {}).get("entropy", 0.5)
        self.prism_layers = self._calc_prism_layers(market_data)

        # Generate unique photon footprint (signature)
        self.signature = self.emit_photon_hash()

    def _calc_wavelength(self, data: Dict[str, Any]) -> float:
        """Converts emotion + market impulse into a wavelength (nm)."""
        flavor = data.get("lingual_flavor", {})
        charge = flavor.get("emotional_charge", 0.0)

        # Base wavelength derived from the system's emotional charge
        base_nm = 550 - (charge * 150)

        # Add influence from current systemic volatility
        volatility = data.get("system", {}).get("entropy", 0.5) * 80
        impulse_shift = volatility if volatility > 0 else 0

        # Quantum jitter derived from hashing the current state
        raw_hash = hashlib.sha256(str(data).encode()).hexdigest()
        quantum_jitter = (int(raw_hash[:4], 16) % 30) - 15

        return clamp(base_nm + impulse_shift + quantum_jitter, 300.0, 1000.0)

    def _calc_prism_layers(self, data: Dict[str, Any]) -> int:
        """Counts how many different 'layers' exist in the current market state."""
        layers = 1  # Base layer (broad market)

        prices = data.get("prices", {})
        if len(prices) > 5:
            layers += 1  # Altcoin layer
        if "ethereum" in prices or "eth" in prices:
            layers += 1  # Ethereum ecosystem layer
        if data.get("onchain") or data.get("volume", 0) > 0:
            layers += 1  # On-chain / liquidity layer

        return layers

    def emit_photon_hash(self) -> str:
        """The light footprint (signature) of the block."""
        sig_base = f"{self.previous_sig}_{self.wavelength:.1f}_{self.entropy:.3f}_{self.prism_layers}_{self.timestamp}"
        return hashlib.sha3_256(sig_base.encode()).hexdigest()


class OpticNerve:
    def __init__(self):
        self.chain: List[PhotonBlock] = []
        self.genesis_sig = "0" * 64
        self.blindness_level = 0.0
        self.spectral_memory = deque(maxlen=15)   # Memory of the last 15 wavelengths

    def absorb_light(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Main method — the eye absorbs the current market state."""
        prev_sig = self.chain[-1].signature if self.chain else self.genesis_sig

        photon = PhotonBlock(len(self.chain), state, prev_sig)
        self.chain.append(photon)
        self.spectral_memory.append(photon.wavelength)

        # Limit ledger size to prevent memory leaks
        if len(self.chain) > 1000:
            self.chain.pop(0)

        # Refraction Shock (Detecting sudden market shifts)
        refraction_shock = 0.0
        if len(self.chain) >= 2:
            prev_photon = self.chain[-2]
            color_shift = abs(photon.wavelength - prev_photon.wavelength)
            if color_shift > 70:
                refraction_shock = clamp(color_shift / 250.0, 0.0, 1.0)
                state["narrative_override"] = f"👁️ SHARP REFRACTION: {color_shift:.1f}nm SHIFT!"

        # Spectral Blindness (Overexposure to extreme UV/IR)
        if photon.wavelength < 380 or photon.wavelength > 750:
            self.blindness_level = clamp(self.blindness_level + 0.18, 0.0, 1.0)
        else:
            # Faster recovery when in the stable Green/Yellow spectrum
            recovery = 0.14 if 500 <= photon.wavelength <= 600 else 0.06
            self.blindness_level = clamp(self.blindness_level - recovery, 0.0, 1.0)

        # Prism Effect (Information overload diffusion)
        prism_diffusion = photon.prism_layers * 0.085
        if prism_diffusion > 0.35:
            state.setdefault("system", {})["entropy"] = clamp(
                state.get("system", {}).get("entropy", 0) + prism_diffusion * 0.25
            )

        # Record to state
        avg_wavelength = np.mean(self.spectral_memory) if self.spectral_memory else photon.wavelength

        state["optic_nerve"] = {
            "current_wavelength": round(photon.wavelength, 1),
            "avg_wavelength": round(avg_wavelength, 1),
            "refraction_shock": round(refraction_shock, 3),
            "blindness": round(self.blindness_level, 3),
            "prism_layers": photon.prism_layers,
            "color_spectrum": self._get_color_name(photon.wavelength)
        }

        # Systemic Influence (Trigger biological responses)
        sys = state.setdefault("system", {})
        shadow = state.setdefault("shadow", {})

        # Sharp refraction causes immediate stress spike
        if refraction_shock > 0.25:
            sys["stress"] = clamp(sys.get("stress", 0) + refraction_shock * 0.55)

        # High blindness lets the subconscious "Shadow" take over
        if self.blindness_level > 0.65:
            shadow["shadow_fear"] = clamp(shadow.get("shadow_fear", 0) + 0.22)

        return state

    def _get_color_name(self, nm: float) -> str:
        if nm < 380: return "DEEP UV (Invisible Panic)"
        elif nm < 450: return "VIOLET"
        elif nm < 500: return "BLUE"
        elif nm < 550: return "GREEN (Harmony)"
        elif nm < 600: return "YELLOW"
        elif nm < 650: return "ORANGE"
        elif nm < 750: return "RED (Bleeding)"
        else: return "DEEP IR (Hidden Threat)"


# Global instance for easy importing
optic_nerve = OpticNerve()

def apply_optic_layer(state: Dict[str, Any]) -> Dict[str, Any]:
    return optic_nerve.absorb_light(state)
