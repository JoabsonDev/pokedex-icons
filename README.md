# Pokédex Icons

Biblioteca **CSS pura** (zero JavaScript, zero dependências) com **32 ícones vetoriais em SVG**, **Design Tokens** sincronizados com o Figma e componentes prontos de **Badges** e **Filter Chips** para projetos Pokédex.

- **Leve e sem dependências:** apenas CSS com SVG inline (`data:image/svg+xml`).
- **Alinhamento centralizado garantido:** ícones renderizados em `inline-block` com `vertical-align: middle` e suporte a Flexbox.
- **Monocromáticos dinâmicos:** ícones de interface e atributos usam CSS `mask-image`, herdando automaticamente a propriedade `color` (`currentColor`).
- **Coloridos fiéis ao design:** ícones de marca e tipos mantêm múltiplas cores, brilhos e recortes originais.
- **Pronto para Figma e Front-end:** acompanha os 32 arquivos `.svg` individuais em `svg/`.

---

## Instalação

Escolha a forma que melhor se adapta ao seu projeto:

### Opção 1 — Instalação via npm (pacote local ou GitHub)

**A partir de uma pasta local (no seu projeto front-end):**

```bash
npm install ../pokedex-figma/pokedex-icons
```

**A partir de um repositório GitHub (depois de subir a pasta):**

```bash
npm install github:JoabsonDev/pokedex-icons
```

**Se publicar no registro npm:**

```bash
npm install pokedex-icons
```

---

### Opção 2 — Cópia direta no projeto (HTML / CSS / Vite / Next / Angular)

Copie apenas a pasta `css/` para dentro do seu projeto (ex.: `src/styles/pokedex-icons/` ou `public/css/`):

```text
seu-projeto/
└── styles/
    └── pokedex-icons/
        ├── all.css
        ├── tokens.css
        ├── pokedex-icons.css
        └── pokedex-badges.css
```

---

### Opção 3 — Via CDN (após subir no GitHub ou publicar no npm)

Use os arquivos minificados de arquivo único em `dist/` (carregamento em **1 única requisição HTTP**, sem `@import`):

**Via jsDelivr (GitHub — gratuito e instantâneo):**

```html
<!-- Pacote completo (Tokens + Ícones + Badges/Chips) -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/JoabsonDev/pokedex-icons@v1.0.0/dist/pokedex-all.min.css" />

<!-- Ou apenas os ícones -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/JoabsonDev/pokedex-icons@v1.0.0/dist/pokedex-icons.min.css" />
```

**Via jsDelivr ou unpkg (npm):**

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pokedex-icons@1.0.0/dist/pokedex-all.min.css" />
<!-- ou -->
<link rel="stylesheet" href="https://unpkg.com/pokedex-icons@1.0.0/dist/pokedex-all.min.css" />
```

---

## Como Importar

### HTML puro

Importe o pacote completo (`all.css`) ou apenas os arquivos que precisar:

```html
<!-- Tudo junto (Tokens + Ícones + Badges/Chips) -->
<link rel="stylesheet" href="./css/all.css" />

<!-- Ou apenas os ícones -->
<link rel="stylesheet" href="./css/pokedex-icons.css" />
```

### React / Vite / Next.js / Vue / Svelte

No arquivo principal (`main.tsx`, `main.js`, `app/layout.tsx` ou `App.vue`):

```js
// Pacote completo (Tokens + Ícones + Badges/Chips)
import "pokedex-icons/all";

