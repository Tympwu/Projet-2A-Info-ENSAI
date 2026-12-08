"""Tests des routes /file (sans base de données : le service est simulé)."""

from unittest.mock import MagicMock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from business_object.dependance import Dependances
from business_object.fichier import Fichier
from business_object.vulnerabilite import Vulnerabilite
from controller import fichier_controller


@pytest.fixture
def client():
    """Petite application qui ne contient que les routes /file, avec un service simulé."""
    faux_service = MagicMock()
    app = FastAPI()
    app.include_router(fichier_controller.router, prefix="/file")
    app.dependency_overrides[fichier_controller.get_dossier_service] = lambda: faux_service
    return TestClient(app), faux_service


def test_fichiers_d_un_utilisateur(client):
    """La route par utilisateur est bien atteinte (et pas confondue avec /file/{id_fichier})."""
    client, faux_service = client
    faux_service.find_fichier_by_user.return_value = [Fichier(code="x", extension=".py", id=7)]

    reponse = client.get("/file/utilisateur/2")

    assert reponse.status_code == 200
    assert reponse.json()[0]["id"] == 7
    faux_service.find_fichier_by_user.assert_called_once_with(2)
    faux_service.find_fichier_by_id.assert_not_called()


def test_fichier_par_id(client):
    client, faux_service = client
    faux_service.find_fichier_by_id.return_value = Fichier(code="x", extension=".py", id=3)

    reponse = client.get("/file/3")

    assert reponse.status_code == 200
    faux_service.find_fichier_by_id.assert_called_once_with(3)


def test_fichier_avec_resultats_d_analyse(client):
    """Les listes d'un fichier analysé sont renvoyées : score décimal, dépendance sans version,
    anti-patterns sous forme de texte."""
    client, faux_service = client
    fichier = Fichier(code="x", extension=".py", id=5)
    fichier.liste_vulnerabilites = [Vulnerabilite("CVE-2018-18074", 9.8)]
    fichier.liste_dependances = [Dependances(nom="requests", version=None, auteur=None)]
    fichier.liste_anti_pattern = ["Boucles imbriquées"]
    faux_service.find_fichier_by_id.return_value = fichier

    contenu = client.get("/file/5").json()

    assert contenu["liste_vulnerabilites"] == [
        {"description": "CVE-2018-18074", "score_danger": 9.8}
    ]
    assert contenu["liste_dependances"] == [{"nom": "requests", "auteur": None, "version": None}]
    assert contenu["liste_anti_pattern"] == ["Boucles imbriquées"]


def test_fichier_relu_depuis_la_base_a_des_listes_vides(client):
    """Relu depuis la base, un fichier n'a pas ses listes (None) : l'API renvoie des listes vides."""
    client, faux_service = client
    faux_service.find_fichier_by_id.return_value = Fichier(code="x", extension=".py", id=6)

    contenu = client.get("/file/6").json()

    assert contenu["liste_vulnerabilites"] == []
    assert contenu["liste_dependances"] == []
    assert contenu["liste_anti_pattern"] == []
