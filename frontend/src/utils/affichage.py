"""Fonctions d'affichage réutilisables entre les pages."""

from pathlib import Path

import streamlit as st

# affichage.py est dans src/utils/ : on remonte d'un cran pour trouver src/assets/
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def formater_ligne(fichier: dict) -> dict:
    """Prépare une ligne de fichier pour l'affichage dans st.dataframe."""

    # Extrait du début du code + "..."
    code = fichier.get("code", "")
    extrait = code[:30] + ("..." if len(code) > 30 else "")

    # Vulnérabilités : descriptions séparées par ", " ou ""
    vulns = fichier.get("liste_vulnerabilites") or []
    vulns_txt = "; ".join(
        v["description"] if isinstance(v, dict) else str(v) for v in vulns
    )

    # Dépendances : "nom==version" ou ""
    deps = fichier.get("liste_dependances") or []
    deps_txt = "; ".join(
        f"{d['nom']} (version :{d['version']})" if isinstance(d, dict) else str(d) for d in deps
    )

    # Complexité en notation O(n^k)
    c = fichier.get("complexite")
    complexite_txt = f"O(n^{c})" if c is not None else ""

    return {
        "ID": fichier.get("id"),
        "Extension": fichier.get("extension"),
        "Extrait": extrait,
        "Complexité": complexite_txt,
        "Vulnérabilités": vulns_txt,
        "Dépendances": deps_txt,
        "Anti-patterns": "; ".join(map(str, fichier.get("liste_anti_pattern") or [])),
        "Score": fichier.get("score"),
        "CO₂": fichier.get("emissionCO2"),
    }


def supprimer_colonnes_vides(donnees: list[dict]) -> list[dict]:
    """Retire les colonnes entièrement vides d'une liste de lignes."""
    if not donnees:
        return donnees

    colonnes_a_garder = [
        colonne
        for colonne in donnees[0]
        if any(ligne.get(colonne) not in (None, "") for ligne in donnees)
    ]

    return [
        {colonne: ligne.get(colonne) for colonne in colonnes_a_garder}
        for ligne in donnees
    ]


def afficher_audit(audit: dict, cle: str = "audit") -> None:
    """Affiche le résultat complet d'un audit (statut, métriques, détail par fichier).

    Args:
        audit (dict): Audit renvoyé par l'API.
        cle (str): Préfixe unique pour les widgets, utile si plusieurs audits
            sont affichés sur la même page.
    """
    statut = audit.get("statut")
    if statut == "validé":
        st.success("Audit validé ✅")
    elif statut == "refusé":
        st.error("Audit refusé ❌")
    else:
        st.warning(f"Statut : {statut}")

    col1, col2, col3 = st.columns(3)
    note = audit.get("score")
    col1.metric("Note", f"{note:.1f}/20" if note is not None else "—")
    col2.metric("Complexité", f"O(n^{audit.get('complexite_total')})")
    col3.metric("Émissions de CO₂ totales", f"{(audit.get('emissionCO2_total') or 0):.2g} gCO₂e")

    fichiers = audit.get("dossier")["liste_fichiers"]
    donnees = [formater_ligne(f if isinstance(f, dict) else f.model_dump()) for f in fichiers]
    donnees = supprimer_colonnes_vides(donnees)
    st.dataframe(
        donnees,
        column_config={
            "Extrait": st.column_config.TextColumn(width="medium"),
            "Vulnérabilités": st.column_config.TextColumn(width="large"),
            "Dépendances": st.column_config.TextColumn(width="large"),
            "Anti-patterns": st.column_config.TextColumn(width="medium"),
            "Score": st.column_config.NumberColumn(format="%.2f"),
            "CO₂": st.column_config.NumberColumn(format="%.3f g"),
        },
        hide_index=True,
        use_container_width=True,
    )


def configurer_page(layout: str = "centered") -> None:
    """Configure la page (titre, icône, mise en page) et affiche le logo CleanOps.

    À appeler en tout premier dans chaque page, avant toute autre commande Streamlit.

    Args:
        layout (str): "centered" ou "wide".
    """
    st.set_page_config(
        page_title="CleanOps",
        page_icon=str(ASSETS / "bouclier.png"),
        layout=layout,
    )
    st.logo(
        str(ASSETS / "logo_cleanops.png"),
        icon_image=str(ASSETS / "bouclier.png"),
        size="large",
    )
