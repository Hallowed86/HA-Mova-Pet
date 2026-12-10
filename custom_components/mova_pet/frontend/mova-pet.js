// The approved brand image embedded for the overview header.
const brandImage = "data:image/webp;base64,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";

const groups = {
  feeder: {
    title: "Futterautomat", icon: "mdi:bowl-mix-outline",
    metrics: {
      bowl_weight: "Futter im Napf",
      bowl_status: "Napfstatus",
      last_feed_portions: "Portionen bei letzter Ausgabe",
      last_feed: "Letzte Ausgabe",
    },
  },
  litter: {
    title: "Katzentoilette", icon: "mdi:cat",
    metrics: {
      toilet_visits_today: "Besuche heute",
      urine_today: "Urin heute",
      feces_today: "Kot heute",
      raw_weight: "Letzte Rohmessung",
      last_toilet_visit: "Letzter Besuch",
    },
  },
  maintenance: {
    title: "Wartung", icon: "mdi:tools",
    metrics: {
      liner_remaining: "Schutzunterlage (Schätzung)",
      waste_bin_report: "Letzter Behälterbericht",
      last_cleaning: "Letzte Reinigung",
    },
  },
};

const views = {
  overview: "Heute",
  cats: "Tiere",
  statistics: "Verlauf",
  devices: "Geräte",
  settings: "Einstellungen",
  feeder: groups.feeder.title,
  litter: groups.litter.title,
  maintenance: groups.maintenance.title,
};

const css = `
  :host { display:block; color:var(--primary-text-color); }
  .surface { color:var(--primary-text-color); background:var(--mova-surface, transparent); }
  .surface[data-theme="light"] {
    color-scheme:light; --mova-surface:#f5f7fa; --primary-text-color:#20262c;
    --secondary-text-color:#526071; --card-background-color:#fff;
    --secondary-background-color:#edf0f5; --divider-color:#d4dce6; --primary-color:#275893;
  }
  .surface[data-theme="dark"] {
    color-scheme:dark; --mova-surface:#12161b; --primary-text-color:#f4f3ef;
    --secondary-text-color:#aab3be; --card-background-color:#191e25;
    --secondary-background-color:#222831; --divider-color:#353d48; --primary-color:#a9c8ee;
  }
  .settings-dialog {
    width:min(580px, calc(100vw - 28px)); max-height:calc(100dvh - 28px);
    padding:0; border:1px solid var(--divider-color); border-radius:16px;
    background:var(--card-background-color); color:var(--primary-text-color);
  }
  .settings-dialog::backdrop { background:rgb(0 0 0 / .55); }
  .settings-header { position:sticky; top:0; z-index:1; display:flex; align-items:center;
    justify-content:space-between; gap:12px; padding:14px 18px; background:var(--card-background-color);
    border-bottom:1px solid var(--divider-color); }
  .settings-header button { font:inherit; border:1px solid var(--divider-color); border-radius:8px;
    color:var(--primary-text-color); background:var(--secondary-background-color); padding:6px 10px; cursor:pointer; }
  .preferences { display:grid; gap:12px; padding:16px; }
  .nav-actions { display:flex; flex-wrap:wrap; gap:inherit; margin-inline-start:auto; }
  @media (max-width:440px) { .nav-actions { margin-inline-start:0; } }
  .preferences .tile > * + * { margin-top:10px; }
  .preferences label { display:flex; gap:10px; align-items:center; flex-wrap:wrap; }
  .preferences input { accent-color:var(--primary-color); }
  .history-filter { display:flex; align-items:center; gap:10px; flex-wrap:wrap; }
  .history-filter select,.preferences select,.preferences button { font:inherit; color:var(--primary-text-color);
    border:1px solid var(--divider-color); border-radius:8px;
    background:var(--secondary-background-color); padding:7px 10px; }
  .preferences button { cursor:pointer; }
  .camera-action { margin-top:10px; padding:7px 10px; font:inherit; cursor:pointer;
    color:var(--primary-text-color); background:var(--secondary-background-color);
    border:1px solid var(--divider-color); border-radius:8px; }
  .preferences a { margin-top:0; }
  * { box-sizing:border-box; }
  h1,h2,h3,p { margin:0; }
  h1 { font-size:clamp(1.75rem,5vw,2.75rem); line-height:1.12; }
  h2 { font-size:1.2rem; }
  h3 { font-size:1.05rem; }
  .page { max-width:1100px; margin:auto; padding:clamp(16px,4vw,48px); }
  .hero { display:flex; align-items:center; gap:14px; padding:8px 0 16px;
    margin-bottom:12px; border-bottom:1px solid var(--divider-color); }
  .mark { display:block; flex:none; width:clamp(44px,9vw,64px); height:auto; }
  nav { display:flex; flex-wrap:wrap; gap:8px; margin:0 0 20px; }
  nav button { font:inherit; border-radius:999px; padding:9px 14px; cursor:pointer;
    color:var(--primary-text-color); background:var(--card-background-color);
    border:1px solid var(--divider-color); }
  .main-nav { border-bottom:1px solid var(--divider-color); padding-bottom:12px; }
  .main-nav button { display:flex; align-items:center; gap:6px; border-radius:8px; }
  .main-nav ha-icon { --mdc-icon-size:18px; }
  .main-nav button[hidden] { display:none; }
  .today { display:grid; grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); gap:14px; align-items:start; }
  .today > section { min-width:0; display:grid; gap:12px; }
  .today.single-column { grid-template-columns:minmax(0,1fr); }
  .today-notices:empty { display:none; }
  .today .kpis { grid-template-columns:repeat(auto-fit,minmax(min(156px,100%),1fr)); gap:8px; }
  .today .section-title { display:flex; justify-content:space-between; align-items:baseline; gap:10px; }
  .today .tile { overflow-wrap:anywhere; }
  .today .activity li:last-child { padding-bottom:0; }
  .today .grid { grid-template-columns:1fr; }
  .device-overview > .grid { gap:0; }
  .card .today .device-overview > .grid > .tile,
  .today .device-overview > .grid > .tile {
    padding:12px 0 0; border:0; border-radius:0; background:transparent;
  }
  .today .device-overview > .grid > .tile + .tile {
    margin-top:12px; border-top:1px solid var(--divider-color);
  }
  .today .profile-avatar { width:64px; height:64px; }
  .today .notice { border-left:3px solid var(--warning-color, var(--primary-color)); }
  .today .notice p + p { margin-top:5px; }
  .card .today .tile { padding:14px; border:1px solid var(--divider-color); border-radius:12px; }
  @container (max-width:660px) {
    .today { grid-template-columns:minmax(0,1fr); }
    .main-nav { gap:5px; }
    .main-nav button { padding:7px 9px; }
    .main-nav ha-icon { display:none; }
  }
  @media (max-width:760px) {
    .today { grid-template-columns:minmax(0,1fr); }
    .main-nav { gap:5px; }
    .main-nav button { padding:7px 9px; }
    .main-nav ha-icon { display:none; }
  }
  nav button[aria-pressed="true"] {
    background:var(--secondary-background-color); color:var(--primary-color);
    border-color:var(--primary-color); }
  .insights { grid-column:1/-1; min-width:0; }
  .insights > * + * { margin-top:14px; }
  .profile { display:flex; align-items:center; gap:14px; }
  .profile ha-icon { color:var(--primary-color); }
  .profile-avatar { width:52px; height:52px; object-fit:cover; border-radius:50%; flex:none; }
  .device-links { margin:0; }
  .device-links label { display:flex; align-items:center; gap:9px; padding:9px 0;
    border-bottom:1px solid var(--divider-color); }
  .device-links input { accent-color:var(--primary-color); }
  .device-links p { margin-top:8px; }
  .kpis { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr)); gap:10px; }
  .kpi { padding:14px; }
  .kpi strong { display:block; font-size:clamp(1.05rem,3vw,1.55rem); margin-top:5px; }
  .details-grid { display:grid; align-items:start; grid-template-columns:repeat(auto-fit,minmax(min(325px,100%),1fr)); gap:14px; }
  .activity { list-style:none; margin:0; padding:0; }
  .activity li { display:grid; grid-template-columns:minmax(0,1fr) auto; gap:4px 12px;
    padding:9px 0; border-top:1px solid var(--divider-color); }
  .activity time { color:var(--secondary-text-color); text-align:right; white-space:nowrap; }
  .activity small { display:block; color:var(--secondary-text-color); }
  .weight-plot { position:relative; margin-top:10px; min-width:0; }
  .weight-plot svg { display:block; width:100%; height:auto; overflow:visible; }
  .weight-grid { stroke:var(--divider-color); stroke-width:1; }
  .weight-axis { fill:var(--primary-text-color); opacity:.85; font:14px system-ui,sans-serif; font-variant-numeric:tabular-nums; }
  .weight-line { fill:none; stroke:var(--primary-color); stroke-width:2.5; stroke-linejoin:round; }
  .weight-dot { fill:var(--primary-color); stroke:var(--card-background-color); stroke-width:2; pointer-events:none; }
  .weight-point { fill:transparent; cursor:pointer; outline:none; }
  .weight-point:hover + .weight-dot, .weight-point:focus + .weight-dot { stroke:var(--primary-text-color); }
  .weight-guide { stroke:var(--primary-color); stroke-width:1; stroke-dasharray:3 4; pointer-events:none; }
  .weight-tooltip {
    position:absolute; z-index:1; transform:translate(-50%,calc(-100% - 9px)); pointer-events:none;
    padding:6px 9px; white-space:nowrap; border:1px solid var(--divider-color); border-radius:8px;
    color:var(--primary-text-color); background:var(--card-background-color); font-size:.85rem;
    box-shadow:0 3px 12px rgb(0 0 0 / .2);
  }
  .weight-tooltip.below { transform:translate(-50%,9px); }
  .history-table { margin-top:12px; }
  .history-table summary { cursor:pointer; padding:6px 0; }
  .insights nav { margin-bottom:0; }
  .note,.activity time,.activity small { color:var(--primary-text-color); opacity:.82; }
  .scroll { overflow:auto; }
  table { width:100%; border-collapse:collapse; text-align:right; font-variant-numeric:tabular-nums; }
  caption { text-align:left; font-weight:600; padding-bottom:8px; }
  tr { border-bottom:1px solid var(--divider-color); }
  th,td { padding:8px; white-space:nowrap; }
  tr > :first-child { text-align:left; }
  .summary { display:grid; grid-template-columns:repeat(auto-fit,minmax(125px,1fr)); gap:8px; }
  .trend { display:flex; gap:4px; align-items:flex-end; padding:8px 0; min-height:58px; }
  .trend { overflow-x:auto; }
  .trend-day { flex:1; min-width:36px; display:grid; gap:4px; justify-items:center; }
  .trend-day button { width:100%; min-height:10px; height:var(--bar-height); padding:0;
    background:var(--primary-color); border:0; border-radius:3px 3px 0 0; cursor:pointer; }
  .trend-day button[data-empty] { background:var(--divider-color); }
  .trend-day span { font-size:.72rem; color:var(--primary-text-color); }
  .trend-label { margin-top:12px; }
  .summary div { padding:10px; border-radius:8px; background:var(--secondary-background-color); }
  .summary strong { display:block; font-size:1.35rem; margin-bottom:4px; }
  .card > .heading { margin-bottom:12px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr)); gap:14px; }
  .tile { padding:18px; border-radius:16px; background:var(--card-background-color);
    border:1px solid var(--divider-color); min-width:0; }
  .heading { display:flex; align-items:center; gap:9px; margin-bottom:10px; }
  .heading ha-icon { color:var(--primary-color); }
  .category-label { display:inline-flex; align-items:center; gap:5px; }
  .category-label ha-icon { --mdc-icon-size:16px; flex:none; }
  .category-label .urine { color:var(--info-color, var(--primary-color)); }
  .category-label .feces { color:var(--warning-color, var(--primary-color)); }
  dl { margin:0; }
  dl div { display:flex; flex-wrap:wrap; justify-content:space-between; gap:4px 12px;
    border-top:1px solid var(--divider-color); padding:9px 0; }
  dt,.empty { color:var(--secondary-text-color); }
  dd { margin:0; font-weight:600; overflow-wrap:anywhere; }
  .card { padding:16px; container-type:inline-size; }
  .card .tile { padding:10px 0 0; border:0; border-radius:0; }
  .card .grid { grid-template-columns:1fr; }
  .empty { padding:12px 0; }
  a { display:inline-block; margin-top:12px; color:var(--primary-color); }
`;

