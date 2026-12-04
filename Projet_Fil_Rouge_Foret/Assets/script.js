
// Création d'une petite forêt animée
const foret = document.querySelector(".foret-anime");

if (foret) {

    const arbres = ["🌲", "🌳", "🌲", "🌳", "🌲", "🌳", "🌲"];

    arbres.forEach((symbole, index) => {

        const arbre = document.createElement("span");

        arbre.textContent = symbole;
        arbre.className = "arbre";

        // Décalage de l'animation pour chaque arbre
        arbre.style.animationDelay = `${index * 0.2}s`;

        foret.appendChild(arbre);
    });
}