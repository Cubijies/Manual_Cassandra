const DATA_FILES = {
  notes: "./data/notes.json",
  situations: "./data/situations.json",
  routes: "./data/routes.json",
  biomes: "./data/biomes.json",
  printpacks: "./data/printpacks.json",
  training: "./data/training.json",
  inventory: "./data/inventory_templates.json",
  recommendations: "./data/recommendation_rules.json",
  modules: "./data/modules.json",
  roles: "./data/roles.json",
  ledgerSchema: "./data/inventory_ledger_schema.json",
  diagrams: "./data/diagrams.json"
};

const STORE_KEY = "cassandra-os-v2";

const state = {
  data: {},
  query: "",
  type: "all",
  mode: "all",
  diagramQuery: "",
  installPrompt: null,
  routeProgress: loadStore("routeProgress", {}),
  inventory: loadStore("inventory", {}),
  ledger: loadStore("ledger", []),
  roleAssignments: loadStore("roleAssignments", {})
};

const els = {
  statusPill: document.querySelector("#statusPill"),
  installButton: document.querySelector("#installButton"),
  printButton: document.querySelector("#printButton"),
  assessmentButton: document.querySelector("#assessmentButton"),
  datasetSummary: document.querySelector("#datasetSummary"),
  situationGrid: document.querySelector("#situationGrid"),
  biomeQuickGrid: document.querySelector("#biomeQuickGrid"),
  routesList: document.querySelector("#routesList"),
  moduleGrid: document.querySelector("#moduleGrid"),
  kirGrid: document.querySelector("#kirGrid"),
  libraryList: document.querySelector("#libraryList"),
  trainingList: document.querySelector("#trainingList"),
  rolesGrid: document.querySelector("#rolesGrid"),
  inventoryList: document.querySelector("#inventoryList"),
  ledgerForm: document.querySelector("#ledgerForm"),
  ledgerDate: document.querySelector("#ledgerDate"),
  ledgerType: document.querySelector("#ledgerType"),
  ledgerItem: document.querySelector("#ledgerItem"),
  ledgerQty: document.querySelector("#ledgerQty"),
  ledgerLocation: document.querySelector("#ledgerLocation"),
  ledgerResponsible: document.querySelector("#ledgerResponsible"),
  ledgerNotes: document.querySelector("#ledgerNotes"),
  ledgerList: document.querySelector("#ledgerList"),
  recommendationList: document.querySelector("#recommendationList"),
  diagramSearch: document.querySelector("#diagramSearch"),
  diagramGrid: document.querySelector("#diagramGrid"),
  assistantForm: document.querySelector("#assistantForm"),
  assistantQuestion: document.querySelector("#assistantQuestion"),
  assistantAnswer: document.querySelector("#assistantAnswer"),
  printpackList: document.querySelector("#printpackList"),
  printPreview: document.querySelector("#printPreview"),
  biomeList: document.querySelector("#biomeList"),
  searchInput: document.querySelector("#searchInput"),
  typeFilter: document.querySelector("#typeFilter"),
  modeFilter: document.querySelector("#modeFilter"),
  readerDialog: document.querySelector("#readerDialog"),
  closeReader: document.querySelector("#closeReader"),
  readerKicker: document.querySelector("#readerKicker"),
  readerTitle: document.querySelector("#readerTitle"),
  readerMeta: document.querySelector("#readerMeta"),
  readerContent: document.querySelector("#readerContent"),
  routeDialog: document.querySelector("#routeDialog"),
  closeRoute: document.querySelector("#closeRoute"),
  routeSeverity: document.querySelector("#routeSeverity"),
  routeTitle: document.querySelector("#routeTitle"),
  routeBody: document.querySelector("#routeBody")
};

init();

async function init() {
  bindShell();
  updateOnlineStatus();
  await loadData();
  populateFilters();
  renderAll();
  registerServiceWorker();
}