function element(tag, value, className) {
  const node = document.createElement(tag);
  if (value) node.textContent = value;
  if (className) node.className = className;
  return node;
}

function heading(tag, title, symbol) {
  const row = element("div", "", "heading");
  const icon = element("ha-icon");
  icon.setAttribute("icon", symbol);
  icon.setAttribute("aria-hidden", "true");
  row.append(icon, element(tag, title));
  return row;
}

const categoryIcons = {urine: "mdi:water", feces: "mdi:emoticon-poop"};

function categoryLabel(parent, label, category) {
  if (!Object.hasOwn(categoryIcons, category)) {
    parent.textContent = label;
    return parent;
  }
  const group = element("span", "", "category-label");
  const icon = element("ha-icon", "", category);
  icon.setAttribute("icon", categoryIcons[category]);
  icon.setAttribute("aria-hidden", "true");
  group.append(icon, element("span", label));
  parent.append(group);
  return parent;
}

function formatState(hass, state) {
  if (state.state === "unknown") return "Unbekannt";
  if (state.state === "unavailable") return "Nicht verfügbar";
  return hass.formatEntityState?.(state) ?? state.state;
}

function collect(hass, view, deviceFilter, inventory = []) {
  const registered = new Map(inventory.flatMap((device, index) =>
    Object.entries(device.metrics).map(([id, entity]) => [entity, {metric: id, index, name: device.name}]),
  ));
  const selected = ["overview", "devices"].includes(view) ? Object.keys(groups) : [view];
  const tiles = [];
  for (const group of selected) {
    const spec = groups[group];
    const devices = new Map();
    for (const [id, state] of Object.entries(hass.states)) {
      const fallback = registered.get(id);
      const metric = state.attributes.mova_pet_metric ?? fallback?.metric;
      if (!Object.hasOwn(spec.metrics, metric)) continue;
      const deviceId = hass.entities?.[id]?.device_id ?? fallback?.index;
      if (deviceFilter && deviceId !== deviceFilter) continue;
      const device = hass.devices?.[deviceId];
      const name = device?.name_by_user || device?.name || fallback?.name || spec.title;
      const entry = devices.get(deviceId) ?? { name, index: fallback?.index, rows: [] };
      entry.rows.push({ label: spec.metrics[metric], category: {urine_today:"urine", feces_today:"feces"}[metric], order: Object.keys(spec.metrics).indexOf(metric),
        value: formatState(hass, state) });
      devices.set(deviceId, entry);
    }
    if (group !== "maintenance" && !deviceFilter) {
      for (const [index, device] of inventory.entries()) {
        const registeredEntity = Object.values(device.metrics)
          .find(id => hass.entities?.[id]?.device_id);
        const key = hass.entities?.[registeredEntity]?.device_id ?? index;
        if (device.family === (group === "feeder" ? "feeder" : "litterbox") && !devices.has(key)) {
          const rows = device.support === "unmapped"
            ? [{label: "Modell", value: device.model}, {label: "Sensorwerte", value: "API-Zuordnung offen"}]
            : [{label: "Sensorwerte", value: "Zurzeit nicht verfügbar"}];
          devices.set(key, {name: device.name, index, rows});
        }
      }
    }
    for (const { name, index, rows } of devices.values()) {
      rows.sort((a, b) => (a.order ?? 0) - (b.order ?? 0));
      const camera = view === "devices" && group !== "maintenance" ? inventory[index]?.camera : null;
      tiles.push({ title: group === "maintenance" ? `Wartung · ${name}` : name,
        icon: spec.icon, rows, camera: hass.states[camera] ? camera : null });
    }
  }
  return tiles;
}