// Ou importe separadamente:
import "pokedex-icons/tokens";
import "pokedex-icons";        // apenas ícones
import "pokedex-icons/badges"; // badges e filter chips
```

### CSS / SCSS / Tailwind CSS

No seu `globals.css` ou `index.css`:

```css
@import "pokedex-icons/all";
/* ou caminho relativo: */
@import "./styles/pokedex-icons/all.css";
```

Com **Tailwind CSS**, você pode combinar classes utilitárias diretamente com `.pk-icon`:

```html
<i class="pk-icon pk-icon-heart pk-icon-md text-rose-600"></i>
<i class="pk-icon pk-icon-swords pk-icon-lg text-slate-700"></i>
```

---

## Guia de Uso

### 1. Sintaxe básica

Todo ícone usa a classe base `.pk-icon` + o nome do ícone `.pk-icon-<nome>`:

```html
<i class="pk-icon pk-icon-pokeball pk-icon-2xl" aria-hidden="true"></i>
<i class="pk-icon pk-icon-type-a pk-icon-lg" aria-hidden="true"></i>
<i class="pk-icon pk-icon-heart pk-icon-md" aria-hidden="true"></i>
```

> **Dica de acessibilidade:** use `aria-hidden="true"` quando o ícone for decorativo (acompanhado de texto). Quando o ícone estiver sozinho em um botão, adicione `aria-label` no `<button>` (ex.: `<button aria-label="Limpar busca"><i class="pk-icon pk-icon-close" aria-hidden="true"></i></button>`).

---

### 2. Tamanhos

Por padrão, cada ícone herda o `font-size` do elemento pai (`1em`). Você também pode usar as classes utilitárias de tamanho ou a variável `--pk-icon-size`:

| Classe | Tamanho | Uso recomendado |
|---|---|---|
| `.pk-icon-xs` | `12px` | Metadados compactos |
| `.pk-icon-sm` | `14px` | Badges de card (`SM`), setas de botão |
| `.pk-icon-md` | `16px` | Filter chips, navegação, atributos (`HP`, `Ataque`) |
| `.pk-icon-lg` | `20px` | Badges de detalhes (`MD`), títulos de seção |
| `.pk-icon-xl` | `24px` | Cabeçalhos mobile, ações principais |
| `.pk-icon-2xl` | `28px` | Logo Pokéball no header desktop |

**Tamanho customizado:**

```html
<i class="pk-icon pk-icon-type-a" style="--pk-icon-size: 36px"></i>
```

---

### 3. Cores

- **Ícones de Marca e Tipos (`color`)** mantêm suas cores oficiais do design system automaticamente.
- **Ícones de UI, Navegação, Atributos e Watermark (`mask`)** herdam `color` do CSS (`currentColor`):

```html
<!-- Cor inline -->
<i class="pk-icon pk-icon-heart pk-icon-md" style="color: #E11D48"></i>

<!-- Cor via Design Token -->
<i class="pk-icon pk-icon-home pk-icon-md" style="color: var(--color-text-brand)"></i>

<!-- Marca d'água de Pokébola inclinada -->
<i
  class="pk-icon pk-icon-pokeball-watermark"
  style="--pk-icon-size: 240px; color: rgba(155, 176, 212, 0.18); transform: rotate(-16deg);"
></i>
```

---

### 4. Badges de Tipo e Filter Chips Prontos

Importando `pokedex-badges.css` (ou `all.css`), você já tem os componentes de badge e chip com alinhamento vertical exato:

```html
<!-- Badges MD (Tela de Detalhes — com borda colorida de 1.5px) -->
<span class="pk-badge pk-badge-md pk-badge-a">
  <i class="pk-icon pk-icon-type-a" aria-hidden="true"></i> Tipo A
</span>
<span class="pk-badge pk-badge-md pk-badge-e">
  <i class="pk-icon pk-icon-type-e" aria-hidden="true"></i> Tipo B
</span>

<!-- Badges SM (Cards da Home) -->
<span class="pk-badge pk-badge-b">
  <i class="pk-icon pk-icon-type-b-circle" aria-hidden="true"></i> Tipo B
</span>
<span class="pk-badge pk-badge-d">
  <i class="pk-icon pk-icon-type-d" aria-hidden="true"></i> Tipo D
</span>

<!-- Filter Chips -->
<button class="pk-chip is-active">
  <i class="pk-icon pk-icon-type-a" aria-hidden="true"></i> Tipo A
</button>
<button class="pk-chip">
  <i class="pk-icon pk-icon-type-b" aria-hidden="true"></i> Tipo B
</button>
<button class="pk-chip">
  <i class="pk-icon pk-icon-refresh pk-icon-sm" aria-hidden="true"></i> Limpar filtros