function bindShell() {
  document.querySelectorAll(".nav-item").forEach((button) => {
    button.addEventListener("click", () => setView(button.dataset.view));
  });

  els.searchInput?.addEventListener("input", (event) => {
    state.query = event.target.value;
    renderLibrary();
  });

  els.typeFilter?.addEventListener("change", (event) => {
    state.type = event.target.value;
    renderLibrary();
  });

  els.modeFilter?.addEventListener("change", (event) => {
    state.mode = event.target.value;
    renderLibrary();
  });

  els.diagramSearch?.addEventListener("input", (event) => {
    state.diagramQuery = event.target.value;
    renderDiagrams();
  });

  els.ledgerForm?.addEventListener("submit", (event) => {
    event.preventDefault();
    addLedgerEntry();
  });

  els.assistantForm?.addEventListener("submit", (event) => {
    event.preventDefault();
    answerLocalQuestion();
  });

  els.assessmentButton?.addEventListener("click", () => openRoute("ROUTE-KIR-00-ASSESSMENT"));
  els.printButton?.addEventListener("click", () => window.print());
  els.closeReader?.addEventListener("click", () => els.readerDialog.close());
  els.closeRoute?.addEventListener("click", () => els.routeDialog.close());

  window.addEventListener("online", updateOnlineStatus);
  window.addEventListener("offline", updateOnlineStatus);

  window.addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    state.installPrompt = event;
    els.installButton.hidden = false;
  });

  els.installButton?.addEventListener("click", async () => {
    if (!state.installPrompt) return;
    state.installPrompt.prompt();
    await state.installPrompt.userChoice;
    state.installPrompt = null;
    els.installButton.hidden = true;
  });
}

async function loadData() {
  const entries = await Promise.all(
    Object.entries(DATA_FILES).map(async ([key, url]) => {
      const response = await fetch(url);
      if (!response.ok) throw new Error(`No se pudo cargar ${url}`);
      return [key, await response.json()];
    })
  );
  state.data = Object.fromEntries(entries);
}

function renderAll() {
  const notes = state.data.notes || [];
  const routes = state.data.routes || [];
  const printables = notes.filter((note) => note.printable).length;
  els.datasetSummary.textContent = `${notes.length} notas migradas, ${routes.length} rutas, ${printables} imprimibles, ${state.data.training.length} prácticas.`;
  renderSituations();
  renderModules();
  renderRoutes();
  renderKir();
  renderLibrary();
  renderTraining();
  renderRoles();
  renderInventory();
  renderLedgerSetup();
  renderLedger();
  renderRecommendations();
  renderDiagrams();
  renderPrintpacks();
  renderBiomes();
}

function setView(viewName) {
  document.querySelectorAll(".nav-item").forEach((item) => {
    item.classList.toggle("active", item.dataset.view === viewName);
  });
  document.querySelectorAll(".view").forEach((view) => {
    view.classList.toggle("active", view.id === `${viewName}View`);
  });
}

function renderSituations() {
  els.situationGrid.innerHTML = state.data.situations.map((situation) => `
    <button class="situation-button ${escapeHtml(situation.severity)}" type="button" data-route="${escapeHtml(situation.route)}">
      <strong>${escapeHtml(situation.button)}</strong>
      <span>${escapeHtml(situation.title)}</span>
      <span class="chip">${escapeHtml(situation.severity)}</span>
    </button>
  `).join("");

  els.situationGrid.querySelectorAll("[data-route]").forEach((button) => {
    button.addEventListener("click", () => openRoute(button.dataset.route));
  });

  els.biomeQuickGrid.innerHTML = state.data.biomes.map((biome) => `
    <article class="biome-card">
      <h3>${escapeHtml(biome.title)}</h3>
      <p>${escapeHtml(biome.summary)}</p>
      <div class="meta-line">${biome.kills_first.slice(0, 4).map(chip).join("")}</div>
    </article>
  `).join("");
}

function renderModules() {
  els.moduleGrid.innerHTML = (state.data.modules || []).map((module) => {
    const noteCount = (module.notes || []).filter(findNote).length;
    const routeCount = (module.routes || []).filter((id) => state.data.routes.some((route) => route.id === id)).length;
    return `
      <article class="note-card">
        <p class="eyebrow">${escapeHtml(module.id)} · ${escapeHtml(module.status)} · ${escapeHtml(module.phase)}</p>
        <h3>${escapeHtml(module.title)}</h3>
        <p>${escapeHtml(module.description)}</p>
        <div class="meta-line">
          ${chip(`${noteCount}/${(module.notes || []).length} notas`)}
          ${chip(`${routeCount}/${(module.routes || []).length} rutas`)}
        </div>
        <div class="module-links">
          ${(module.routes || []).map((routeId) => `<button class="secondary-action" type="button" data-open-route="${escapeHtml(routeId)}">${escapeHtml(routeId.replace("ROUTE-", ""))}</button>`).join("")}
          ${(module.notes || []).slice(0, 8).map((noteId) => `<button class="secondary-action" type="button" data-open-note="${escapeHtml(noteId)}">${escapeHtml(noteId)}</button>`).join("")}
        </div>
      </article>
    `;
  }).join("") || emptyState("No hay módulos cargados.");

  bindNoteButtons(els.moduleGrid);
}