function updateGrid(grid, tiles) {
  const signature = JSON.stringify(tiles);
  if (grid.signature === signature) return;
  grid.signature = signature;
  grid.replaceChildren();
  if (!tiles.length) {
    grid.append(element("p", "Keine passenden MOVA-Pet-Sensoren verfügbar.", "empty"));
    return;
  }
  for (const tile of tiles) {
    const section = element("section", "", "tile");
    section.append(heading("h3", tile.title, tile.icon));
    const list = element("dl");
    for (const { label, value, category } of tile.rows) {
      const row = element("div");
      row.append(categoryLabel(element("dt"), label, category), element("dd", value));
      list.append(row);
    }
    section.append(list);
    if (tile.camera) {
      const button = element("button", "Live-Kamera öffnen", "camera-action");
      button.type = "button";
      button.addEventListener("click", () => {
        button.dispatchEvent(new CustomEvent("hass-more-info", {
          detail: {entityId: tile.camera}, bubbles: true, composed: true,
        }));
      });
      section.append(button);
    }
    grid.append(section);
  }
}

const periods = [[1, "Heute"], [7, "7 Tage"], [30, "30 Tage"], [365, "Jahr (365 Tage)"]];
const isInsights = (view) => ["overview", "cats", "statistics", "devices"].includes(view);

const gramsAsKg = (weight) => (weight / 1000).toLocaleString("de-DE", {
  minimumFractionDigits: 2, maximumFractionDigits: 3,
}) + " kg";
const shortDate = (date) => date.slice(5).split("-").reverse().join(".") + ".";
const labels = {
  visit: "Toilettenbesuch", cleaning: "Reinigung", feed: "Futterausgabe",
};
const classification = {1: ["Urin", "urine"], 2: ["Kot", "feces"]};

function metricCards(metrics) {
  const grid = element("div", "", "kpis");
  for (const [label, value, note, category] of metrics) {
    const card = element("section", "", "tile kpi");
    card.append(categoryLabel(element("p", "", "note"), label, category), element("strong", value));
    if (note) card.append(element("p", note, "note"));
    grid.append(card);
  }
  return grid;
}

function renderDeviceLinks(card, profile, component, onSaved) {
  const status = element("p", "", "note");
  status.setAttribute("role", "status");
  for (const device of profile.devices) {
    const row = element("label");
    const toggle = element("input");
    toggle.type = "checkbox";
    toggle.checked = device.manual;
    const deviceLabel = () => `${device.name} · ${device.mova_linked ? "in MOVA verbunden" : device.manual ? "lokal zugeordnet" : "lokal zuordnen"}`;
    const label = element("span", deviceLabel());
    row.append(toggle, label);
    toggle.addEventListener("change", async () => {
      const linked = toggle.checked;
      toggle.disabled = true;
      status.textContent = "";
      try {
        await component._hass.callWS({
          type: "mova_pet/set_device_link", pet: profile.key, device: device.key, linked,
        });
        device.manual = linked;
        label.textContent = deviceLabel();
        onSaved();
        status.textContent = "Lokale Zuordnung gespeichert.";
      } catch {
        toggle.checked = device.manual;
        status.textContent = "Die Zuordnung konnte nicht gespeichert werden.";
      } finally {
        toggle.disabled = false;
      }
    });
    card.append(row);
  }
  card.append(element("p",
    "Die Auswahl gilt lokal in Home Assistant. Toilettenbesuche werden über die MOVA-Tier-ID zugeordnet.", "note"), status);
}

function renderProfileDetails(container, cat) {
  if (!cat.profile) return;
  const fields = cat.profile;
  const birthday = typeof fields.birthDate === "string" && /^\d{4}-\d{2}-\d{2}$/.test(fields.birthDate)
    ? fields.birthDate.split("-").reverse().join(".") : fields.birthDate;
  const values = [
    ["Name", cat.name],
    ["Tierart", fields.petType === 0 ? "Katze" : null],
    ["Rasse", fields.varietyName],
    ["Geburtstag", birthday],
    ["Geschlecht", fields.sex === 1 ? "Weiblich" : null],
    ["Kastrationsstatus", fields.sterilization === 2 ? "Kastriert" : null],
    ["Hinterlegtes Gewicht", cat.weight_g ? gramsAsKg(cat.weight_g) : null],
    ["Profilbild", cat.avatar ? "Lokal gespeichert" : cat.has_avatar ? "In MOVA vorhanden" : null],
  ];
  const details = element("details", "", "tile");
  details.append(element("summary", "Profildaten aus MOVA"));
  const list = element("dl");
  for (const [label, value] of values) {
    if (value === undefined || value === null || value === "") continue;
    const row = element("div");
    row.append(element("dt", label), element("dd", value));
    list.append(row);
  }
  details.append(list);
  container.append(details);
}

