"""
Modelos de dominio del proyecto.
Representan los conceptos core del negocio sin depender de ninguna infraestructura.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class NewsArticle:
    """Representa un titular de noticia financiera extraído de un feed RSS."""
    title: str
    summary: str
    published: str
    link: str

    @property
    def text_to_analyze(self) -> str:
        """Texto combinado para enviar al analizador de sentimiento."""
        return f"{self.title}. {self.summary}"


@dataclass(frozen=True)
class SentimentResult:
    """Resultado del análisis de sentimiento para un texto dado."""
    label: str
    score: float
