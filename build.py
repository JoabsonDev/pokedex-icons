"""
Pokédex Icons — SVG & CSS Library Builder (1:1 Prototype-Faithful Edition)
Generates crisp 24x24 SVGs in ./svg/ matched pixel-for-pixel against the prototype
and compiles ./css/pokedex-icons.css from them as a single source of truth.
"""

from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
SVG_DIR = ROOT / "svg"
CSS_DIR = ROOT / "css"
DIST_DIR = ROOT / "dist"
SVG_DIR.mkdir(exist_ok=True)
CSS_DIR.mkdir(exist_ok=True)
DIST_DIR.mkdir(exist_ok=True)

ICONS = {
    # === Brand & Decorative ===
    "pokeball": {
        "mode": "color",
        "category": "Brand",
        "label": "Pokéball Logo",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="10.2" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/>
  <path d="M1.8 12A10.2 10.2 0 0 1 22.2 12H1.8Z" fill="#E53935" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/>
  <line x1="1.8" y1="12" x2="22.2" y2="12" stroke="#1E293B" stroke-width="2"/>
  <circle cx="12" cy="12" r="3.4" fill="#FFFFFF" stroke="#1E293B" stroke-width="2"/>
  <circle cx="12" cy="12" r="1.2" fill="#1E293B"/>
</svg>"""
    },
    "pokeball-watermark": {
        "mode": "mask",
        "category": "Brand",
        "label": "Pokéball Watermark",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 200 200" fill="none">
  <path d="M4.63 89A96 96 0 0 1 195.37 89L133.23 89A35 35 0 0 0 66.77 89Z" fill="#000000"/>
  <path d="M195.37 111A96 96 0 0 1 4.63 111L66.77 111A35 35 0 0 0 133.23 111Z" fill="#000000"/>
  <circle cx="100" cy="100" r="21" fill="#000000"/>
</svg>"""
    },

    # === Pokémon Type Icons (Semantic PokéAPI names — all 18 official types) ===
    "type-grass": {
        "mode": "color",
        "category": "Tipos",
        "label": "Grass (Planta)",
        # Plump leaf with flat-top/vertical-right corner tip, full rounded belly, thin steep stem, and tapered white inner vein
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M20.4 3.1C15.1 2.8 9.2 4.5 6.6 8.4C4.5 11.5 4.8 15.5 7.2 17.8L5.7 21.1C5.5 21.5 5.8 21.9 6.2 21.9C6.5 21.9 6.8 21.7 6.9 21.4L8.2 18.6C10.9 20.1 14.8 19.7 17.5 17.0C20.2 14.3 20.8 9.3 20.4 3.1Z" fill="#178A3D"/>
  <path d="M8.0 17.4C9.5 13.7 12.6 10.6 16.7 8.1C13.6 11.2 11.2 14.2 9.4 17.8C8.8 18.2 7.8 17.9 8.0 17.4Z" fill="#DCFCE7"/>
</svg>"""
    },
    "type-fire": {
        "mode": "color",
        "category": "Tipos",
        "label": "Fire (Fogo)",
        # 3-tongue vibrant flame with clean inverted inner teardrop cutout
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12.3 2.2C12.3 2.2 16.0 5.5 16.4 9.2C17.2 8.4 17.7 7.3 17.9 6.4C19.6 8.6 20.2 11.5 19.6 14.4C18.8 18.2 15.7 21.2 11.9 21.2C7.8 21.2 4.6 17.9 4.6 13.8C4.6 10.2 6.8 7.4 8.2 6.2C8.1 7.9 9.0 9.1 9.7 8.8C10.3 8.5 9.8 4.8 12.3 2.2Z" fill="#F26318"/>
  <path d="M12.0 20.4C13.9 20.4 15.1 18.9 15.1 17.1C15.1 15.2 13.4 13.4 12.1 12.1C11.1 13.5 9.3 15.2 9.3 17.1C9.3 18.9 10.4 20.4 12.0 20.4Z" fill="#FFFFFF"/>
</svg>"""
    },
    "type-fire-circle": {
        "mode": "color",
        "category": "Tipos",
        "label": "Fire Circle (Fogo — Card)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="10.2" fill="#EA580C"/>
  <path d="M12.4 5.2C12.4 5.2 16.6 8.4 16.6 13.0C16.6 15.9 14.5 18.3 11.9 18.3C9.3 18.3 7.4 16.0 7.4 13.2C7.4 11.0 8.6 9.3 9.7 8.4C9.6 9.6 10.3 10.4 10.9 10.1C11.3 9.9 11.0 7.2 12.4 5.2Z" fill="#FFFFFF"/>
</svg>"""
    },
    "type-water": {
        "mode": "color",
        "category": "Tipos",
        "label": "Water (Água)",
        # Plump rounded blue teardrop with curved left specular highlight
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 2.4C12 2.4 5.0 9.9 5.0 14.9C5.0 18.8 8.1 21.6 12 21.6C15.9 21.6 19.0 18.8 19.0 14.9C19.0 9.9 12 2.4 12 2.4Z" fill="#0E76D1"/>
  <path d="M8.5 13.8C8.3 16.1 9.5 18.0 11.3 18.6" stroke="#BAE6FD" stroke-width="1.9" stroke-linecap="round"/>
</svg>"""
    },
    "type-electric": {
        "mode": "color",
        "category": "Tipos",
        "label": "Electric (Elétrico)",
        # Chunky wide golden lightning bolt matching 4x zoom
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M8.6 2.6H16.6L13.3 10.1H18.9L8.7 21.6L11.4 13.2H5.6L8.6 2.6Z" fill="#EAB308"/>
</svg>"""
    },
    "type-ghost": {
        "mode": "color",
        "category": "Tipos",
        "label": "Ghost (Fantasma)",
        # Exact 4x-zoomed purple dome ghost with stubby side arms, tall oval white eyes, and 2 distinct square-rounded bottom legs
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 3.0C7.5 3.0 4.5 6.4 4.5 11.2V12.4C3.3 12.8 2.6 13.7 2.8 14.8C3.0 15.8 3.9 16.4 5.0 16.4H5.6V19.6C5.6 20.4 6.2 21.0 7.0 21.0H7.8C8.5 21.0 9.0 20.5 9.2 19.8C10.0 20.2 11.0 20.4 12.0 20.4C13.0 20.4 14.0 20.2 14.8 19.8C15.0 20.5 15.5 21.0 16.2 21.0H17.0C17.8 21.0 18.4 20.4 18.4 19.6V16.4H19.0C20.1 16.4 21.0 15.8 21.2 14.8C21.4 13.7 20.7 12.8 19.5 12.4V11.2C19.5 6.4 16.5 3.0 12 3.0Z" fill="#6E2BBF"/>
  <ellipse cx="9.3" cy="11.2" rx="1.95" ry="2.35" fill="#FFFFFF"/>
  <ellipse cx="14.7" cy="11.2" rx="1.95" ry="2.35" fill="#FFFFFF"/>
</svg>"""
    },
    "type-ice": {
        "mode": "color",
        "category": "Tipos",
        "label": "Ice (Gelo)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 2.4V21.6M3.7 7.2L20.3 16.8M20.3 7.2L3.7 16.8" stroke="#157AA8" stroke-width="2.1" stroke-linecap="round"/>
  <path d="M9.5 4.8L12 7.2L14.5 4.8M9.5 19.2L12 16.8L14.5 19.2M5.0 10.6L7.6 9.5L6.8 6.8M19.0 13.4L16.4 14.5L17.2 17.2M17.2 6.8L16.4 9.5L19.0 10.6M6.8 17.2L7.6 14.5L5.0 13.4" stroke="#157AA8" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="12" cy="12" r="2.0" fill="#CFFAFE" stroke="#157AA8" stroke-width="1.7"/>
</svg>"""
    },
    "type-steel": {
        "mode": "color",
        "category": "Tipos",
        "label": "Steel (Aço)",
        # Chunky 6-point gear-star with round center hole
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 2.5L14.7 6.3L19.3 6.2L17.6 10.6L20.6 14.2L16.3 16.1L16.2 20.8L12 18.6L7.8 20.8L7.7 16.1L3.4 14.2L6.4 10.6L4.7 6.2L9.3 6.3L12 2.5Z" fill="#4B6078"/>
  <circle cx="12" cy="12" r="3.4" fill="#DCE4EE"/>
</svg>"""
    },
    "type-fairy": {
        "mode": "color",
        "category": "Tipos",
        "label": "Fairy (Fada)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 2.5L15.0 8.5L21.5 9.4L16.8 14.0L17.9 20.5L12 17.4L6.1 20.5L7.2 14.0L2.5 9.4L9.0 8.5L12 2.5Z" fill="#B523A8"/>
</svg>"""
    },
    "type-dark": {
        "mode": "color",
        "category": "Tipos",
        "label": "Dark (Noturno)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="10.2" fill="#33241D"/>
  <path d="M14.8 16.0C11.4 16.0 8.8 13.4 8.8 10.0C8.8 8.5 9.3 7.1 10.2 6.0C7.2 6.6 5.2 9.2 5.2 12.2C5.2 15.8 8.1 18.6 11.7 18.6C14.3 18.6 16.5 17.0 17.5 14.8C16.7 15.6 15.8 16.0 14.8 16.0Z" fill="#FFFFFF"/>
</svg>"""
    },
    "type-ground": {
        "mode": "color",
        "category": "Tipos",
        "label": "Ground (Terra)",
        # Warm brown circle with 3 crisp white jagged mountain peaks
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="10.2" fill="#985A26"/>
  <path d="M4.8 16.6L8.0 10.8L9.6 12.8L12.0 7.4L14.6 12.6L16.2 10.4L19.2 16.6H4.8Z" fill="#FFFFFF"/>
</svg>"""
    },
    "type-bug": {
        "mode": "color",
        "category": "Tipos",
        "label": "Bug (Inseto)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M9.0 3.8C9.6 4.8 10.3 5.8 10.7 6.8M15.0 3.8C14.4 4.8 13.7 5.8 13.3 6.8" stroke="#4B7A16" stroke-width="1.9" stroke-linecap="round"/>
  <circle cx="12" cy="7.6" r="2.8" fill="#4B7A16"/>
  <ellipse cx="12" cy="14.6" rx="5.2" ry="6.0" fill="#4B7A16"/>
  <path d="M12 9.0V20.4" stroke="#D9F99D" stroke-width="1.5"/>
  <path d="M4.4 10.6C5.6 10.6 6.4 11.2 7.2 11.8M19.6 10.6C18.4 10.6 17.6 11.2 16.8 11.8M3.8 14.6H7.0M17.0 14.6H20.2M4.8 18.6C5.8 18.2 6.6 17.8 7.5 17.4M19.2 18.6C18.2 18.2 17.4 17.8 16.5 17.4" stroke="#4B7A16" stroke-width="1.9" stroke-linecap="round"/>
</svg>"""
    },
    "type-normal": {
        "mode": "color",
        "category": "Tipos",
        "label": "Normal",
        # Clean concentric ring badge matching classic Pokémon Normal emblem
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="9.4" fill="#64748B"/>
  <circle cx="12" cy="12" r="5.6" fill="#F1F5F9"/>
  <circle cx="12" cy="12" r="3.0" fill="#64748B"/>
</svg>"""
    },
    "type-poison": {
        "mode": "color",
        "category": "Tipos",
        "label": "Poison (Veneno)",
        # Toxic purple bubbling orb emblem with crisp pale lavender bubbles
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 3.0C7.0 3.0 3.0 6.8 3.0 11.6C3.0 14.6 4.7 17.1 7.2 18.5C7.6 20.0 9.0 21.0 10.6 21.0C11.6 21.0 12.5 20.6 13.1 19.9C13.7 20.4 14.4 20.7 15.3 20.7C16.9 20.7 18.2 19.5 18.4 17.9C20.0 16.4 21.0 14.1 21.0 11.6C21.0 6.8 17.0 3.0 12 3.0Z" fill="#9333EA"/>
  <circle cx="9.2" cy="10.8" r="2.2" fill="#F3E8FF"/>
  <circle cx="15.0" cy="12.6" r="1.7" fill="#F3E8FF"/>
  <circle cx="13.4" cy="7.6" r="1.2" fill="#F3E8FF"/>
</svg>"""
    },
    "type-flying": {
        "mode": "color",
        "category": "Tipos",
        "label": "Flying (Voador)",
        # Sweeping sky-blue stylized wing with feather cuts
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M20.8 4.2C15.2 4.4 9.5 7.2 5.4 11.8C4.0 13.4 3.2 15.2 3.2 17.2C3.2 18.7 4.4 19.8 5.9 19.8C8.6 19.8 11.6 18.7 14.4 17.0L11.8 15.6C14.1 15.0 16.4 13.8 18.2 12.1L15.4 11.2C17.8 9.8 19.8 7.4 20.8 4.2Z" fill="#0284C7"/>
  <path d="M7.2 16.2C9.5 13.2 12.6 10.6 16.4 8.6" stroke="#E0F2FE" stroke-width="1.8" stroke-linecap="round"/>
</svg>"""
    },
    "type-fighting": {
        "mode": "color",
        "category": "Tipos",
        "label": "Fighting (Lutador)",
        # Bold crimson clenched fist emblem
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <rect x="4.6" y="6.8" width="14.8" height="10.4" rx="4.2" fill="#DC2626"/>
  <rect x="7.4" y="15.8" width="9.2" height="4.8" rx="2.0" fill="#DC2626"/>
  <circle cx="7.2" cy="7.2" r="2.1" fill="#DC2626"/>
  <circle cx="10.4" cy="6.2" r="2.2" fill="#DC2626"/>
  <circle cx="13.8" cy="6.2" r="2.2" fill="#DC2626"/>
  <circle cx="17.0" cy="7.2" r="2.1" fill="#DC2626"/>
  <path d="M8.8 6.4V10.4M12.0 5.8V10.4M15.2 6.4V10.4" stroke="#FEE2E2" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M8.6 11.6H15.2C16.1 11.6 16.8 12.3 16.8 13.2C16.8 14.1 16.1 14.8 15.2 14.8H11.6" stroke="#FEE2E2" stroke-width="1.6" stroke-linecap="round"/>
</svg>"""
    },
    "type-psychic": {
        "mode": "color",
        "category": "Tipos",
        "label": "Psychic (Psíquico)",
        # Mystic pink concentric eye / hypnotic wave
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M2.4 12C4.6 7.4 8.0 5.0 12 5.0C16.0 5.0 19.4 7.4 21.6 12C19.4 16.6 16.0 19.0 12 19.0C8.0 19.0 4.6 16.6 2.4 12Z" fill="#DB2777"/>
  <circle cx="12" cy="12" r="4.6" fill="#FCE7F3"/>
  <circle cx="12" cy="12" r="2.3" fill="#DB2777"/>
</svg>"""
    },
    "type-rock": {
        "mode": "color",
        "category": "Tipos",
        "label": "Rock (Pedra)",
        # Faceted angular boulder emblem
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M8.2 3.8L16.2 4.6L21.0 10.6L18.4 19.2L7.4 20.2L3.0 14.2L4.8 7.4L8.2 3.8Z" fill="#854D0E"/>
  <path d="M8.2 3.8L12.6 11.2L3.0 14.2L4.8 7.4L8.2 3.8Z" fill="#A16207"/>
  <path d="M12.6 11.2L16.2 4.6L21.0 10.6L18.4 19.2L12.6 11.2Z" fill="#CA8A04"/>
  <path d="M8.2 3.8L12.6 11.2L18.4 19.2M12.6 11.2L3.0 14.2M12.6 11.2L16.2 4.6" stroke="#FEF3C7" stroke-width="1.2" stroke-linejoin="round"/>
</svg>"""
    },
    "type-dragon": {
        "mode": "color",
        "category": "Tipos",
        "label": "Dragon (Dragão)",
        # Stylized indigo dragon crest / head emblem
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M5.2 4.2L10.4 7.0L14.2 3.2L15.4 7.8L20.4 8.6L16.8 12.2L19.6 15.6L13.8 16.4L14.6 20.8L8.8 18.2L4.0 19.6L6.4 14.4L3.6 10.8L7.4 9.6L5.2 4.2Z" fill="#4F46E5"/>
  <path d="M10.2 11.0L14.0 10.2L12.6 13.0L10.2 11.0Z" fill="#E0E7FF"/>
</svg>"""
    },

    # === Navigation & Controls (Monochrome Mask — inherits `color`) ===
    "home": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Home (Catálogo)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M11.3 3.2C11.7 2.8 12.3 2.8 12.7 3.2L21.2 10.6C21.6 11.0 21.3 11.7 20.8 11.7H19.2V19.8C19.2 20.4 18.7 20.9 18.1 20.9H14.5V15.4C14.5 14.8 14.0 14.3 13.4 14.3H10.6C10.0 14.3 9.5 14.8 9.5 15.4V20.9H5.9C5.3 20.9 4.8 20.4 4.8 19.8V11.7H3.2C2.7 11.7 2.4 11.0 2.8 10.6L11.3 3.2Z" fill="#000000"/>
</svg>"""
    },
    "info": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Info (Sobre)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="12" cy="12" r="9.3" stroke="#000000" stroke-width="2"/>
  <path d="M12 11.2V16.5" stroke="#000000" stroke-width="2" stroke-linecap="round"/>
  <circle cx="12" cy="7.7" r="1.25" fill="#000000"/>
</svg>"""
    },
    "search": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Buscar",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <circle cx="10.8" cy="10.8" r="6.8" stroke="#000000" stroke-width="2"/>
  <path d="M19.8 19.8L15.8 15.8" stroke="#000000" stroke-width="2" stroke-linecap="round"/>
</svg>"""
    },
    "close": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Fechar / Limpar",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M17.5 6.5L6.5 17.5M6.5 6.5L17.5 17.5" stroke="#000000" stroke-width="2" stroke-linecap="round"/>
