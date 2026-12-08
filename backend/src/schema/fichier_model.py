from pydantic import BaseModel, field_validator


class VulnerabiliteSchema(BaseModel):
    """
    Schéma de données pour les vulnérabilités
    """

    description: str
    score_danger: float


class DependanceSchema(BaseModel):
    """
    Schéma de données pour les dépendances
    """

    nom: str
    auteur: str | None = None
    version: str | None = None


class FichierModel(BaseModel):
    """Agit comme un modèle de données entre le frontend et le backend.

    Cela défini la struture JSON utilisé pour pour les échanges d'informations,
    assurant une forme de donnée constante et valide durant les échanges avec l'API
    """

    code: str
    extension: str
    complexite: int | None = None
    score: float | None = None
    emissionCO2: float | None = None

    @field_validator("extension")
    @classmethod
    def check_extension(cls, v: str) -> str:
        """Refuse les extensions que l'API ne sait pas analyser."""
        if v not in {".py", ".lock", ".txt", ".toml"}:
            raise TypeError("Le type de fichier accepté doit être un .py, .txt, .toml ou .lock")
        return v

    @field_validator("complexite")
    @classmethod
    def check_complexite(cls, v: int) -> int:
        """Vérifie que la complexité, si elle est fournie, est un entier."""
        if v is None:
            return v
        elif not isinstance(v, int):
            raise ValueError("Le format de complexité n'est pas le bon")
        return v


class FichierReadModel(BaseModel):
    """Fichier renvoyé par l'API, avec ses résultats d'analyse."""

    id: int
    code: str
    extension: str
    complexite: int | None = None
    score: float | None = None
    emissionCO2: float | None = None
    liste_vulnerabilites: list[VulnerabiliteSchema] = []
    liste_dependances: list[DependanceSchema] = []
    liste_anti_pattern: list[str] = []

    @field_validator(
        "liste_vulnerabilites", "liste_dependances", "liste_anti_pattern", mode="before"
    )
    @classmethod
    def liste_vide_si_absente(cls, v):
        """Un fichier relu depuis la base n'a pas ces listes (None) : on renvoie une liste vide."""
        return [] if v is None else v


class FichierSubmitModel(BaseModel):
    """Fichier envoyé à l'API pour être enregistré."""

    code: str
    extension: str
    complexite: int | None = None
    score: float | None = None
    emissionCO2: int | None = None

    @field_validator("extension")
    @classmethod
    def check_extension(cls, v: str) -> str:
        """Refuse les extensions que l'API ne sait pas analyser."""
        if v not in {".py", ".lock", ".txt", ".toml"}:
            raise TypeError("Le type de fichier accepté doit être un .py, .txt, .toml ou .lock")
        return v