function renderRoutes() {
  els.routesList.innerHTML = state.data.routes.map((route) => {
    const completed = getCompletedSteps(route);
    const total = route.steps?.length || 0;
    return `
      <article class="route-card">
        <div>
          <p class="eyebrow">${escapeHtml(route.id)} · ${escapeHtml(route.severity)}</p>
          <h3>${escapeHtml(route.title)}</h3>
          <p>${escapeHtml(route.trigger || "")}</p>
          <div class="meta-line">
            ${chip(route.time_limit || "sin límite")}
            ${chip(`${completed}/${total} pasos`)}
          </div>
        </div>
        <div class="route-actions">
          <button class="primary-action" type="button" data-open-route="${escapeHtml(route.id)}">Iniciar</button>
        </div>
      </article>
    `;
  }).join("");

  els.routesList.querySelectorAll("[data-open-route]").forEach((button) => {
    button.addEventListener("click", () => openRoute(button.dataset.openRoute));
  });
}

function renderKir() {
  const kir = state.data.notes.filter((note) => note.type === "KIR").sort(compareById);
  els.kirGrid.innerHTML = kir.map((note) => noteCard(note, true)).join("") || emptyState("No hay notas KIR cargadas.");
  bindNoteButtons(els.kirGrid);
}

function renderLibrary() {
  const query = normalizeText(state.query);
  const notes = state.data.notes
    .filter((note) => state.type === "all" || note.type === state.type)
    .filter((note) => state.mode === "all" || note.mode === state.mode)
    .filter((note) => !query || searchableText(note).includes(query))
    .sort(compareById);

  els.libraryList.innerHTML = notes.map((note) => `
    <article class="route-card">
      <div>
        <p class="eyebrow">${escapeHtml(note.id)} · ${escapeHtml(note.type || "nota")}</p>
        <h3>${escapeHtml(note.title)}</h3>
        <p>${escapeHtml(note.source_file || note.content_path || "")}</p>
        <div class="meta-line">
          ${chip(note.mode || "sin modo")}
          ${note.printable ? chip("imprimible") : ""}
          ${note.trainable ? chip("entrenable") : ""}
        </div>
      </div>
      <button class="secondary-action" type="button" data-open-note="${escapeHtml(note.id)}">Leer</button>
    </article>
  `).join("") || emptyState("No hay resultados para ese filtro.");

  bindNoteButtons(els.libraryList);
}

function renderTraining() {
  els.trainingList.innerHTML = state.data.training.map((item) => `
    <article class="training-card">
      <p class="eyebrow">${escapeHtml(item.category)} · ${escapeHtml(item.level)} · ${escapeHtml(item.duration)}</p>
      <h3>${escapeHtml(item.title)}</h3>
      <p><strong>Objetivo:</strong> ${escapeHtml(item.objective)}</p>
      <ol>${item.practice.map((step) => `<li>${escapeHtml(step)}</li>`).join("")}</ol>
      <p><strong>Condición de aprobación:</strong> ${escapeHtml(item.pass_condition)}</p>
      <div class="meta-line">${(item.related_notes || []).map((id) => `<button class="secondary-action" type="button" data-open-note="${escapeHtml(id)}">${escapeHtml(id)}</button>`).join("")}</div>
    </article>
  `).join("") || emptyState("No hay prácticas cargadas.");

  bindNoteButtons(els.trainingList);
}

function renderRoles() {
  els.rolesGrid.innerHTML = (state.data.roles || []).map((role) => {
    const assigned = state.roleAssignments[role.id] || "";
    return `
      <article class="note-card">
        <p class="eyebrow">${escapeHtml(role.id)}${role.required_default ? " · base" : ""}</p>
        <h3>${escapeHtml(role.title)}</h3>
        <p>${escapeHtml(role.description)}</p>
        ${listBlock("Responsabilidades", role.responsibilities || [])}
        <label class="search-box">
          <span>Asignado a</span>
          <input type="text" value="${escapeHtml(assigned)}" placeholder="Nombre o iniciales" data-role-assignment="${escapeHtml(role.id)}" />
        </label>
      </article>
    `;
  }).join("") || emptyState("No hay roles cargados.");

  els.rolesGrid.querySelectorAll("[data-role-assignment]").forEach((input) => {
    input.addEventListener("input", () => {
      state.roleAssignments[input.dataset.roleAssignment] = input.value;
      saveStore("roleAssignments", state.roleAssignments);
    });
  });
}

function renderInventory() {
  els.inventoryList.innerHTML = state.data.inventory.map((group) => `
    <article class="inventory-card">
      <p class="eyebrow">${escapeHtml(group.category)}</p>
      <h3>${escapeHtml(group.title)}</h3>
      ${group.items.map((item) => inventoryRow(group, item)).join("")}
    </article>
  `).join("");

  els.inventoryList.querySelectorAll("[data-inventory-item]").forEach((input) => {
    input.addEventListener("input", () => {
      state.inventory[input.dataset.inventoryItem] = Number(input.value || 0);
      saveStore("inventory", state.inventory);
    });
  });
}

