const routes = {
  "/": {
    eyebrow: "Guide de collection",
    title: "Choisir avec clarté.",
    intro: "Explorez les pièces par usage, coupe et configuration. Une expérience sobre pour comprendre avant de consulter une collection.",
    art: "Ism",
    actions: [["Explorer l’univers femme", "/mode-islamique-femme/"], ["Explorer l’univers homme", "/vetement-musulman-homme/"]],
    heading: "Deux univers, des repères précis",
    body: "Chaque chemin conserve une intention principale et présente les critères à vérifier avant le modèle.",
    cards: [
      ["01", "Femme", "Comparer abaya, jilbab et khimar selon le type de pièce et l’usage.", "/mode-islamique-femme/"],
      ["02", "Homme", "Distinguer qamis et djellaba selon la coupe, la saison et le contexte.", "/vetement-musulman-homme/"],
      ["03", "Le guide", "Retrouver une méthode de choix sans promesse vague ni urgence artificielle.", "#guide"]
    ]
  },
  "/mode-islamique-femme/": {
    eyebrow: "Univers femme", title: "Comparer avant de choisir.", art: "Elle",
    intro: "Abaya, jilbab ou khimar : commencez par les différences utiles, puis avancez vers la catégorie qui correspond à votre recherche.",
    actions: [["Voir les trois catégories", "#categories"]], heading: "Trois familles, trois configurations", body: "Le type de pièce, la longueur, le maintien et la matière annoncée constituent les premiers repères.",
    cards: [["01", "Abaya", "Explorer la robe longue par coupe, mesures et matière.", "/abaya/"], ["02", "Jilbab", "Comparer les configurations en une ou deux pièces.", "/jilbab/"], ["03", "Khimar", "Comparer longueur, nombre de voiles et maintien.", "/khimar/"]]
  },
  "/vetement-musulman-homme/": {
    eyebrow: "Univers homme", title: "La coupe juste, au bon contexte.", art: "Lui",
    intro: "Qamis et djellaba répondent à des recherches distinctes. Comparez leur coupe, leur longueur et leur usage sans les confondre.",
    actions: [["Comparer les catégories", "#categories"]], heading: "Deux chemins distincts", body: "Les caractéristiques documentées doivent guider le choix, avant tout vocabulaire de standing.",
    cards: [["01", "Qamis", "Examiner longueur, coupe, mesures et matière.", "/qamis-homme/"], ["02", "Djellaba", "Comparer matière, épaisseur, détails et contexte.", "/djellaba-homme/"]]
  },
  "/abaya/": category("Abaya", "Une image ne suffit pas.", "Comparez coupe, longueur, mesures, matière annoncée et entretien avant d’ouvrir un modèle."),
  "/jilbab/": category("Jilbab", "La configuration change l’usage.", "Une ou deux pièces, coupe, matière, mesures et entretien : rendez les variantes comparables."),
  "/khimar/": category("Khimar", "Longueur, maintien, matière.", "Comparez le nombre de voiles et les caractéristiques réelles plutôt que les adjectifs vagues."),
  "/qamis-homme/": category("Qamis", "Les détails de coupe d’abord.", "Longueur, mesures, matière et usages documentés sécurisent un choix précis."),
  "/djellaba-homme/": category("Djellaba homme", "Une catégorie à part entière.", "Comparez coupe, matière, épaisseur et détails, sans rareté ni luxe non prouvés.")
};

function category(name, title, intro) {
  return { eyebrow: `Guide ${name}`, title, intro, art: name.slice(0, 3), actions: [["Retour au guide", name.includes("homme") || name === "Qamis" ? "/vetement-musulman-homme/" : "/mode-islamique-femme/"]], heading: "Les critères à vérifier", body: "Le catalogue, les prix et les stocks seront reliés après synchronisation des données commerçant.", cards: [["01", "Coupe et mesures", "Vérifier les dimensions annoncées pour chaque modèle.", "#guide"], ["02", "Matière et entretien", "Présenter uniquement une composition et des consignes confirmées.", "#guide"], ["03", "Usage", "Relier chaque différence à une caractéristique observable.", "#guide"]] };
}

function render() {
  const path = location.pathname.endsWith("/") ? location.pathname : `${location.pathname}/`;
  const page = routes[path] || routes["/"];
  document.title = `${page.eyebrow} — Ismcouture`;
  document.querySelector("#app").innerHTML = `
    <section class="hero"><div class="hero-copy"><p class="eyebrow">${page.eyebrow}</p><h1>${page.title}</h1><p>${page.intro}</p><div class="actions">${page.actions.map(([label, href], i) => `<a class="button ${i === 0 ? "primary" : ""}" href="${href}" ${href.startsWith("/") ? "data-link" : ""}>${label}</a>`).join("")}</div></div><div class="hero-art" aria-hidden="true"><span class="art-word">${page.art}</span></div></section>
    <section class="section" id="categories"><div class="section-heading"><p class="eyebrow">Orientation</p><h2>${page.heading}</h2><p>${page.body}</p></div><div class="cards">${page.cards.map(([n, title, text, href]) => `<a class="card" href="${href}" ${href.startsWith("/") ? "data-link" : ""}><span class="card-number">${n}</span><h3>${title}</h3><p>${text}</p><span class="card-arrow" aria-hidden="true">↗</span></a>`).join("")}</div></section>
    <section class="section split" id="guide"><div><p class="eyebrow">Méthode</p><h2>Des preuves avant les promesses.</h2><p class="notice">Cet aperçu n’affiche volontairement ni catalogue, ni tarif, ni disponibilité : ces données restent à confirmer avec le commerçant.</p></div><ul class="principles"><li><span>01</span> Identifier la famille de pièce.</li><li><span>02</span> Comparer les caractéristiques vérifiables.</li><li><span>03</span> Ouvrir uniquement les modèles documentés.</li><li><span>04</span> Conserver une sortie sans inscription.</li></ul></section>
    <section class="section newsletter"><div class="section-heading"><p class="eyebrow">Expérience newsletter · variante B</p><h2>Être informé de la prochaine collection.</h2><p>Le formulaire sera activé après validation du calendrier, de la fréquence et du double opt-in.</p><button class="button" type="button" disabled aria-disabled="true">Bientôt disponible</button></div></section>`;
  bindLinks();
}

function bindLinks() {
  document.querySelectorAll("[data-link]").forEach(link => link.addEventListener("click", event => {
    const url = new URL(link.href);
    if (url.origin !== location.origin) return;
    event.preventDefault(); history.pushState({}, "", url.pathname); render(); scrollTo(0, 0); document.querySelector("#app").focus();
  }));
}

document.querySelector(".menu-toggle").addEventListener("click", event => {
  const nav = document.querySelector("#main-nav"); nav.classList.toggle("open"); event.currentTarget.setAttribute("aria-expanded", String(nav.classList.contains("open")));
});
window.addEventListener("popstate", render);
render();