function renderProfile(container, profiles, component, selectable = true) {
  const profile = profiles.find(cat => cat.key === component.catKey) ?? profiles[0];
  const header = element("section", "", "tile profile");
  const icon = element("ha-icon");
  icon.setAttribute("icon", "mdi:cat");
  icon.setAttribute("aria-hidden", "true");
  if (typeof profile?.avatar === "string" && /^data:image\/(jpeg|png|webp);base64,/.test(profile.avatar)) {
    const photo = element("img", "", "profile-avatar");
    photo.alt = "";
    photo.src = profile.avatar;
    photo.addEventListener("error", () => photo.replaceWith(icon), {once: true});
    header.append(photo);
  } else {
    header.append(icon);
  }
  const title = element("div");
  const hint = element("p", "", "note");
  const linked = profile?.devices.filter(device => device.manual || device.mova_linked) ?? [];
  const count = linked.length === 1 ? "1 zugeordnetes Gerät" : `${linked.length} zugeordnete Geräte`;
  hint.textContent = !profile ? "Tierprofile werden vom verbundenen MOVA-Konto eingelesen."
    : linked.length ? `${count} · ${linked.map(device => device.name).join(" · ")}`
    : "Gerätezuordnung offen";
  title.append(element("h2", profile?.name ?? "Tierprofile"), hint);
  header.append(title);
  container.append(header);
  if (!profile) return null;
  if (selectable && profiles.length > 1) {
    const nav = element("nav");
    nav.setAttribute("aria-label", "Tier auswählen");
    for (const item of profiles) {
      const button = element("button", item.name);
      button.type = "button";
      button.setAttribute("aria-pressed", String(item.key === profile.key));
      button.setAttribute("data-cat", "");
      button.addEventListener("click", () => {
        component.catKey = item.key;
        component.historyCatKey = item.key;
        component.grid.insightsKey = null;
        component.render();
      });
      nav.append(button);
    }
    container.append(nav);
  }
  const last = profile.activity.find(entry => Number.isFinite(entry.weight_g) && entry.weight_g > 0);
  const todayRows = profile.today.flatMap(device => device.days);
  const sumToday = (key) => todayRows.reduce((count, row) => count + (row[key] ?? 0), 0);
  const metrics = [
    ["Gewicht", last ? gramsAsKg(last.weight_g) : "—",
      last ? "Letzte zugeordnete Messung" : profile.weight_g ? `Im Profil: ${gramsAsKg(profile.weight_g)}` : ""],
  ];
  if (selectable) metrics.push(["Besuche heute", todayRows.length ? `${sumToday("visits")}` : "—"]);
  if (todayRows.length) {
    metrics.push(["Urin heute", String(sumToday("urine")), null, "urine"],
      ["Kot heute", String(sumToday("feces")), null, "feces"]);
  }
  if (selectable) container.append(element("h3", "Heute"));
  container.append(metricCards(metrics));
  if (selectable) {
    if (preferences(component).profileDetails) renderProfileDetails(container, profile);
  }
  return profile;
}

function svgNode(tag, attrs, value) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, val] of Object.entries(attrs)) node.setAttribute(key, String(val));
  if (value !== undefined) node.textContent = value;
  return node;
}

function weightScale(points) {
  const weights = points.map(point => point.weight_g);
  const low = Math.min(...weights);
  const high = Math.max(...weights);
  const padding = Math.max(20, (high - low) * 0.08);
  const target = (high - low + 2 * padding) / 4;
  const magnitude = 10 ** Math.floor(Math.log10(target));
  const step = [1, 2, 2.5, 5, 10].find(n => n * magnitude >= target) * magnitude;
  const min = Math.max(0, Math.floor((low - padding) / step) * step);
  const max = Math.ceil((high + padding) / step) * step;
  return {min, max, step};
}

function weightPlot(points) {
  const width = 460, height = 220;
  const left = 73, right = 436, top = 17, bottom = 181;
  const wrapper = element("div", "", "weight-plot");
  const chart = svgNode("svg", {viewBox: `0 0 ${width} ${height}`, role: "group", "aria-label": "Gewicht in Kilogramm nach Datum"});
  const {min, max, step} = weightScale(points);
  const y = weight => bottom - (bottom - top) * (weight - min) / (max - min);
  const first = Date.parse(points[0].date);
  const last = Date.parse(points.at(-1).date);
  const x = stamp => last === first ? (left + right) / 2 : left + (right - left) * (stamp - first) / (last - first);

  const precision = step < 100 ? 3 : 2;
  for (let index = 0; index <= Math.round((max - min) / step); index += 1) {
    const value = min + index * step;
    const label = (value / 1000).toLocaleString("de-DE", {maximumFractionDigits: precision});
    chart.append(
      svgNode("line", {x1: left, y1: y(value), x2: right, y2: y(value), class: "weight-grid"}),
      svgNode("text", {x: left - 8, y: y(value) + 5, "text-anchor": "end", class: "weight-axis"}, label + " kg"),
    );
  }
  chart.append(svgNode("line", {x1: left, x2: left, y1: top, y2: bottom, class: "weight-grid"}));

  const dayLabels = [points[0]];
  for (const point of points.slice(1, -1)) {
    const stamp = Date.parse(point.date);
    if (x(stamp) - x(Date.parse(dayLabels.at(-1).date)) >= 66 && right - x(stamp) >= 66) {
      dayLabels.push(point);
    }
  }
  if (points.length > 1) dayLabels.push(points.at(-1));
  for (const point of dayLabels) {
    const marker = x(Date.parse(point.date));
    chart.append(
      svgNode("line", {x1: marker, y1: bottom, x2: marker, y2: bottom + 5, class: "weight-grid"}),
      svgNode("text", {x: marker, y: bottom + 23, "text-anchor": "middle", class: "weight-axis"}, shortDate(point.date)),
    );
  }

  const coordinates = points.map(point => [x(Date.parse(point.date)), y(point.weight_g)]);
  if (points.length > 1) {
    chart.append(svgNode("polyline", {points: coordinates.map(pair => pair.join(",")).join(" "), class: "weight-line"}));
  }
  const guide = svgNode("line", {y2: bottom, class: "weight-guide", visibility: "hidden"});
  const tooltip = element("div", "", "weight-tooltip");
  tooltip.hidden = true;
  tooltip.setAttribute("aria-hidden", "true");
  chart.append(guide);
  function show(index) {
    const [px, py] = coordinates[index];
    const point = points[index];
    tooltip.textContent = `${shortDate(point.date)} · ${gramsAsKg(point.weight_g)}`;
    tooltip.style.left = `clamp(58px, ${px / width * 100}%, calc(100% - 58px))`;
    tooltip.style.top = `${py / height * 100}%`;
    tooltip.className = py < 66 ? "weight-tooltip below" : "weight-tooltip";
    tooltip.hidden = false;
    guide.setAttribute("x1", px);
    guide.setAttribute("x2", px);
    guide.setAttribute("y1", py);
    guide.setAttribute("visibility", "visible");
  }
  function hide() {
    tooltip.hidden = true;
    guide.setAttribute("visibility", "hidden");
  }
  for (const [index, [px, py]] of coordinates.entries()) {
    const point = points[index];
    const hit = svgNode("circle", {
      cx: px, cy: py, r: 12, class: "weight-point", tabindex: 0,
      role: "button", "aria-label": `${shortDate(point.date)}: ${gramsAsKg(point.weight_g)}`,
    });
    hit.addEventListener("pointerenter", () => show(index));
    hit.addEventListener("pointerleave", (event) => {
      if (event.pointerType !== "touch" && !hit.matches(":focus")) hide();
    });
    hit.addEventListener("focus", () => show(index));
    hit.addEventListener("blur", hide);
    hit.addEventListener("click", () => show(index));
    hit.addEventListener("keydown", event => {
      if (event.key === "Escape") hide();
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        show(index);
      }
    });
    chart.append(hit, svgNode("circle", {cx: px, cy: py, r: 4.5, class: "weight-dot", "aria-hidden": "true"}));
  }
  wrapper.append(chart, tooltip);
  return wrapper;
}