function inventoryRow(group, item) {
  const current = state.inventory[item.id] ?? 0;
  const status = Number(current) >= Number(item.minimum) ? "OK" : "Falta";
  return `
    <label class="qty-row">
      <span>
        <strong>${escapeHtml(item.name)}</strong><br />
        <span class="muted">mínimo ${escapeHtml(String(item.minimum))} ${escapeHtml(item.unit)} · ${item.critical ? "crítico" : "útil"} · ${status}</span>
      </span>
      <input type="number" min="0" step="1" value="${escapeHtml(String(current))}" data-inventory-item="${escapeHtml(item.id)}" aria-label="${escapeHtml(item.name)}" />
    </label>
  `;
}

function renderLedgerSetup() {
  const schema = state.data.ledgerSchema || {};
  const movementTypes = schema.movement_types || [];
  const items = inventoryItems();
  const today = new Date().toISOString().slice(0, 10);

  if (els.ledgerDate && !els.ledgerDate.value) els.ledgerDate.value = today;
  if (els.ledgerType) {
    els.ledgerType.innerHTML = movementTypes.map((type) => `<option value="${escapeHtml(type.id)}">${escapeHtml(type.label)}</option>`).join("");
  }
  if (els.ledgerItem) {
    els.ledgerItem.innerHTML = items.map((item) => `<option value="${escapeHtml(item.id)}">${escapeHtml(item.category)} · ${escapeHtml(item.name)}</option>`).join("");
  }
}

function renderLedger() {
  const entries = [...state.ledger].reverse();
  els.ledgerList.innerHTML = entries.map((entry) => `
    <article class="route-card">
      <div>
        <p class="eyebrow">${escapeHtml(entry.date)} · ${escapeHtml(entry.type)}</p>
        <h3>${escapeHtml(entry.itemName || entry.itemId)}</h3>
        <p>${escapeHtml(entry.notes || "Sin observaciones")}</p>
        <div class="meta-line">
          ${chip(`cantidad ${entry.quantity || 0}`)}
          ${entry.location ? chip(entry.location) : ""}
          ${entry.responsible ? chip(entry.responsible) : ""}
        </div>
      </div>
      <button class="secondary-action" type="button" data-delete-ledger="${escapeHtml(entry.id)}">Borrar</button>
    </article>
  `).join("") || emptyState("Todavía no hay registros.");

  els.ledgerList.querySelectorAll("[data-delete-ledger]").forEach((button) => {
    button.addEventListener("click", () => {
      state.ledger = state.ledger.filter((entry) => entry.id !== button.dataset.deleteLedger);
      saveStore("ledger", state.ledger);
      renderLedger();
    });
  });
}

function addLedgerEntry() {
  const item = inventoryItems().find((candidate) => candidate.id === els.ledgerItem.value);
  const entry = {
    id: `LOG-${Date.now()}`,
    date: els.ledgerDate.value,
    type: els.ledgerType.value,
    itemId: els.ledgerItem.value,
    itemName: item?.name || els.ledgerItem.value,
    quantity: Number(els.ledgerQty.value || 0),
    location: els.ledgerLocation.value.trim(),
    responsible: els.ledgerResponsible.value.trim(),
    notes: els.ledgerNotes.value.trim()
  };
  state.ledger.push(entry);
  saveStore("ledger", state.ledger);
  els.ledgerQty.value = "";
  els.ledgerLocation.value = "";
  els.ledgerResponsible.value = "";
  els.ledgerNotes.value = "";
  renderLedger();
}

function renderRecommendations() {
  els.recommendationList.innerHTML = (state.data.recommendations || []).map((rec) => `
    <article class="training-card">
      <p class="eyebrow">${escapeHtml(rec.id)}</p>
      <h3>${escapeHtml(rec.title)}</h3>
      <div class="meta-line">${(rec.applies_to_routes || []).map((routeId) => `<button class="secondary-action" type="button" data-open-route="${escapeHtml(routeId)}">${escapeHtml(routeId.replace("ROUTE-", ""))}</button>`).join("")}</div>
      <ul>${(rec.recommendations || []).map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
      <div class="meta-line">${(rec.feeds || []).map(chip).join("")}</div>
    </article>
  `).join("") || emptyState("No hay recomendaciones cargadas.");

  bindNoteButtons(els.recommendationList);
}