</svg>"""
    },
    "filter": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Filtrar",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M3.5 5H20.5L14 12.8V19.2L10 21V12.8L3.5 5Z" stroke="#000000" stroke-width="2" stroke-linejoin="round"/>
</svg>"""
    },
    "refresh": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Limpar Filtros",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M20.2 12A8.2 8.2 0 1 1 17.8 6.2M20.2 4.2V8.8H15.6" stroke="#000000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },
    "arrow-right": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Seta Direita",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M5 12H19M13.5 6.5L19 12L13.5 17.5" stroke="#000000" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },
    "arrow-left": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Seta Esquerda",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M19 12H5M10.5 6.5L5 12L10.5 17.5" stroke="#000000" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },
    "chevron-left": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Chevron Esquerda",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M14.8 18L8.8 12L14.8 6" stroke="#000000" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },
    "chevron-right": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Chevron Direita",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M9.2 18L15.2 12L9.2 6" stroke="#000000" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },
    "chevron-down": {
        "mode": "mask",
        "category": "Navegação & UI",
        "label": "Chevron Baixo",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M6 9.2L12 15.2L18 9.2" stroke="#000000" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
    },

    # === Details & Stats Icons (1:1 Matched to 4x Zoomed Reference) ===
    "ruler": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Altura (Régua)",
        # 45-degree tilted solid bar with 4 crisp white square-rounded dots down the center axis
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path fill-rule="evenodd" clip-rule="evenodd" d="M15.8 3.0C16.5 2.3 17.6 2.3 18.3 3.0L21.0 5.7C21.7 6.4 21.7 7.5 21.0 8.2L8.2 21.0C7.5 21.7 6.4 21.7 5.7 21.0L3.0 18.3C2.3 17.6 2.3 16.5 3.0 15.8L15.8 3.0ZM16.4 6.2L15.0 7.6L16.4 9.0L17.8 7.6L16.4 6.2ZM13.5 9.1L12.1 10.5L13.5 11.9L14.9 10.5L13.5 9.1ZM10.5 12.1L9.1 13.5L10.5 14.9L11.9 13.5L10.5 12.1ZM7.6 15.0L6.2 16.4L7.6 17.8L9.0 16.4L7.6 15.0Z" fill="#000000"/>
</svg>"""
    },
    "weight": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Peso (Kettlebell)",
        # Wide trapezoid weight with top loop handle and crisp white '+' cross in center
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path fill-rule="evenodd" clip-rule="evenodd" d="M12 3.0C9.7 3.0 8.0 4.6 8.0 6.8V8.0H6.6C5.5 8.0 4.6 8.8 4.4 9.9L3.1 18.0C2.9 19.5 4.0 20.8 5.5 20.8H18.5C20.0 20.8 21.1 19.5 20.9 18.0L19.6 9.9C19.4 8.8 18.5 8.0 17.4 8.0H16.0V6.8C16.0 4.6 14.3 3.0 12 3.0ZM10.2 6.8C10.2 5.8 11.0 5.1 12.0 5.1C13.0 5.1 13.8 5.8 13.8 6.8V8.0H10.2V6.8ZM11.0 11.6H13.0V13.4H14.8V15.4H13.0V17.2H11.0V15.4H9.2V13.4H11.0V11.6Z" fill="#000000"/>
</svg>"""
    },
    "stats": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Atributos Base (Barras)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <rect x="3.5" y="13.2" width="4.4" height="7.8" rx="1.4" fill="#000000"/>
  <rect x="9.8" y="8.4" width="4.4" height="12.6" rx="1.4" fill="#000000"/>
  <rect x="16.1" y="3.2" width="4.4" height="17.8" rx="1.4" fill="#000000"/>