function renderWeight(container, devices, attributed = false) {
  for (const device of devices.filter(device => device.family === "litter")) {
    const points = device.days.filter(day => Number.isFinite(day.weight_g)).slice(-14);
    if (!points.length) continue;
    const card = element("section", "", "tile");
    card.append(element("h3", "Gewichtsverlauf"), element("p",
      device.name + (attributed ? " · zugeordnete Einzelmessungen" : " · letzte Einzelmessung je Tag"), "note"),
    weightPlot(points));
    container.append(card);
  }
}

function renderBowlMeals(container, feeders = [], limit = 14) {
  for (const feeder of feeders) {
    const card = element("section", "", "tile");
    card.append(element("h3", "Mahlzeiten am Futternapf"),
      element("p", `${feeder.name} · Schätzung aus archiviertem Napfgewicht`, "note"));
    const list = element("ol", "", "activity");
    for (const meal of [...feeder.items].reverse().slice(0, limit)) {
      const row = element("li");
      const description = element("div");
      description.append(element("strong", meal.window === "morning" ? "Morgens · Trockenfutter" : "Abends · Nassfutter"),
        element("small", `${meal.peak_g} g gemessen · ${meal.remaining_g} g Rest`));
      const amount = element("div");
      amount.append(element("strong", `−${meal.decrease_g.toLocaleString("de-DE")} g`),
        element("small", `${shortDate(meal.start.slice(0, 10))} ${meal.start.slice(11, 16)}`));
      row.append(description, amount);
      list.append(row);
    }
    if (feeder.items.length > limit && limit === 5) {
      const more = element("details", "", "history-table");
      more.append(element("summary", `Weitere ${feeder.items.length - limit} Mahlzeiten`));
      const older = element("div");
      renderBowlMeals(older, [{...feeder, items: feeder.items.slice(0, -limit)}], 365);
      more.append(older);
      card.append(list, more);
    } else {
      card.append(list);
    }
    card.append(element("p", "Futterart nach Tageszeit. Die Gewichtsabnahme wird am Napf geschätzt.", "note"));
    container.append(card);
  }
}

function renderActivity(container, activity = [], limit = 6) {
  const card = element("section", "", "tile");
  card.append(element("h3", "Letzte Aktivitäten"));
  if (!activity.length) {
    card.append(element("p", "Noch keine Ereignisse archiviert.", "empty"));
  } else {
    const list = element("ol", "", "activity");
    for (const entry of activity.slice(0, limit)) {
      const row = element("li");
      const text = element("div");
      const details = [entry.device];
      if (Number.isFinite(entry.portions)) details.push(`${entry.portions} Portionen`);

      if (Number.isFinite(entry.duration_ms)) details.push(`${Math.round(entry.duration_ms / 1000)} s`);
      if (entry.type === "visit" && Number.isFinite(entry.weight_g) && entry.weight_g > 0) details.push(gramsAsKg(entry.weight_g));
      const title = entry.type === "feed" && entry.method === 1 ? "Geplante Futterausgabe"
        : entry.type === "cleaning" && entry.operationType === 2 ? "Automatische Reinigung" : labels[entry.type];
      text.append(element("strong", title));
      if (entry.type === "visit") {
        const [label, category] = classification[entry.pissOrPoop] ?? ["Unklassifiziert"];
        text.append(categoryLabel(element("small"), label, category));
      }
      text.append(element("small", details.join(" · ")));
      const time = element("time", `${shortDate(entry.time.slice(0, 10))} ${entry.time.slice(11, 16)}`);
      time.dateTime = entry.time;
      row.append(text, time);
      list.append(row);
    }
    card.append(list);
  }
  container.append(card);
}

const litterColumns = [
  ["visits", "Besuche"], ["urine", "Urin"], ["feces", "Kot"],
  ["unclassified", "Unklassifiziert"], ["weight_g", "Letzte Rohmessung (kg)"],
];
const feederColumns = [["feeds", "Ausgaben"], ["portions", "Ausgegebene Portionen"], ["scheduled", "Geplante Ausgaben"]];

function dateWithinPeriod(timestamp, end, period) {
  const offset = (Date.parse(end) - Date.parse(timestamp.slice(0, 10))) / 86400000;
  return offset >= 0 && offset < period;
}

function renderDeviceStatistics(container, device, end, period = 7) {
  if (!device.days.length) return;
  const litter = device.family === "litter";
  const columns = litter ? litterColumns : feederColumns;
  const tile = element("section", "", "tile");
  const totals = element("div", "", "summary");
  tile.append(element("h3", device.name));
  for (const [key, label] of columns.slice(0, litter ? 4 : 2)) {
    const values = device.days.map(day => day[key]).filter(value => value !== undefined);
    const metric = element("div");
    metric.append(element("strong", values.length ? String(values.reduce((sum, value) => sum + value, 0)) : "—"),
      categoryLabel(element("span"), label, key));
    totals.append(metric);
  }
  const table = element("table");
  table.append(element("caption", device.name));
  const thead = element("thead");
  const header = element("tr");
  for (const [category, label] of [["date", "Datum"], ...columns]) {
    const th = categoryLabel(element("th"), label, category);
    th.scope = "col";
    header.append(th);
  }
  thead.append(header);
  const tbody = element("tbody");
  for (const day of [...device.days].reverse()) {
    const tr = element("tr");
    tr.append(element("td", day.date.split("-").reverse().join(".")));
    for (const [key] of columns) {
      const value = day[key];
      const formatted = key === "weight_g" && value !== undefined
        ? (value / 1000).toLocaleString("de-DE", {maximumFractionDigits: 3})
        : value === undefined ? "—" : String(value);
      tr.append(element("td", formatted));
    }
    tbody.append(tr);
  }
  table.append(thead, tbody);
  const scroll = element("div", "", "scroll");
  scroll.tabIndex = 0;
  scroll.setAttribute("aria-label", `Statistik für ${device.name}`);
  scroll.append(table);
  const metric = litter ? "visits" : "scheduled";
  const days = new Map(device.days.map(day => [day.date, day]));
  const last = Date.parse(end ?? device.days.at(-1).date);
  const recent = Array.from({length: Math.min(14, period)}, (_, index) =>
    new Date(last - (Math.min(14, period) - 1 - index) * 86400000).toISOString().slice(0, 10));
  tile.append(totals);
  if (recent.length > 1) {
    const title = litter ? "Toilettenbesuche pro Tag" : "Geplante Futterausgaben pro Tag";
    const trend = element("div", "", "trend");
    const detail = element("p", "Tageswert auswählen", "note");
    detail.setAttribute("role", "status");
    const scale = Math.max(1, ...recent.map(date => days.get(date)?.[metric] ?? 0));
    for (const date of recent) {
      const col = element("div", "", "trend-day");
      const value = days.get(date)?.[metric];
      const label = `${shortDate(date)} · ${value ?? "Keine Daten"}`;
      const bar = element("button");
      bar.type = "button";
      bar.title = label;
      bar.setAttribute("aria-label", label);
      bar.style.setProperty("--bar-height", `${Math.round(48 * (value ?? 0) / scale)}px`);
      if (value === undefined) bar.setAttribute("data-empty", "");
      for (const event of ["pointerenter", "focus", "click"]) {
        bar.addEventListener(event, () => { detail.textContent = label; });
      }
      col.append(bar, element("span", shortDate(date)));
      trend.append(col);
    }
    tile.append(element("p", title + (period > 14 ? " · letzte 14 Tage" : ""), "note trend-label"), trend, detail);
  }
  const details = element("details", "", "history-table");
  details.append(element("summary", "Tageswerte anzeigen"), scroll);
  tile.append(details);
  container.append(tile);
}