function renderDiagrams() {
  const query = normalizeText(state.diagramQuery);
  const diagrams = (state.data.diagrams || [])
    .filter((diagram) => !query || normalizeText(`${diagram.id} ${diagram.title} ${diagram.file}`).includes(query))
    .slice(0, 80);

  els.diagramGrid.innerHTML = diagrams.map((diagram) => `
    <article class="diagram-card">
      <img src="${escapeHtml(diagram.file)}" alt="${escapeHtml(diagram.title)}" loading="lazy" />
      <div>
        <p class="eyebrow">${escapeHtml(diagram.id.split("_")[0] || "SVG")}</p>
        <h3>${escapeHtml(diagram.title)}</h3>
      </div>
    </article>
  `).join("") || emptyState("No hay diagramas para esa búsqueda.");
}

function renderPrintpacks() {
  els.printpackList.innerHTML = state.data.printpacks.map((pack) => `
    <article class="printpack-card">
      <p class="eyebrow">${escapeHtml(pack.type)} · ${escapeHtml((pack.format || []).join(" / "))}</p>
      <h3>${escapeHtml(pack.title)}</h3>
      <p>${escapeHtml(pack.description)}</p>
      <div class="meta-line">${pack.items.map(chip).join("")}</div>
      <button class="primary-action" type="button" data-printpack="${escapeHtml(pack.id)}">Generar</button>
    </article>
  `).join("");

  els.printpackList.querySelectorAll("[data-printpack]").forEach((button) => {
    button.addEventListener("click", () => generatePrintpack(button.dataset.printpack));
  });
}

function renderBiomes() {
  els.biomeList.innerHTML = state.data.biomes.map((biome) => `
    <article class="biome-card">
      <p class="eyebrow">${escapeHtml(biome.id)}</p>
      <h3>${escapeHtml(biome.title)}</h3>
      <p>${escapeHtml(biome.summary)}</p>
      ${listBlock("Mata primero", biome.kills_first)}
      ${listBlock("Prioridades", biome.first_priorities || biome.water || [])}
      ${listBlock("Errores fatales", biome.fatal_errors)}
    </article>
  `).join("");
}

async function openNote(id) {
  const note = findNote(id);
  if (!note) return;

  els.readerKicker.textContent = `${note.id} · ${note.type || "nota"}`;
  els.readerTitle.textContent = note.title;
  els.readerMeta.innerHTML = [
    chip(note.mode || "sin modo"),
    chip(note.phase || "sin fase"),
    ...(note.biomes || []).map(chip)
  ].join("");
  els.readerContent.innerHTML = "<p>Cargando contenido...</p>";
  els.readerDialog.showModal();

  try {
    const response = await fetch(note.content_path);
    if (!response.ok) throw new Error(`${response.status} ${response.statusText}`);
    const markdown = await response.text();
    els.readerContent.innerHTML = renderMarkdown(markdown);
    bindInternalLinks(els.readerContent);
  } catch (error) {
    els.readerContent.innerHTML = `<div class="empty-state">No se pudo leer <code>${escapeHtml(note.content_path || "")}</code><br>${escapeHtml(error.message)}</div>`;
  }
}

function openRoute(id) {
  const route = state.data.routes.find((item) => item.id === id);
  if (!route) return;

  els.routeSeverity.textContent = `${route.id} · ${route.severity} · ${route.time_limit || ""}`;
  els.routeTitle.textContent = route.title;
  els.routeBody.innerHTML = routeTemplate(route);
  els.routeDialog.showModal();

  els.routeBody.querySelectorAll("[data-step]").forEach((checkbox) => {
    checkbox.addEventListener("change", () => {
      const steps = state.routeProgress[route.id] || {};
      steps[checkbox.dataset.step] = checkbox.checked;
      state.routeProgress[route.id] = steps;
      saveStore("routeProgress", state.routeProgress);
      renderRoutes();
    });
  });

  els.routeBody.querySelectorAll("[data-open-note]").forEach((button) => {
    button.addEventListener("click", () => openNote(button.dataset.openNote));
  });

  els.routeBody.querySelector("[data-route-print]")?.addEventListener("click", () => printRoute(route));
}