</svg>"""
    },
    "heart": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "HP (Coração)",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 20.8C12 20.8 3.2 15.2 3.2 9.0C3.2 5.8 5.6 3.6 8.5 3.6C10.2 3.6 11.4 4.5 12.0 5.7C12.6 4.5 13.8 3.6 15.5 3.6C18.4 3.6 20.8 5.8 20.8 9.0C20.8 15.2 12 20.8 12 20.8Z" fill="#000000"/>
</svg>"""
    },
    "swords": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Ataque (Espadas Cruzadas)",
        # Chunky bold crossed medieval swords matching 4x zoom
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M20.8 3.2L15.6 3.9L9.8 9.7L12.0 11.9L14.2 14.1L20.1 8.4L20.8 3.2Z" fill="#000000"/>
  <path d="M3.2 3.2L3.9 8.4L9.8 14.1L12.0 11.9L14.2 9.7L8.4 3.9L3.2 3.2Z" fill="#000000"/>
  <path d="M6.4 12.2L11.8 17.6L10.1 19.3L8.4 17.6L6.0 20.0L4.0 18.0L6.4 15.6L4.7 13.9L6.4 12.2Z" fill="#000000"/>
  <path d="M17.6 12.2L19.3 13.9L17.6 15.6L20.0 18.0L18.0 20.0L15.6 17.6L13.9 19.3L12.2 17.6L17.6 12.2Z" fill="#000000"/>