const mainTabs = [
  ["overview", "mdi:view-dashboard-outline"], ["cats", "mdi:cat"],
  ["devices", "mdi:devices"],
  ["settings", "mdi:cog-outline"],
];

const preferenceDefaults = {
  theme: "auto", accent: "auto", cats: true, devices: true,
  meals: true, activity: true, liveDevices: true, showCameras: true,
  profileDetails: true, historyWeight: true, historyMeals: true, historyActivity: true,
};
const accents = {
  blue: {label: "Blau", light: "#275893", dark: "#a9c8ee"},
  teal: {label: "Petrol", light: "#096258", dark: "#79d6c6"},
  orange: {label: "Terrakotta", light: "#a74426", dark: "#ffb59b"},
  violet: {label: "Violett", light: "#6543a4", dark: "#cfb8ff"},
};

function preferencesKey(component) {
  return `mova-pet:display:${component._hass?.user?.id ?? "local"}`;
}

function preferences(component) {
  const key = preferencesKey(component);
  if (component.preferenceKey === key) return component.preferences;
  let saved;
  try {
    saved = JSON.parse(window.localStorage.getItem(key));
  } catch {
    saved = null;
  }
  component.preferences = {...preferenceDefaults};
  for (const [name, fallback] of Object.entries(preferenceDefaults)) {
    if (typeof fallback === "boolean" && typeof saved?.[name] === "boolean") {
      component.preferences[name] = saved[name];
    }
  }
  if (["auto", "light", "dark"].includes(saved?.theme)) component.preferences.theme = saved.theme;
  if (Object.hasOwn(accents, saved?.accent)) component.preferences.accent = saved.accent;
  component.preferenceKey = key;
  return component.preferences;
}

function applyPreferences(component) {
  const settings = preferences(component);
  const surface = component.surface;
  surface.setAttribute("data-theme", settings.theme);
  const dark = settings.theme === "dark" ||
    (settings.theme === "auto" && Boolean(component._hass?.themes?.darkMode));
  if (Object.hasOwn(accents, settings.accent)) {
    surface.style.setProperty("--primary-color", accents[settings.accent][dark ? "dark" : "light"]);
  } else {
    surface.style.removeProperty("--primary-color");
  }
  for (const [view, button] of component.buttons ?? []) {
    button.hidden = settings[view] === false;
    button.setAttribute("aria-pressed", String(view === component.view));
  }
}

function openSettings(component) {
  if (component.settingsDialog?.open) return;
  const dialog = element("dialog", "", "settings-dialog");
  dialog.setAttribute("aria-label", "MOVA Pet – Einstellungen");
  const header = element("header", "", "settings-header");
  const close = element("button", "Schließen");
  close.type = "button";
  close.addEventListener("click", () => dialog.close());
  header.append(element("h2", "Einstellungen"), close);
  let refreshLayout = false;
  dialog.addEventListener("close", () => {
    dialog.remove();
    component.settingsDialog = null;
    if (refreshLayout) {
      component.grid.insightsKey = null;
      component.render();
    }
  });
  const settings = preferences(component);
  const page = element("section", "", "preferences");
  const status = element("p", "", "note");
  status.setAttribute("role", "status");
  const save = (key, value) => {
    settings[key] = value;
    refreshLayout ||= key !== "theme" && key !== "accent";
    applyPreferences(component);
    try {
      window.localStorage.setItem(preferencesKey(component), JSON.stringify(settings));
      status.textContent = "Anzeigeeinstellungen gespeichert.";
    } catch {
      status.textContent = "Die Einstellung gilt bis zum Neuladen dieser Seite.";
    }
  };

  const appearance = element("section", "", "tile");
  appearance.append(element("h3", "Darstellung"));
  for (const [key, label, options] of [
    ["theme", "Theme", [["auto", "Automatisch (Home Assistant)"], ["light", "Hell"], ["dark", "Dunkel"]]],
    ["accent", "Akzentfarbe", [["auto", "Home-Assistant-Theme"],
      ...Object.entries(accents).map(([id, color]) => [id, color.label])]],
  ]) {
    const row = element("label");
    const select = element("select");
    for (const [id, name] of options) {
      const option = element("option", name);
      option.value = id;
      select.append(option);
    }
    select.value = settings[key];
    select.addEventListener("change", () => save(key, select.value));
    row.append(element("span", label), select);
    appearance.append(row);
  }
  appearance.append(element("p", "Gilt für MOVA Pet in diesem Browser.", "note"));

  const layout = element("section", "", "tile");
  layout.append(element("h3", "Sichtbarkeit"));
  for (const [title, fields] of [
    ["Sichtbare Reiter", [["cats", "Tiere"], ["devices", "Geräte"]]],
    ["Anzeige unter Heute", [["meals", "Mahlzeiten"], ["activity", "Aktivitäten"], ["liveDevices", "Geräteübersicht"]]],
    ...(component.inventory?.some(device => device.camera)
      ? [["Anzeige unter Geräte", [["showCameras", "Live-Kamera anzeigen"]]]] : []),
    ["Profil unter Tiere", [["profileDetails", "Profildaten aus MOVA"]]],
    ["Verlauf unter Tiere", [["historyWeight", "Gewichtsverlauf"], ["historyMeals", "Mahlzeiten"], ["historyActivity", "Aktivitäten"]]],
  ]) {
    const group = element("details");
    group.append(element("summary", title));
    layout.append(group);
    for (const [id, label] of fields) {
      const row = element("label");
      const input = element("input");
      input.type = "checkbox";
      input.checked = settings[id];
      input.addEventListener("change", () => save(id, input.checked));
      row.append(input, element("span", label));
      group.append(row);
    }
  }
  const account = element("section", "", "tile");
  account.append(element("h3", "Profile und Konto"));
  if (component._hass.user?.is_admin) {
    const assignment = element("section", "", "tile");
    assignment.append(element("h3", "Geräte zuordnen"));
    const links = element("div", "", "device-links");
    const loading = element("p", "Tierprofile werden geladen …", "note");
    loading.setAttribute("role", "status");
    assignment.append(loading, links);
    component._hass.callWS({type: "mova_pet/insights", period: 1}).then(data => {
      if (!dialog.open) return;
      const profiles = (data.cats ?? []).filter(cat => cat?.devices?.length && !cat.key.startsWith("local:"));
      if (!profiles.length) {
        loading.textContent = "Keine Tierprofile mit zuweisbaren Geräten verfügbar.";
        return;
      }
      loading.remove();
      const animal = element("label");
      const select = element("select");
      for (const profile of profiles) {
        const option = element("option", profile.name);
        option.value = profile.key;
        select.append(option);
      }
      animal.append(element("span", "Tier"), select);
      assignment.insertBefore(animal, links);
      select.value = profiles.find(cat => cat.key === component.catKey)?.key ?? profiles[0].key;
      const showLinks = () => {
        links.replaceChildren();
        const profile = profiles.find(cat => cat.key === select.value);
        renderDeviceLinks(links, profile, component, () => {
          refreshLayout = true;
          if (!dialog.open) {
            component.grid.insightsKey = null;
            component.render();
          }
        });
      };
      select.addEventListener("change", showLinks);
      showLinks();
    }).catch(() => {
      loading.textContent = "Die Tierprofile konnten nicht geladen werden.";
    });
    page.append(assignment);
    const integrations = element("a", "Integrationseinstellungen öffnen");
    integrations.href = "/config/integrations";
    account.append(element("p",
      "MOVA-Passwort ändern: MOVA Pet im Integrationsmenü neu konfigurieren. Den Seitenleisteneintrag kannst du dort unter Konfigurieren ein- oder ausblenden.", "note"), integrations);
  } else {
    account.append(element("p", "Profilzuordnungen und Kontoeinstellungen sind für Administratoren verfügbar.", "note"));
  }
  page.prepend(appearance, layout);
  page.append(account, status);
  dialog.append(header, page);
  component.surface.append(dialog);
  component.settingsDialog = dialog;
  dialog.showModal();
  close.focus();
}