function routeTemplate(route) {
  const progress = state.routeProgress[route.id] || {};
  const relatedNotes = route.related_notes || [];
  const recommendations = recommendationsForRoute(route.id);
  return `
    <section class="panel">
      <p><strong>Disparador:</strong> ${escapeHtml(route.trigger || "")}</p>
      <div class="meta-line">
        ${(route.roles || []).map((role) => chip(`${role.id}${role.required ? " requerido" : ""}`)).join("")}
      </div>
    </section>
    <section>
      ${(route.steps || []).map((step) => `
        <label class="route-step">
          <input type="checkbox" data-step="${escapeHtml(step.id)}" ${progress[step.id] ? "checked" : ""} />
          <span>
            <h4>${escapeHtml(step.title)} <span class="chip">${escapeHtml(step.time || "")}</span></h4>
            <p>${escapeHtml(step.instruction || "")}</p>
          </span>
        </label>
      `).join("")}
    </section>
    <section class="panel">
      <h3>Condiciones de cierre</h3>
      <ul>${(route.close_conditions || []).map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
      <h3>Notas relacionadas</h3>
      <div class="meta-line">${relatedNotes.map((noteId) => `<button class="secondary-action" type="button" data-open-note="${escapeHtml(noteId)}">${escapeHtml(noteId)}</button>`).join("")}</div>
      ${recommendations.length ? `<h3>Después de la crisis</h3><ul>${recommendations.flatMap((rec) => rec.recommendations).map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>` : ""}
      <button class="primary-action" type="button" data-route-print>Generar reporte</button>
    </section>
  `;
}

async function generatePrintpack(packId) {
  const pack = state.data.printpacks.find((item) => item.id === packId);
  if (!pack) return;
  els.printPreview.innerHTML = `<div class="print-sheet"><h2>${escapeHtml(pack.title)}</h2><p>${escapeHtml(pack.description)}</p><p>Cargando contenido...</p></div>`;

  const sheets = [];
  for (const id of pack.items) {
    const note = findNote(id);
    if (!note) continue;
    const content = await safeFetchText(note.content_path);
    sheets.push(`
      <article class="print-sheet">
        <h2>${escapeHtml(note.id)} · ${escapeHtml(note.title)}</h2>
        <div>${renderMarkdown(extractPrintableSummary(content))}</div>
      </article>
    `);
  }

  els.printPreview.innerHTML = `
    <article class="print-sheet">
      <h2>${escapeHtml(pack.title)}</h2>
      <p>${escapeHtml(pack.description)}</p>
      <p><strong>Formato sugerido:</strong> ${escapeHtml((pack.format || []).join(" / "))}</p>
    </article>
    ${sheets.join("")}
  `;
  setView("printpacks");
}

function printRoute(route) {
  const progress = state.routeProgress[route.id] || {};
  const completed = (route.steps || []).filter((step) => progress[step.id]).length;
  els.printPreview.innerHTML = `
    <article class="print-sheet">
      <h2>${escapeHtml(route.report_title || route.title)}</h2>
      <p><strong>Ruta:</strong> ${escapeHtml(route.id)} · ${escapeHtml(route.title)}</p>
      <p><strong>Avance:</strong> ${completed}/${(route.steps || []).length} pasos críticos.</p>
      <h3>Pasos</h3>
      <ol>${(route.steps || []).map((step) => `<li>${progress[step.id] ? "[x]" : "[ ]"} ${escapeHtml(step.title)} - ${escapeHtml(step.instruction || "")}</li>`).join("")}</ol>
      <h3>Condiciones de cierre</h3>
      <ul>${(route.close_conditions || []).map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
    </article>
  `;
  els.routeDialog.close();
  setView("printpacks");
}

function answerLocalQuestion() {
  const question = els.assistantQuestion.value.trim();
  const normalized = normalizeText(question);
  if (!normalized) {
    els.assistantAnswer.innerHTML = emptyState("Describe una situación para buscar rutas y fuentes.");
    return;
  }

  const routeScores = (state.data.routes || []).map((route) => {
    const haystack = normalizeText([
      route.id,
      route.title,
      route.trigger,
      ...(route.related_notes || []),
      ...(route.steps || []).map((step) => `${step.title} ${step.instruction}`).join(" ")
    ].join(" "));
    return { route, score: scoreText(normalized, haystack) };
  }).filter((item) => item.score > 0).sort((a, b) => b.score - a.score).slice(0, 3);

  const noteScores = (state.data.notes || []).map((note) => ({
    note,
    score: scoreText(normalized, searchableText(note))
  })).filter((item) => item.score > 0).sort((a, b) => b.score - a.score).slice(0, 5);

  const recScores = (state.data.recommendations || []).map((rec) => ({
    rec,
    score: scoreText(normalized, normalizeText([rec.title, ...(rec.trigger_keywords || []), ...(rec.recommendations || [])].join(" ")))
  })).filter((item) => item.score > 0).sort((a, b) => b.score - a.score).slice(0, 3);

  els.assistantAnswer.innerHTML = `
    <article class="panel">
      <p class="eyebrow">Respuesta local</p>
      <h3>Prioridad sugerida</h3>
      <p>${routeScores[0] ? escapeHtml(routeScores[0].route.trigger || routeScores[0].route.title) : "No encontré una ruta exacta. Empieza por Evaluación rápida de la situación."}</p>
      <div class="meta-line">
        ${routeScores.length ? routeScores.map(({ route }) => `<button class="primary-action" type="button" data-open-route="${escapeHtml(route.id)}">${escapeHtml(route.title)}</button>`).join("") : `<button class="primary-action" type="button" data-open-route="ROUTE-KIR-00-ASSESSMENT">Evaluar situación</button>`}
      </div>
    </article>
    <article class="panel">
      <h3>Fuentes Cassandra</h3>
      <div class="meta-line">${noteScores.map(({ note }) => `<button class="secondary-action" type="button" data-open-note="${escapeHtml(note.id)}">${escapeHtml(note.id)} · ${escapeHtml(note.title)}</button>`).join("") || "Sin coincidencias directas."}</div>
    </article>
    <article class="panel">
      <h3>Refuerzos recomendados</h3>
      <ul>${recScores.flatMap(({ rec }) => rec.recommendations || []).slice(0, 8).map((item) => `<li>${escapeHtml(item)}</li>`).join("") || "<li>Revisa inventario, roles y entrenamiento básico.</li>"}</ul>
    </article>
  `;

  bindNoteButtons(els.assistantAnswer);
}

function populateFilters() {
  const notes = state.data.notes || [];
  const types = unique(notes.map((note) => note.type).filter(Boolean));
  const modes = unique(notes.map((note) => note.mode).filter(Boolean));
  els.typeFilter.innerHTML = `<option value="all">Todos</option>${types.map((type) => `<option value="${escapeHtml(type)}">${escapeHtml(type)}</option>`).join("")}`;
  els.modeFilter.innerHTML = `<option value="all">Todos los modos</option>${modes.map((mode) => `<option value="${escapeHtml(mode)}">${escapeHtml(mode)}</option>`).join("")}`;
}

function noteCard(note, showRoute) {
  const routeButtons = showRoute ? (note.routes || []).map((routeId) => `<button class="secondary-action" type="button" data-open-route="${escapeHtml(routeId)}">Ruta</button>`).join("") : "";
  return `
    <article class="note-card">
      <p class="eyebrow">${escapeHtml(note.id)} · ${escapeHtml(note.phase || "")}</p>
      <h3>${escapeHtml(note.title)}</h3>
      <p>${escapeHtml((note.aliases || []).slice(0, 4).join(" · "))}</p>
      <div class="meta-line">
        <button class="primary-action" type="button" data-open-note="${escapeHtml(note.id)}">Leer</button>
        ${routeButtons}
      </div>
    </article>
  `;
}

function bindNoteButtons(root) {
  root.querySelectorAll("[data-open-note]").forEach((button) => {
    button.addEventListener("click", () => openNote(button.dataset.openNote));
  });
  root.querySelectorAll("[data-open-route]").forEach((button) => {
    button.addEventListener("click", () => openRoute(button.dataset.openRoute));
  });
}

function bindInternalLinks(root) {
  root.querySelectorAll("[data-wikilink]").forEach((link) => {
    link.addEventListener("click", () => {
      const note = findNote(link.dataset.wikilink);
      if (note) openNote(note.id);
    });
  });
}

function renderMarkdown(markdown) {
  let text = stripFrontmatter(markdown || "");
  text = escapeHtml(text);
  text = text.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_, target, label) => {
    const display = label || target;
    return `<button class="secondary-action" type="button" data-wikilink="${escapeHtml(target)}">${escapeHtml(display)}</button>`;
  });
  text = text.replace(/^###### (.+)$/gim, "<h6>$1</h6>");
  text = text.replace(/^##### (.+)$/gim, "<h5>$1</h5>");
  text = text.replace(/^#### (.+)$/gim, "<h4>$1</h4>");
  text = text.replace(/^### (.+)$/gim, "<h3>$1</h3>");
  text = text.replace(/^## (.+)$/gim, "<h2>$1</h2>");
  text = text.replace(/^# (.+)$/gim, "<h1>$1</h1>");
  text = text.replace(/^&gt; \[!([a-z]+)\]\s*(.*)$/gim, '<div class="callout"><strong>$1</strong> $2</div>');
  text = text.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  text = text.replace(/`([^`]+)`/g, "<code>$1</code>");
  text = renderTables(text);
  text = renderLists(text);
  text = text.split(/\n{2,}/).map((block) => {
    const trimmed = block.trim();
    if (!trimmed) return "";
    if (/^<(h\d|ul|ol|table|div|pre|blockquote)/.test(trimmed)) return trimmed;
    return `<p>${trimmed.replace(/\n/g, "<br>")}</p>`;
  }).join("\n");
  return text || "<p>Nota vacía.</p>";
}

function renderTables(text) {
  return text.replace(/((?:^\|.+\|\n?){2,})/gim, (table) => {
    const rows = table.trim().split("\n").filter((line) => !/^\|[\s:|-]+\|$/.test(line));
    if (rows.length < 2) return table;
    const htmlRows = rows.map((row, index) => {
      const cells = row.split("|").slice(1, -1).map((cell) => cell.trim());
      const tag = index === 0 ? "th" : "td";
      return `<tr>${cells.map((cell) => `<${tag}>${cell}</${tag}>`).join("")}</tr>`;
    }).join("");
    return `<table>${htmlRows}</table>`;
  });
}

function renderLists(text) {
  const lines = text.split("\n");
  const out = [];
  let inUl = false;
  let inOl = false;
  for (const line of lines) {
    if (/^\s*[-*]\s+/.test(line)) {
      if (!inUl) {
        out.push("<ul>");
        inUl = true;
      }
      out.push(`<li>${line.replace(/^\s*[-*]\s+/, "")}</li>`);
      continue;
    }
    if (/^\s*\d+\.\s+/.test(line)) {
      if (!inOl) {
        out.push("<ol>");
        inOl = true;
      }
      out.push(`<li>${line.replace(/^\s*\d+\.\s+/, "")}</li>`);
      continue;
    }
    if (inUl) {
      out.push("</ul>");
      inUl = false;
    }
    if (inOl) {
      out.push("</ol>");
      inOl = false;
    }
    out.push(line);
  }
  if (inUl) out.push("</ul>");
  if (inOl) out.push("</ol>");
  return out.join("\n");
}

function stripFrontmatter(markdown) {
  return markdown.replace(/^---\s*[\s\S]*?\s*---\s*/, "").replace(/^---\s*/, "");
}

function extractPrintableSummary(markdown) {
  const clean = stripFrontmatter(markdown || "");
  const lines = clean.split("\n");
  const useful = lines.filter((line) => !line.trim().startsWith("- [") && line.trim() !== "---");
  return useful.slice(0, 120).join("\n");
}

async function safeFetchText(path) {
  try {
    const response = await fetch(path);
    if (!response.ok) throw new Error(response.statusText);
    return response.text();
  } catch {
    return `No se pudo cargar ${path}`;
  }
}

function recommendationsForRoute(routeId) {
  return (state.data.recommendations || []).filter((rec) => (rec.applies_to_routes || []).includes(routeId));
}

function inventoryItems() {
  return (state.data.inventory || []).flatMap((group) =>
    (group.items || []).map((item) => ({ ...item, category: group.category, groupTitle: group.title }))
  );
}

function getCompletedSteps(route) {
  const progress = state.routeProgress[route.id] || {};
  return (route.steps || []).filter((step) => progress[step.id]).length;
}

function findNote(idOrTitle) {
  const query = normalizeText(idOrTitle);
  return state.data.notes.find((note) => {
    const ids = [note.id, note.title, note.content_path, ...(note.aliases || [])].map(normalizeText);
    return ids.includes(query) || ids.some((item) => item.includes(query));
  });
}

function searchableText(note) {
  return normalizeText([note.id, note.title, note.type, note.mode, note.phase, note.source_file, ...(note.aliases || []), ...(note.biomes || [])].join(" "));
}

function compareById(a, b) {
  return String(a.id).localeCompare(String(b.id), "es", { numeric: true, sensitivity: "base" });
}

function unique(values) {
  return [...new Set(values)].sort((a, b) => String(a).localeCompare(String(b), "es"));
}

function scoreText(query, haystack) {
  const terms = query.split(/\s+/).filter((term) => term.length > 2);
  return terms.reduce((score, term) => score + (haystack.includes(term) ? 1 : 0), 0);
}

function chip(text) {
  return `<span class="chip">${escapeHtml(String(text))}</span>`;
}

function listBlock(title, items = []) {
  if (!items.length) return "";
  return `<h4>${escapeHtml(title)}</h4><ul>${items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`;
}

function emptyState(text) {
  return `<div class="empty-state">${escapeHtml(text)}</div>`;
}

function normalizeText(value) {
  return String(value || "")
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "");
}

function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

function loadStore(key, fallback) {
  try {
    const raw = localStorage.getItem(`${STORE_KEY}:${key}`);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function saveStore(key, value) {
  localStorage.setItem(`${STORE_KEY}:${key}`, JSON.stringify(value));
}

function updateOnlineStatus() {
  const online = navigator.onLine;
  els.statusPill.textContent = online ? "online" : "offline";
  els.statusPill.classList.toggle("online", online);
  els.statusPill.classList.toggle("offline", !online);
}

function registerServiceWorker() {
  if (!("serviceWorker" in navigator)) return;
  navigator.serviceWorker.register("./sw.js").catch((error) => {
    console.warn("No se pudo registrar service worker", error);
  });
}
