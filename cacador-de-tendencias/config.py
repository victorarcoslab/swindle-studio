"""Configuração do Caçador de Tendências (agente #1).

Regras fixas do escritório: nicho = How scams work and how to spot them (canal Swindle Street), idioma = inglês.
Tudo que estiver marcado com "PALPITE" é uma escolha inicial a ser ajustada com dados reais.
"""
from pathlib import Path
import os

# Chaves ficam em .env nesta pasta (não compartilhar). Ex.: YOUTUBE_API_KEY=...
_env = Path(__file__).resolve().parent / ".env"
if _env.exists():
    for _line in _env.read_text().splitlines():
        if "=" in _line and not _line.lstrip().startswith("#"):
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

NICHE = "How scams work and how to spot them"
LANGUAGE = "en"
REGION = "US"          # PALPITE: mercado EUA = maior RPM em inglês
VIDEOS_PER_DAY = 5

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
SNAPSHOT_DIR = DATA_DIR / "snapshots"   # uma coleta por arquivo, várias por dia
HANDOFF_DIR = DATA_DIR / "handoff"      # saída para o próximo agente: YYYY-MM-DD.json
HISTORY_FILE = DATA_DIR / "history.json"  # tópicos já usados (evita repetir)
HISTORY_DAYS = 14

# Buscas-semente no YouTube. Cada search.list custa 100 unidades de cota;
# 10 buscas = 1.000 unidades por coleta. Cota padrão = 10.000/dia -> até ~9 coletas/dia.
YOUTUBE_SEED_QUERIES = [  # PALPITE: ajustar depois de ver o que traz resultado
    "scam", "scam stories", "how to spot a scam", "phone scam", "romance scam", "fake job offer",
    "bank scam call", "marketplace scam", "phishing", "scammer exposed",
]
YOUTUBE_LOOKBACK_HOURS = 48     # Shorts publicados nas últimas 48h
YOUTUBE_MAX_DURATION_SEC = 180  # Shorts podem ter até 3 min

# Palavras que definem se uma hashtag/vídeo pertence ao nicho (filtro local).
# Usado principalmente no TikTok, onde a lista de hashtags populares é geral.
NICHE_KEYWORDS = [  # PALPITE (canal Swindle Street)
    "scam", "scams", "scammer", "scammers", "fraud", "fraudster", "phishing", "smishing", "con",
    "conman", "con artist", "swindle", "ponzi", "pyramid scheme", "fake", "spoof", "impersonat",
    "identity theft", "identitytheft", "catfish", "romance scam", "romancescam", "gift card",
    "giftcard", "wire transfer", "zelle", "marketplace", "fake job", "job scam", "rental scam",
    "tech support", "red flag", "redflag", "redflags", "too good to be true", "cybersecurity",
    "cyber security", "hacked", "hacker", "deepfake", "ai voice", "voice clone", "scamalert",
    "scam alert", "scamawareness", "fraudalert", "consumer", "stay safe", "onlinesafety",
    "online safety", "crypto scam", "investment scam", "pig butchering",
]

# Opcional: só se um dia quiser usar a API do Claude (`select --use-claude-api`).
# O padrão é a escolha ser feita por uma sessão do Claude lendo `context` e gravando com `save`.
CLAUDE_MODEL = "claude-opus-5-5"
CLAUDE_EFFORT = "medium"