function refreshButton(component) {
  const button = element("button", "Aktualisieren");
  button.type = "button";
  button.setAttribute("data-refresh", "");
  button.addEventListener("click", () => {
    component.grid.insightsKey = null;
    component.render();
    if (!button.isConnected) component.grid.querySelector("[data-refresh]")?.focus();
  });
  return button;
}

function mainNavigation(component) {
  const nav = element("nav", "", "main-nav");
  nav.setAttribute("aria-label", "MOVA Pet");
  component.buttons = [];
  for (const [view, symbol] of mainTabs) {
    const button = element("button");
    button.type = "button";
    const icon = element("ha-icon");
    icon.setAttribute("icon", symbol);
    icon.setAttribute("aria-hidden", "true");
    button.append(icon, element("span", views[view]));
    if (view === "settings") {
      button.setAttribute("data-settings", "");
      button.setAttribute("aria-haspopup", "dialog");
      button.addEventListener("click", () => openSettings(component));
      const actions = element("div", "", "nav-actions");
      actions.append(refreshButton(component), button);
      nav.append(actions);
      continue;
    }
    button.setAttribute("aria-pressed", String(view === component.view));
    button.addEventListener("click", () => {
      component.view = view;
      for (const [key, control] of component.buttons) {
        control.setAttribute("aria-pressed", String(key === view));
      }
      component.render();
    });
    component.buttons.push([view, button]);
    nav.append(button);
  }
  return nav;
}

function availableDeviceTiles(hass, inventory) {
  return collect(hass, "overview", undefined, inventory).map(tile => ({
    ...tile, rows: tile.rows.slice(0, tile.title.startsWith("Wartung") ? 3 : 2),
  }));
}

function updateTodayDevices(component) {
  const card = component.grid.querySelector(".live-devices");
  if (card) updateGrid(card, availableDeviceTiles(component._hass, component.inventory));
  const notices = component.grid.querySelector(".today-notices");
  if (!notices) return;
  const items = Object.values(component._hass.states).flatMap(state => {
    const metric = state.attributes.mova_pet_metric;
    if (metric === "bowl_status" && state.state === "missing") return ["Futternapf ist entnommen."];
    if (metric === "waste_bin_report" && state.state === "full") return ["Letzter Behälterbericht: voll."];
    return [];
  });
  const unique = [...new Set(items)];
  if (notices.signature === unique.join("|")) return;
  notices.signature = unique.join("|");
  notices.replaceChildren();
  if (unique.length) {
    const card = element("section", "", "tile notice");
    card.append(element("h3", "Im Blick"));
    for (const value of unique) card.append(element("p", value));
    notices.append(card);
  }
}

function renderToday(content, data, profiles, component) {
  const date = data.date ?? data.activity?.[0]?.time.slice(0, 10);
  const title = element("div", "", "section-title");
  title.append(element("h2", "Heute"));
  if (date) {
    const time = element("time", date.split("-").reverse().join("."), "note");
    time.dateTime = date;
    title.append(time);
  }
  const main = element("div", "", "today");
  const primary = element("section");
  const secondary = element("section");
  renderProfile(primary, profiles, component, false);

  const settings = preferences(component);
  const feedMeals = (data.meals ?? []).map(feeder => ({
    ...feeder, items: feeder.items.filter(meal => meal.start.slice(0, 10) === date),
  })).filter(feeder => feeder.items.length);
  if (settings.meals && feedMeals.length) {
    renderBowlMeals(primary, feedMeals, 3);
  } else if (settings.meals) {
    const meals = element("section", "", "tile");
    meals.append(heading("h3", "Mahlzeiten", "mdi:bowl-mix-outline"),
      element("p", "Heute ist noch keine abgeschlossene Mahlzeit im Napfverlauf erkennbar.", "note"));
    primary.append(meals);
  }
  const todayActivity = (data.activity ?? []).filter(entry => entry.time.slice(0, 10) === date);
  if (settings.activity) renderActivity(primary, todayActivity, 4);
  const notices = element("div", "", "today-notices");
  const live = element("div", "", "grid live-devices");
  if (settings.liveDevices) {
    const overview = element("section", "", "tile device-overview");
    overview.append(element("h3", "Geräte im Überblick"), live);
    secondary.append(overview, notices);
    main.append(primary, secondary);
  } else {
    primary.append(notices);
    main.className += " single-column";
    main.append(primary);
  }
  content.append(title, main);
  updateTodayDevices(component);
}