</svg>"""
    },
    "shield": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Defesa (Escudo)",
        # Plump wide heraldic shield with gently arched peak top
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M12 2.4C9.4 4.1 6.4 4.9 4.2 5.2V11.2C4.2 16.4 7.5 20.4 12 22.0C16.5 20.4 19.8 16.4 19.8 11.2V5.2C17.6 4.9 14.6 4.1 12 2.4Z" fill="#000000"/>
</svg>"""
    },
    "bolt": {
        "mode": "mask",
        "category": "Detalhes & Atributos",
        "label": "Velocidade (Raio)",
        # Chunky wide solid bolt matching 4x zoom
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
  <path d="M8.6 2.6H16.6L13.3 10.1H18.9L8.7 21.6L11.4 13.2H5.6L8.6 2.6Z" fill="#000000"/>
</svg>"""
    },
}


def minify_svg(svg: str) -> str:
    return " ".join(line.strip() for line in svg.strip().splitlines())


def svg_data_uri(svg: str) -> str:
    mini = minify_svg(svg)
    return f"url(\"data:image/svg+xml,{quote(mini, safe=':,/;=?&')}\")"


def build():
    # Clean stale SVG files before generating current set
    expected_svgs = {f"{name}.svg" for name in ICONS}
    for old_svg in SVG_DIR.glob("*.svg"):
        if old_svg.name not in expected_svgs:
            old_svg.unlink()

    for name, meta in ICONS.items():
        (SVG_DIR / f"{name}.svg").write_text(meta["svg"].strip() + "\n", encoding="utf-8")

    lines = [
        "/* ==========================================================================",
        "   Pokédex Icons — Pure CSS Icon Library (1:1 Prototype-Faithful Edition)",
        "   Auto-generated from ./svg/*.svg via build.py",
        "   ========================================================================== */",
        "",
        ".pk-icon {",
        "  --pk-icon-size: 1em;",
        "  display: inline-block;",
        "  width: var(--pk-icon-size);",
        "  height: var(--pk-icon-size);",
        "  flex-shrink: 0;",
        "  vertical-align: middle;",
        "  line-height: 1;",
        "  background-repeat: no-repeat;",
        "  background-position: center;",
        "  background-size: contain;",
        "}",
        "",
        ".pk-icon-xs  { --pk-icon-size: 12px; }",
        ".pk-icon-sm  { --pk-icon-size: 14px; }",
        ".pk-icon-md  { --pk-icon-size: 16px; }",
        ".pk-icon-lg  { --pk-icon-size: 20px; }",
        ".pk-icon-xl  { --pk-icon-size: 24px; }",
        ".pk-icon-2xl { --pk-icon-size: 28px; }",
        "",
    ]

    for name, meta in ICONS.items():
        uri = svg_data_uri(meta["svg"])
        if meta["mode"] == "color":
            lines.append(f".pk-icon-{name} {{")
            lines.append(f"  background-image: {uri};")
            lines.append("}")
        else:
            lines.append(f".pk-icon-{name} {{")
            lines.append("  background-color: currentColor;")
            lines.append("  -webkit-mask-repeat: no-repeat;")
            lines.append("  mask-repeat: no-repeat;")
            lines.append("  -webkit-mask-position: center;")
            lines.append("  mask-position: center;")
            lines.append("  -webkit-mask-size: contain;")
            lines.append("  mask-size: contain;")
            lines.append(f"  -webkit-mask-image: {uri};")
            lines.append(f"  mask-image: {uri};")
            lines.append("}")

    icons_css = "\n".join(lines) + "\n"
    (CSS_DIR / "pokedex-icons.css").write_text(icons_css, encoding="utf-8")

    # 3. Generate single-file minified CDN bundles in ./dist/ (zero @import waterfall)
    import re

    def minify_css(css_text: str) -> str:
        # Strip block comments
        css_text = re.sub(r"/\*[\s\S]*?\*/", "", css_text)
        # Preserve url("...") strings verbatim while minifying surrounding CSS
        urls = []
        def _stash(m):
            urls.append(m.group(0))
            return f"__URL_PLACEHOLDER_{len(urls)-1}__"
        css_text = re.sub(r'url\("[^"]*"\)', _stash, css_text)
        css_text = re.sub(r"\s+", " ", css_text)
        css_text = re.sub(r"\s*([{}:;,>])\s*", r"\1", css_text)
        css_text = css_text.replace(";}", "}")
        for idx, u in enumerate(urls):
            css_text = css_text.replace(f"__URL_PLACEHOLDER_{idx}__", u)
        return css_text.strip() + "\n"

    icons_min = "/* pokedex-icons v1.0.0 | MIT License */\n" + minify_css(icons_css)
    (DIST_DIR / "pokedex-icons.min.css").write_text(icons_min, encoding="utf-8")

    tokens_css = (CSS_DIR / "tokens.css").read_text(encoding="utf-8") if (CSS_DIR / "tokens.css").exists() else ""
    badges_css = (CSS_DIR / "pokedex-badges.css").read_text(encoding="utf-8") if (CSS_DIR / "pokedex-badges.css").exists() else ""
    all_min = "/* pokedex-icons v1.0.0 (all: tokens + icons + badges) | MIT License */\n" + minify_css(
        tokens_css + "\n" + icons_css + "\n" + badges_css
    )
    (DIST_DIR / "pokedex-all.min.css").write_text(all_min, encoding="utf-8")

    print(
        f"Built {len(ICONS)} SVGs, css/pokedex-icons.css, "
        f"dist/pokedex-icons.min.css ({len(icons_min)} bytes), "
        f"dist/pokedex-all.min.css ({len(all_min)} bytes)!"
    )


if __name__ == "__main__":
    build()
