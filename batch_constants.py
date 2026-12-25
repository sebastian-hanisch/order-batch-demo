"""
Zentrale Konstanten für die Order-Batching-Demo. Ausgelagert, damit sowohl
app.py als auch alle Logik-Module (batch_*.py) und die Testsuite dieselben
Werte nutzen, ohne Streamlit importieren zu müssen - dasselbe Muster wie in
den anderen Demos (siehe z. B. vrp_constants.py).
"""

# Farben nach Okabe/Ito ("Color Universal Design", jfly.uni-koeln.de/color), für Farbfehlsichtige
# entworfen (Rot-Grün-Schwäche: bei Männern europäischer Abstammung rund 8 %, dieselbe Seite). Die
# ursprüngliche Palette hatte Rot #dc2626 direkt neben Grün #16a34a. Schwarz aus dem Original-Set
# ist durch ein Braun ersetzt (nicht eigens auf Unterscheidbarkeit geprüft),
# da die Packstation (DEPOT_COLOR) bereits fast schwarz ist. Bei mehr
# Batches als Farben (auf Nutzeranfrage geprüft, u. a. das
# "Heterogene Artikelgrößen"-Szenario mit 15 Batches) wiederholt sich die
# Farbe zwar, aber build_warehouse_overview_figure/build_batch_detail_figure
# wechseln dann zusätzlich das Marker-Symbol (siehe BATCH_MARKER_SYMBOLS) -
# beides zusammen bleibt bis zu len(BATCH_COLORS)*len(BATCH_MARKER_SYMBOLS)
# Batches eindeutig unterscheidbar.
BATCH_COLORS = ["#0072B2", "#D55E00", "#009E73", "#E69F00", "#CC79A7", "#56B4E9", "#F0E442", "#8B4513"]
BATCH_MARKER_SYMBOLS = ["circle", "square", "diamond", "triangle-up", "x", "cross", "pentagon", "hexagon"]
AISLE_COLOR = "#d1d5db"
CROSS_AISLE_COLOR = "#9ca3af"
DEPOT_COLOR = "#111827"
EPS = 1e-9

DEFAULT_N_ORDERS = 24
DEFAULT_ITEMS_MIN = 2
DEFAULT_ITEMS_MAX = 6
DEFAULT_N_AISLES = 8
DEFAULT_AISLE_LENGTH = 30.0
DEFAULT_AISLE_SPACING = 3.0
DEFAULT_BATCH_CAPACITY = 15

# Kapazitätsart: "Positionen" (jede Position zählt 1, das einfache Modell) oder "Volumen (l)" (Positionen haben
# unterschiedliches Volumen, realistischer bei sehr heterogenen Artikel-
# größen, z. B. Grocery/General-Merchandise-Sortimenten - auf Nutzeranfrage
# als zweiter, umschaltbarer Modus ergänzt statt den bisherigen zu ersetzen,
# da "Positionen" für gleichförmige Sortimente weiterhin die einfachere,
# realistische Vereinfachung ist).
CAPACITY_MODE_POSITIONS = "Positionen"
CAPACITY_MODE_VOLUME = "Volumen (l)"
DEFAULT_ITEM_VOLUME_MIN = 1.0
DEFAULT_ITEM_VOLUME_MAX = 4.0
DEFAULT_BATCH_CAPACITY_VOLUME = 40.0

# Kommissionier-Kennzahlen: Richtwerte für einen Handkommissionierer im
# Lager mit Kommissionierwagen (kein Routenzug/automatisiertes System).
DEFAULT_WALKING_SPEED_MPS = 1.3
DEFAULT_PICK_TIME_S = 18.0
DEFAULT_COST_PER_HOUR = 28.0

LOCAL_SEARCH_MAX_MOVES = 200

# Iterated Local Search (Perturbation + Re-Optimierung) obendrauf auf die
# Inter-Batch-Suche: auf Nutzeranfrage benchmarkt und ergänzt (0-6% kürzere
# Distanz auf realistischen Instanzgrößen ggü. dem Stand vor ILS, siehe
# README-Benchmark "konsolidierte Kennzahlen").
# ILS_TIME_BUDGET_S begrenzt statt einer festen Neustart-Zahl bewusst die
# ZEIT: bei kleinen Instanzen passen so viele Dutzend Neustarts in das
# Budget, bei sehr großen (teure Einzelsuche) nur wenige oder gar keiner -
# das Budget skaliert sich dadurch automatisch mit der Instanzgröße, ohne
# das ohnehin schon dokumentierte Extremfall-Risiko (siehe README) zu
# verschärfen. ILS_MAX_RESTARTS ist nur ein zusätzliches Sicherheitsnetz für
# sehr kleine, sehr schnelle Instanzen (verhindert unnötig viele Neustarts,
# wenn das Zeitbudget dort ohnehin nie ausgeschöpft würde).
ILS_TIME_BUDGET_S = 1.5
ILS_MAX_RESTARTS = 40
ILS_PERTURB_STRENGTH = 2

# Zielwahl in Anlehnung an UCB1 (Auer et al. 2002): die Ziel-Batch-Wahl in perturb_batches ist
# nicht gleichverteilt zufällig, sondern gewichtet nach Erfolgsrate PLUS einem Bonus für wenig
# ausprobierte (Bestellung, Ziel-Batch)-Paare. Die Regret-Schranke von UCB1 gilt hier nicht (siehe
# README). UCB_EXPLORATION_C=1.4 liegt nahe bei sqrt(2), der Konstante im UCB1-Index bei Auer et al.
UCB_EXPLORATION_C = 1.4