async function renderInsights(component, view) {
  const { grid, _hass: hass } = component;
  const period = component.period ?? 7;
  const key = `${view}:${period}:${component.catKey ?? ""}`;
  if (grid.insightsKey === key) {
    if (view === "overview") {
      updateTodayDevices(component);
      if (!hass.user?.is_admin) updateGrid(grid, availableDeviceTiles(hass));
    }
    if (view === "devices") {
      const tiles = grid.querySelector(".live-devices") ?? (!hass.user?.is_admin ? grid : null);
      if (tiles) updateGrid(tiles, collect(hass, preferences(component).showCameras ? "devices" : "overview", component.config?.device, hass.user?.is_admin ? component.inventory : []));
    }
    return;
  }
  grid.insightsKey = key;
  grid.signature = null;
  const container = element("section", "", "insights");
  const content = element("div", "", "insights");
  grid.replaceChildren(container);
  if (!hass.user?.is_admin) {
    if (view === "overview" || view === "devices") {
      updateGrid(grid, view === "overview" ? availableDeviceTiles(hass) : collect(hass, "overview"));
      return;
    }
    container.append(element("p", "Katzenprofile und Archivstatistik sind für Home-Assistant-Administratoren verfügbar.", "empty"));
    return;
  }
  const nav = element("nav");
  nav.setAttribute("aria-label", ["cats", "statistics"].includes(view) ? "Zeitraum und Aktualisierung" : "Ansicht aktualisieren");
  if (view === "statistics" || view === "cats") {
    for (const [days, label] of periods) {
      const button = element("button", label);
      button.type = "button";
      button.setAttribute("aria-pressed", String(days === period));
      button.addEventListener("click", () => {
        component.period = days;
        component.render();
        grid.querySelector('button[aria-pressed="true"]')?.focus();
      });
      nav.append(button);
    }
  }
  if (!component.buttons?.length) nav.append(refreshButton(component));
  if (nav.children.length && view !== "cats") container.append(nav);
  const status = element("p", "Lokale Daten werden geladen …", "note");
  status.setAttribute("role", "status");
  container.append(status, content);
  try {
    const data = await hass.callWS({type: "mova_pet/insights", period});
    if (grid.firstElementChild !== container) return;
    status.remove();
    component.inventory = data.inventory ?? [];
    if (view === "devices") {
      const tiles = element("div", "", "grid live-devices");
      content.append(tiles);
      updateGrid(tiles, collect(component._hass, preferences(component).showCameras ? "devices" : "overview", component.config?.device, component.inventory));
    }
    if (view === "cats" || view === "overview") {
      const profiles = data.cats.map(cat => typeof cat === "string"
        ? {key: cat, name: cat, devices: [], history: [], today: [], activity: []} : cat);
      if (view === "overview") {
        renderToday(content, data, profiles, component);
      } else if (view === "cats") {
        renderProfile(content, profiles, component);
      }
    }
    if (view === "statistics" || view === "cats") {
      if (view === "cats") content.append(element("h2", "Verlauf"), nav);
      const cats = (data.cats ?? []).filter(cat => typeof cat === "object" && cat.key && !cat.key.startsWith("local:"));
      const filter = element("label", "", "history-filter");
      const select = element("select");
      select.append(element("option", "Alle Geräte"));
      select.firstElementChild.value = "";
      for (const cat of cats) {
        const option = element("option", cat.name);
        option.value = cat.key;
        select.append(option);
      }
      filter.append(element("span", "Verlauf für"), select);
      if (cats.length) content.append(filter);
      const result = element("div", "", "insights");
      content.append(result);

      const showHistory = () => {
        const cat = cats.find(profile => profile.key === component.historyCatKey);
        select.value = cat?.key ?? "";
        result.replaceChildren();
        const devices = cat ? cat.history : data.devices;
        const activity = cat ? cat.activity : data.activity;
        const charts = element("div", "", "details-grid");
        for (const device of devices) renderDeviceStatistics(charts, device, data.date, period);
        if (charts.children.length) {
          result.append(charts, element("p", cat
            ? "Besuche mit bestätigter Tier-ID. Ein leerer Tag steht für fehlende Daten."
            : "Archivierte Geräteereignisse. Ein leerer Tag steht für fehlende Daten.", "note"));
        } else {
          result.append(element("p", "Für diesen Zeitraum sind noch keine passenden Ereignisse archiviert.", "empty"));
        }
        const lower = element("div", "", "details-grid");
        const settings = preferences(component);
        if (settings.historyWeight) renderWeight(lower, devices, Boolean(cat));
        if (settings.historyActivity) renderActivity(lower, activity.filter(entry => !data.date || dateWithinPeriod(entry.time, data.date, period)));
        if (settings.historyMeals && !cat) renderBowlMeals(lower, data.meals, 5);
        if (lower.children.length) result.append(lower);
      };
      select.addEventListener("change", () => {
        component.historyCatKey = select.value;
        showHistory();
      });
      showHistory();
    }
  } catch {
    if (grid.firstElementChild !== container) return;
    status.textContent = "Die lokalen Daten konnten nicht geladen werden.";
    const retry = element("button", "Erneut versuchen");
    retry.type = "button";
    retry.addEventListener("click", () => {
      grid.insightsKey = null;
      component.render();
    });
    content.append(retry);
    if (view === "devices" || view === "overview") {
      const tiles = element("div", "", "grid");
      content.append(tiles);
      updateGrid(tiles, collect(hass, "overview", component.config?.device));
    }
  }
}

function renderView(component, view, deviceFilter) {
  if (!component._hass) return;
  applyPreferences(component);
  if (isInsights(view)) {
    void renderInsights(component, view);
  } else {
    component.grid.insightsKey = null;
    updateGrid(component.grid, collect(component._hass, view === "devices" ? "overview" : view, deviceFilter));
  }
}

class MovaPetPanel extends HTMLElement {
  constructor() {
    super();
    const root = this.attachShadow({ mode: "open" });
    const main = element("main", "", "page surface");
    this.surface = main;
    const hero = element("header", "", "hero");
    const mark = element("img", "", "mark");
    mark.alt = "";
    mark.width = 64;
    mark.height = 64;
    mark.src = brandImage;
    hero.append(mark, element("h1", "MOVA Pet"));
    this.view = "overview";
    const nav = mainNavigation(this);
    this.grid = element("div", "", "grid");
    main.append(hero, nav, this.grid);
    root.append(element("style", css), main);
  }

  set hass(hass) {
    this._hass = hass;
    this.render();
  }

  render() {
    renderView(this, this.view);
  }
}

class MovaPetCard extends HTMLElement {
  constructor() {
    super();
    const root = this.attachShadow({ mode: "open" });
    const card = element("ha-card");
    this.body = element("div", "", "card surface");
    this.surface = this.body;
    this.grid = element("div", "", "grid");
    card.append(this.body);
    root.append(element("style", css), card);
  }

  static getStubConfig() { return { view: "overview" }; }

  setConfig(config) {
    const view = config.view ?? "overview";
    if (!Object.hasOwn(views, view) || view === "settings") throw new Error("Ungültige MOVA-Pet-Ansicht.");
    this.config = { ...config, view };
    this.grid.insightsKey = null;
    this.period = 7;
    this.view = view;
    this.buttons = [];
    this.body.replaceChildren(heading("h2", config.title || (view === "overview" ? "MOVA Pet" : views[view]),
      groups[view]?.icon || "mova_pet:logo"));
    if (view === "overview" && !config.device) this.body.append(mainNavigation(this));
    this.body.append(this.grid);
    if (config.show_panel_link === true) {
      const link = element("a", "MOVA Pet öffnen");
      link.href = "/mova-pet";
      this.body.append(link);
    }
    this.render();
  }

  set hass(hass) {
    this._hass = hass;
    this.render();
  }

  getCardSize() { return this.config?.view === "overview" ? 8 : 4; }

  render() {
    if (!this.config || !this._hass) return;
    if (this.config.view === "overview" && this.config.device) {
      applyPreferences(this);
      updateGrid(this.grid, collect(this._hass, "overview", this.config.device));
    } else {
      renderView(this, this.view, this.config.device);
    }
  }
}

if (!customElements.get("mova-pet-panel")) customElements.define("mova-pet-panel", MovaPetPanel);
if (!customElements.get("mova-pet-card")) {
  customElements.define("mova-pet-card", MovaPetCard);
  window.customCards ??= [];
  window.customCards.push({
    type: "mova-pet-card", name: "MOVA Pet",
    description: "Heute, Tiere, Verlauf, Futterautomat, Katzentoilette oder Wartung",
  });
}