</button>
```

---

## Catálogo Completo de Classes (32 ícones)

### Marca & Decoração
| Classe CSS | Modo | Descrição |
|---|---|---|
| `.pk-icon-pokeball` | Colorido | Logo Pokéball do header |
| `.pk-icon-pokeball-watermark` | Mask (`currentColor`) | Marca d'água sólida de fundo e card |

### Tipos de Criaturas
| Classe CSS | Modo | Descrição |
|---|---|---|
| `.pk-icon-type-a` | Colorido | Tipo A — Folha (Planta) |
| `.pk-icon-type-b` | Colorido | Tipo B — Chama (Filter Chip) |
| `.pk-icon-type-b-circle` | Colorido | Tipo B — Chama em círculo (Card) |
| `.pk-icon-type-c` | Colorido | Tipo C — Gota (Água) |
| `.pk-icon-type-d` | Colorido | Tipo D — Raio (Elétrico) |
| `.pk-icon-type-e` | Colorido | Tipo E / B — Fantasma roxo |
| `.pk-icon-type-f-ice` | Colorido | Tipo F — Floco de neve (Gelo) |
| `.pk-icon-type-f-steel` | Colorido | Tipo F — Cristal hexagonal (Aço) |
| `.pk-icon-type-g` | Colorido | Tipo G — Estrela (Fada) |
| `.pk-icon-type-h-moon` | Colorido | Tipo H — Lua crescente (Noturno) |
| `.pk-icon-type-h-mountain` | Colorido | Tipo H — Montanha (Terra) |
| `.pk-icon-type-i` | Colorido | Tipo I — Besouro (Inseto) |

### Navegação & Controles de UI
| Classe CSS | Modo | Descrição |
|---|---|---|
| `.pk-icon-home` | Mask (`currentColor`) | Aba Catálogo |
| `.pk-icon-info` | Mask (`currentColor`) | Aba Sobre |
| `.pk-icon-search` | Mask (`currentColor`) | Campo de busca |
| `.pk-icon-close` | Mask (`currentColor`) | Limpar busca / fechar |
| `.pk-icon-filter` | Mask (`currentColor`) | Funil "Filtrar por tipo" |
| `.pk-icon-refresh` | Mask (`currentColor`) | Botão "Limpar filtros" |
| `.pk-icon-arrow-right` | Mask (`currentColor`) | Botão "Detalhar →" |
| `.pk-icon-arrow-left` | Mask (`currentColor`) | Botão "← Voltar para o catálogo" |
| `.pk-icon-chevron-left` | Mask (`currentColor`) | Paginação anterior |
| `.pk-icon-chevron-right` | Mask (`currentColor`) | Paginação próxima |
| `.pk-icon-chevron-down` | Mask (`currentColor`) | Seletor "Itens por página" |

### Detalhes & Atributos Base
| Classe CSS | Modo | Descrição |
|---|---|---|
| `.pk-icon-ruler` | Mask (`currentColor`) | Altura |
| `.pk-icon-weight` | Mask (`currentColor`) | Peso |
| `.pk-icon-stats` | Mask (`currentColor`) | Título "Atributos Base" |
| `.pk-icon-heart` | Mask (`currentColor`) | HP |
| `.pk-icon-swords` | Mask (`currentColor`) | Ataque |
| `.pk-icon-shield` | Mask (`currentColor`) | Defesa |
| `.pk-icon-bolt` | Mask (`currentColor`) | Velocidade |

---

## Visualizando o Catálogo Localmente

Para abrir o preview interativo (incluindo o botão **SVG** para copiar o código vetorial direto para a área de transferência):

```bash
cd pokedex-icons
npm run preview
# ou: python -m http.server 4173
```

Acesse `http://localhost:4173` no navegador. Você também pode abrir o `index.html` diretamente com duplo clique para visualizar todos os ícones e copiar as classes HTML.

---

## Como Adicionar ou Editar Ícones

A fonte única de verdade fica em `build.py`. Sempre que editar ou adicionar um SVG:

```bash
npm run build
# ou: python build.py
```

O script regenera automaticamente os arquivos em `svg/*.svg` e o `css/pokedex-icons.css`.

---

## Como Usar os SVGs no Figma

Todos os 32 ícones individuais estão em `svg/*.svg` normalizados em `24×24`:

1. Arraste os arquivos `.svg` desejados diretamente para a página `🎨 Design System` do Figma (ou clique em **SVG** no preview em `http://localhost:4173` e dê `Ctrl+V`).
2. Selecione as camadas vetoriais internas de cada componente de ícone e defina **Constraints → Scale** (Horizontal e Vertical) para que o redimensionamento das instâncias mantenha o alinhamento centralizado.

---

## Publicando no npm (Opcional)

Caso queira disponibilizar a biblioteca publicamente ou para o seu time:

```bash
cd pokedex-icons
npm login
npm publish --access public
```

Depois disso, qualquer projeto poderá instalar com `npm install pokedex-icons`.

---

## Compatibilidade de Navegadores

Compatível com todos os navegadores modernos (Chrome, Edge, Firefox, Safari iOS/macOS) graças ao uso conjunto de `-webkit-mask-image` e `mask-image`.
