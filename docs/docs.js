(() => {
  "use strict";

  const ICONS = [
    { id: "pokeball", label: "Pokéball Logo", category: "marca", color: null },
    { id: "pokeball-watermark", label: "Pokéball Watermark", category: "marca", color: "#9BB0D4" },
    { id: "type-grass", label: "Grass (Planta)", category: "tipos", color: null },
    { id: "type-fire", label: "Fire (Fogo)", category: "tipos", color: null },
    { id: "type-fire-circle", label: "Fire Circle (Fogo Card)", category: "tipos", color: null },
    { id: "type-water", label: "Water (Água)", category: "tipos", color: null },
    { id: "type-electric", label: "Electric (Elétrico)", category: "tipos", color: null },
    { id: "type-ghost", label: "Ghost (Fantasma)", category: "tipos", color: null },
    { id: "type-ice", label: "Ice (Gelo)", category: "tipos", color: null },
    { id: "type-steel", label: "Steel (Aço)", category: "tipos", color: null },
    { id: "type-fairy", label: "Fairy (Fada)", category: "tipos", color: null },
    { id: "type-dark", label: "Dark (Noturno)", category: "tipos", color: null },
    { id: "type-ground", label: "Ground (Terra)", category: "tipos", color: null },
    { id: "type-bug", label: "Bug (Inseto)", category: "tipos", color: null },
    { id: "type-normal", label: "Normal", category: "tipos", color: null },
    { id: "type-poison", label: "Poison (Veneno)", category: "tipos", color: null },
    { id: "type-flying", label: "Flying (Voador)", category: "tipos", color: null },
    { id: "type-fighting", label: "Fighting (Lutador)", category: "tipos", color: null },
    { id: "type-psychic", label: "Psychic (Psíquico)", category: "tipos", color: null },
    { id: "type-rock", label: "Rock (Pedra)", category: "tipos", color: null },
    { id: "type-dragon", label: "Dragon (Dragão)", category: "tipos", color: null },
    { id: "home", label: "Home (Catálogo)", category: "ui", color: "#E11D48" },
    { id: "info", label: "Info (Sobre)", category: "ui", color: "#1E293B" },
    { id: "search", label: "Buscar", category: "ui", color: "#64748B" },
    { id: "close", label: "Fechar / Limpar", category: "ui", color: "#64748B" },
    { id: "filter", label: "Filtrar", category: "ui", color: "#0F172A" },
    { id: "refresh", label: "Limpar Filtros", category: "ui", color: "#0F172A" },
    { id: "arrow-right", label: "Seta Direita", category: "ui", color: "#0F172A" },
    { id: "arrow-left", label: "Seta Esquerda", category: "ui", color: "#0F172A" },
    { id: "chevron-left", label: "Chevron Esquerda", category: "ui", color: "#334155" },
    { id: "chevron-right", label: "Chevron Direita", category: "ui", color: "#334155" },
    { id: "chevron-down", label: "Chevron Baixo", category: "ui", color: "#334155" },
    { id: "ruler", label: "Altura (Régua)", category: "atributos", color: "#334155" },
    { id: "weight", label: "Peso (Kettlebell)", category: "atributos", color: "#334155" },
    { id: "stats", label: "Atributos Base", category: "atributos", color: "#334155" },
    { id: "heart", label: "HP (Coração)", category: "atributos", color: "#E11D48" },
    { id: "swords", label: "Ataque (Espadas)", category: "atributos", color: "#334155" },
    { id: "shield", label: "Defesa (Escudo)", category: "atributos", color: "#334155" },
    { id: "bolt", label: "Velocidade (Raio)", category: "atributos", color: "#334155" }
  ];

  const state = {
    size: "24px",
    category: "all",
    query: ""
  };

  const toastEl = document.getElementById("toast");
  let toastTimerId = null;

  function showToast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.classList.add("show");
    clearTimeout(toastTimerId);
    toastTimerId = setTimeout(() => {
      toastEl.classList.remove("show");
    }, 1800);
  }

  async function copyToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
      return;
    }

    const textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand("copy");
    textarea.remove();
  }

  /* ------------------------------------------------------------------------
     Accessible Tabs (click + Left/Right/Home/End keyboard navigation)
     ------------------------------------------------------------------------ */
  function initTabs() {
    document.querySelectorAll('[role="tablist"]').forEach((tabList) => {
      const tabs = Array.from(tabList.querySelectorAll('[role="tab"]'));

      function activateTab(targetTab, shouldFocus) {
        tabs.forEach((tab) => {
          const isSelected = tab === targetTab;
          const panelId = tab.getAttribute("aria-controls");
          const panel = panelId ? document.getElementById(panelId) : null;

          tab.setAttribute("aria-selected", String(isSelected));
          tab.tabIndex = isSelected ? 0 : -1;

          if (panel) {
            panel.hidden = !isSelected;
          }
        });

        if (shouldFocus) {
          targetTab.focus();
        }
      }

      tabs.forEach((tab, index) => {
        tab.addEventListener("click", () => activateTab(tab, false));

        tab.addEventListener("keydown", (event) => {
          let nextIndex = null;
          if (event.key === "ArrowRight") nextIndex = (index + 1) % tabs.length;
          if (event.key === "ArrowLeft") nextIndex = (index - 1 + tabs.length) % tabs.length;
          if (event.key === "Home") nextIndex = 0;
          if (event.key === "End") nextIndex = tabs.length - 1;

          if (nextIndex !== null) {
            event.preventDefault();
            activateTab(tabs[nextIndex], true);
          }
        });
      });
    });
  }

  /* ------------------------------------------------------------------------
     Code Block Copy Buttons
     ------------------------------------------------------------------------ */
  function initCodeCopy() {
    document.addEventListener("click", async (event) => {
      const button = event.target.closest("[data-copy-code]");
      if (!button) return;

      const wrap = button.closest(".code-wrap");
      const codeEl = wrap ? wrap.querySelector("pre code") : null;
      if (!codeEl) return;

      try {
        await copyToClipboard(codeEl.textContent);
        const originalLabel = button.textContent;
        button.textContent = "Copiado!";
        button.classList.add("is-copied");
        showToast("Código copiado para a área de transferência!");

        setTimeout(() => {
          button.textContent = originalLabel;
          button.classList.remove("is-copied");
        }, 1400);
      } catch {
        showToast("Não foi possível copiar automaticamente.");
      }
    });
  }

  /* ------------------------------------------------------------------------
     Interactive Icon Catalog (safe DOM construction + DocumentFragment)
     ------------------------------------------------------------------------ */
  function createIconCard(icon) {
    const card = document.createElement("article");
    card.className = "icon-card";

    const stage = document.createElement("div");
    stage.className = "icon-stage";

    const iconEl = document.createElement("i");
    iconEl.className = `pk-icon pk-icon-${icon.id}`;
    iconEl.style.setProperty("--pk-icon-size", state.size);
    if (icon.color) {
      iconEl.style.color = icon.color;
    }
    iconEl.setAttribute("aria-hidden", "true");
    stage.appendChild(iconEl);

    const nameEl = document.createElement("div");
    nameEl.className = "icon-name";
    nameEl.textContent = icon.label;

    const classEl = document.createElement("div");
    classEl.className = "icon-class";
    classEl.textContent = `.pk-icon-${icon.id}`;

    const actions = document.createElement("div");
    actions.className = "icon-actions";

    const htmlBtn = document.createElement("button");
    htmlBtn.type = "button";
    htmlBtn.className = "copy-btn";
    htmlBtn.dataset.copyHtml = icon.id;
    htmlBtn.textContent = "Copiar HTML";

    const svgBtn = document.createElement("button");
    svgBtn.type = "button";
    svgBtn.className = "copy-btn";
    svgBtn.dataset.copySvg = icon.id;
    svgBtn.textContent = "SVG";

    actions.append(htmlBtn, svgBtn);
    card.append(stage, nameEl, classEl, actions);

    return card;
  }

  function initCatalog() {
    const catalogEl = document.getElementById("catalog");
    const searchInput = document.getElementById("searchInput");
    const sizeControls = document.getElementById("sizeControls");
    const categoryFilters = document.getElementById("categoryFilters");

    if (!catalogEl) return;

    function renderCatalog() {
      const normalizedQuery = state.query.trim().toLowerCase();
      const filtered = ICONS.filter((icon) => {
        const matchesCategory =
          state.category === "all" || icon.category === state.category;
        const matchesQuery =
          !normalizedQuery ||
          icon.label.toLowerCase().includes(normalizedQuery) ||
          icon.id.toLowerCase().includes(normalizedQuery);
        return matchesCategory && matchesQuery;
      });

      catalogEl.textContent = "";

      if (filtered.length === 0) {
        const empty = document.createElement("p");
        empty.className = "empty-state";
        empty.textContent = `Nenhum ícone encontrado para "${state.query}".`;
        catalogEl.appendChild(empty);
        return;
      }

      const fragment = document.createDocumentFragment();
      filtered.forEach((icon) => {
        fragment.appendChild(createIconCard(icon));
      });
      catalogEl.appendChild(fragment);
    }

    catalogEl.addEventListener("click", async (event) => {
      const button = event.target.closest("button");
      if (!button) return;

      const { copyHtml, copySvg } = button.dataset;

      if (copyHtml) {
        const snippet = `<i class="pk-icon pk-icon-${copyHtml}" aria-hidden="true"></i>`;
        try {
          await copyToClipboard(snippet);
          showToast(`Copiado: .pk-icon-${copyHtml}`);
        } catch {
          showToast("Não foi possível copiar automaticamente.");
        }
        return;
      }

      if (copySvg) {
        try {
          const response = await fetch(`./svg/${copySvg}.svg`);
          if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
          }
          const svgText = await response.text();
          await copyToClipboard(svgText);
          showToast(`SVG ${copySvg}.svg copiado (cole no Figma!)`);
        } catch {
          showToast(`Abra ./svg/${copySvg}.svg (fetch precisa de servidor HTTP)`);
        }
      }
    });

    if (sizeControls) {
      sizeControls.addEventListener("click", (event) => {
        const button = event.target.closest(".size-btn");
        if (!button) return;

        sizeControls.querySelectorAll(".size-btn").forEach((btn) => {
          btn.setAttribute("aria-pressed", String(btn === button));
        });

        state.size = button.dataset.size;
        renderCatalog();
      });
    }

    if (categoryFilters) {
      categoryFilters.addEventListener("click", (event) => {
        const button = event.target.closest(".filter-pill");
        if (!button) return;

        categoryFilters.querySelectorAll(".filter-pill").forEach((btn) => {
          btn.setAttribute("aria-pressed", String(btn === button));
        });

        state.category = button.dataset.category;
        renderCatalog();
      });
    }

    if (searchInput) {
      searchInput.addEventListener("input", (event) => {
        state.query = event.target.value;
        renderCatalog();
      });
    }

    renderCatalog();
  }

  /* ------------------------------------------------------------------------
     Navbar Active State (Scroll-Spy + Click + URL Hash)
     ------------------------------------------------------------------------ */
  function initScrollSpy() {
    const navLinks = Array.from(
      document.querySelectorAll('.nav-links .nav-link[href^="#"]')
    );
    const sections = navLinks
      .map((link) => document.querySelector(link.getAttribute("href")))
      .filter(Boolean);

    if (!sections.length) return;

    let currentActiveId = null;
    let ticking = false;
    let isProgrammaticScroll = false;
    let unlockTimerId = null;

    function setActiveNav(sectionId, syncHash = false) {
      if (sectionId !== currentActiveId) {
        currentActiveId = sectionId;
        navLinks.forEach((link) => {
          const isMatch = link.getAttribute("href") === `#${sectionId}`;
          link.classList.toggle("active", isMatch);
          if (isMatch) {
            link.setAttribute("aria-current", "location");
          } else {
            link.removeAttribute("aria-current");
          }
        });
      }

      if (syncHash && location.hash !== `#${sectionId}`) {
        try {
          history.replaceState(null, "", `#${sectionId}`);
        } catch {
          // Ignore History API restrictions on opaque origins
        }
      }
    }

    function unlockProgrammaticScroll() {
      isProgrammaticScroll = false;
      clearTimeout(unlockTimerId);
    }

    function updateActiveNavOnScroll() {
      ticking = false;
      if (isProgrammaticScroll) return;

      const scrollPosition = window.scrollY + 130;
      const isAtBottom =
        window.innerHeight + window.scrollY >=
        document.documentElement.scrollHeight - 24;

      if (isAtBottom) {
        setActiveNav(sections[sections.length - 1].id, true);
        return;
      }

      let activeId = sections[0].id;
      for (const section of sections) {
        if (section.offsetTop <= scrollPosition) {
          activeId = section.id;
        }
      }
      setActiveNav(activeId, true);
    }

    navLinks.forEach((link) => {
      link.addEventListener("click", () => {
        const targetId = link.getAttribute("href").slice(1);
        isProgrammaticScroll = true;
        setActiveNav(targetId, false);
        clearTimeout(unlockTimerId);
        unlockTimerId = setTimeout(unlockProgrammaticScroll, 800);
      });
    });

    if ("onscrollend" in window) {
      window.addEventListener("scrollend", unlockProgrammaticScroll, {
        passive: true
      });
    }

    window.addEventListener(
      "scroll",
      () => {
        if (isProgrammaticScroll) {
          clearTimeout(unlockTimerId);
          unlockTimerId = setTimeout(unlockProgrammaticScroll, 150);
          return;
        }
        if (!ticking) {
          ticking = true;
          requestAnimationFrame(updateActiveNavOnScroll);
        }
      },
      { passive: true }
    );

    window.addEventListener("hashchange", () => {
      const hashId = location.hash.replace(/^#/, "");
      if (hashId && sections.some((section) => section.id === hashId)) {
        setActiveNav(hashId, false);
      }
    });

    const initialHash = location.hash.replace(/^#/, "");
    if (initialHash && sections.some((section) => section.id === initialHash)) {
      setActiveNav(initialHash, false);
    } else {
      setActiveNav(sections[0].id, false);
    }
  }

  initTabs();
  initCodeCopy();
  initCatalog();
  initScrollSpy();
})();
