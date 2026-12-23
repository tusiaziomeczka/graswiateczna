
import random
from pathlib import Path
import streamlit as st

# =========================================================
# ŚWIĄTECZNE ZAGADKI – WIELKA RODZINNA GRA WIGILIJNA
# =========================================================

st.set_page_config(
    page_title="Świąteczne zagadki",
    page_icon="🎄",
    layout="centered"
)

# -------------------- WYGLĄD --------------------

st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at top, #21483a 0%, #102c25 52%, #091d19 100%);
    color: #f7f0df !important;
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
}

/* Nagłówki */
h1, h2, h3, h4 {
    color: #f7e9c5 !important;
    font-family: 'Playfair Display', serif !important;
}

/* Zwykły tekst */
p, label, .stMarkdown, [data-testid="stMarkdownContainer"],
.stText, li, span {
    color: #f7f0df;
    font-family: 'DM Sans', sans-serif;
}

/* Panele */
.hero, .panel {
    border: 1px solid rgba(216,182,106,.4);
    border-radius: 22px;
    background: rgba(255,255,255,.055);
    padding: 1.5rem;
    margin: .7rem 0;
}

.hero {
    text-align: center;
    padding: 2rem 1rem;
}

.hero h1 {
    font-size: clamp(2rem, 6vw, 3.5rem);
    letter-spacing: .03em;
}

.hero p, .muted {
    color: #e4d3a8 !important;
    text-align: center;
}

.orn {
    color: #d8b66a !important;
    letter-spacing: .5rem;
}

/* Pytania */
.question {
    font-family: 'Playfair Display', serif;
    font-size: clamp(1.45rem, 4vw, 2.1rem);
    line-height: 1.35;
    text-align: center;
    color: #fff4d8 !important;
    padding: 1.2rem .2rem;
}

/* Złote karty */
.gold {
    background: linear-gradient(135deg,#f7e7b5,#d5ae59 50%,#f8e9bd);
    color: #382b13 !important;
    border: 3px double #9b762d;
    border-radius: 20px;
    padding: 2rem 1.4rem;
    text-align: center;
}

.gold h2, .gold p, .gold small {
    color: #382b13 !important;
}

/* Przyciski */
div.stButton > button {
    border-radius: 14px;
    border: 1px solid #d8b66a;
    background: linear-gradient(135deg,#e1c47d,#c59b47);
    color: #1b2c23 !important;
    font-weight: 800;
    min-height: 3.1rem;
}

div.stButton > button:hover {
    filter: brightness(1.08);
    color: #102c25 !important;
    border-color: #f5dfa4;
}

/* Liczniki */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,.07);
    padding: 12px 16px;
    border: 1px solid rgba(216,182,106,.25);
    border-radius: 14px;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #fff4d8 !important;
}

/* Odpowiedzi w quizie i kolędach */
div[role="radiogroup"] label,
div[role="radiogroup"] label p,
div[role="radiogroup"] label div,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #fff4d8 !important;
}

/* Pola wyboru */
.stSelectbox div,
.stTextInput input,
.stTextArea textarea {
    color: #fff4d8 !important;
}

/* Komunikaty */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #fff4d8 !important;
}

/* Tekst pomocniczy */
small, .stCaption {
    color: #e4d3a8 !important;
}

/* Linie i separatory */
hr {
    border-color: rgba(216,182,106,.35);
}
/* POPRAWKA: ciemny tekst na białych tłach */
div[role="radiogroup"] label,
div[role="radiogroup"] label p,
div[role="radiogroup"] label span,
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] p {
    color: #26352b !important;
}

/* Tekst w polach wyboru */
div[data-baseweb="select"] *,
div[data-baseweb="popover"] *,
div[data-baseweb="menu"] * {
    color: #26352b !important;
}

/* Tekst w jasnych komunikatach */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #26352b !important;
/* JASNE I CZYTELNE ODPOWIEDZI – QUIZ, KOLĘDY I PIOSENKI */
[data-testid="stRadio"] label,
[data-testid="stRadio"] label *,
[data-testid="stRadio"] p,
div[role="radiogroup"] label,
div[role="radiogroup"] label *,
div[role="radiogroup"] p {
    color: #fff4d8 !important;
    opacity: 1 !important;
}

/* Tekst podpowiedzi i pytań */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #26352b !important;
}
/* OSTATECZNA POPRAWKA – TEKST ODPOWIEDZI W QUIZIE */
[data-testid="stRadio"],
[data-testid="stRadio"] *,
[data-testid="stRadio"] label,
[data-testid="stRadio"] label *,
[data-testid="stRadio"] p,
label[data-baseweb="radio"],
label[data-baseweb="radio"] * {
    color: #fff4d8 !important;
    -webkit-text-fill-color: #fff4d8 !important;
    opacity: 1 !important;
}
</style>

""", unsafe_allow_html=True)


# -------------------- BAZY DANYCH --------------------


# ==============================
# KOLĘDY I PIOSENKI ŚWIĄTECZNE
# ==============================

CAROLS = [
    {
        "title": "Cicha noc",
        "hint": "Cicha noc, święta noc,\nPokój niesie ludziom wszem."
    },
    {
        "title": "Wśród nocnej ciszy",
        "hint": "Wśród nocnej ciszy głos się rozchodzi:\nWstańcie, pasterze, Bóg się wam rodzi."
    },
    {
        "title": "Bóg się rodzi",
        "hint": "Bóg się rodzi, moc truchleje,\nPan niebiosów obnażony."
    },
    {
        "title": "Dzisiaj w Betlejem",
        "hint": "Dzisiaj w Betlejem, dzisiaj w Betlejem\nWesoła nowina."
    },
    {
        "title": "Przybieżeli do Betlejem",
        "hint": "Przybieżeli do Betlejem pasterze,\nGrając skocznie Dzieciąteczku na lirze."
    },
    {
        "title": "Lulajże Jezuniu",
        "hint": "Lulajże, Jezuniu, moja perełko,\nLulaj, ulubione me pieścidełko."
    },
    {
        "title": "Gdy śliczna Panna",
        "hint": "Gdy śliczna Panna Syna kołysała,\nZ wielkim weselem tak Jemu śpiewała."
    },
    {
        "title": "Jezus malusieńki",
        "hint": "Jezus malusieńki leży wśród stajenki,\nPłacze z zimna, nie dała Mu Matusia sukienki."
    },
    {
        "title": "Skrzypi wóz",
        "hint": "Wesoła piosenka o skrzypiącym wozie,\nktórym podróżują świąteczni goście."
    },
    {
        "title": "Pójdźmy wszyscy do stajenki",
        "hint": "Pójdźmy wszyscy do stajenki,\nDo Jezusa i Panienki."
    },
    {
        "title": "Merry Christmas Everyone",
        "hint": "Snow is falling, all around me...\nWszyscy świętują i życzą sobie wesołych świąt!"
    },
    {
        "title": "Jingle Bells",
        "hint": "Jingle bells, jingle bells,\nJingle all the way."
    },
    {
        "title": "Gdy się Chrystus rodzi",
        "hint": "Gdy się Chrystus rodzi i na świat przychodzi,\nCiemna noc w jasności promienistej brodzi."
    },
    {
        "title": "Last Christmas",
        "hint": "Last Christmas I gave you my heart...\nPiosenka o miłości i złamanym sercu."
    },
    {
        "title": "All I Want for Christmas Is You",
        "hint": "I don't want a lot for Christmas...\nW święta liczy się tylko jedna osoba."
    },
]

def draw_carol():
    """Losuje utwór i cztery odpowiedzi, zawsze z prawidłowym tytułem."""

    song = random.choice(CAROLS)

    wrong_answers = [
        item["title"]
        for item in CAROLS
        if item["title"] != song["title"]
    ]

    options = random.sample(wrong_answers, 3)
    options.append(song["title"])
    random.shuffle(options)

    return song, options


def show_carol_question():
    """Wyświetla zadanie z rozpoznawania kolędy."""

    if "current_carol" not in st.session_state:
        song, options = draw_carol()
        st.session_state.current_carol = song
        st.session_state.carol_options = options
        st.session_state.carol_answered = False

    song = st.session_state.current_carol
    options = st.session_state.carol_options

    st.markdown("### 🎵 Zgadnij kolędę!")
    st.write("Rozpoznaj świąteczny utwór na podstawie wskazówki.")

    st.info("💡 " + song["hint"])

    if not st.session_state.carol_answered:
        answer = st.radio(
            "Wybierz prawidłowy tytuł:",
            options,
            key="carol_choice"
        )

        if st.button("ZATWIERDŹ ODPOWIEDŹ 🎄"):
            st.session_state.carol_answered = True
            st.session_state.carol_user_answer = answer

            if answer == song["title"]:
                st.session_state.points += 1
                st.success("Brawo! Poprawna odpowiedź! +1 punkt 🎉")
            else:
                st.error("Niestety, tym razem się nie udało!")

            st.write("Prawidłowa odpowiedź: **" + song["title"] + "**")

    else:
        st.write(
            "Prawidłowa odpowiedź: **" + song["title"] + "**"
        )

    if st.session_state.carol_answered:
        if st.button("NASTĘPNE ZADANIE ➜"):
            del st.session_state.current_carol
            del st.session_state.carol_options
            del st.session_state.carol_answered
            if "carol_choice" in st.session_state:
                del st.session_state.carol_choice
            st.rerun()


FAMILY_QUESTIONS = [
    "Kto z nas byłby najlepszym Świętym Mikołajem?",
    "Kto robi najlepsze pierogi?",
    "Kto najprędzej zasnąłby przy wigilijnym stole?",
    "Kto najgłośniej śpiewa kolędy, nie znając słów?",
    "Kto najprędzej zgubiłby prezent?",
    "Kto wydałby wszystkie pieniądze na prezenty?",
    "Kto najłatwiej dałby się nabrać na świąteczny żart?",
    "Kto najprędzej wyjechałby na spontaniczną wycieczkę?",
    "Kto najdłużej wytrzymałby bez telefonu?",
    "Kto pomyliłby daty i przyszedł dzień wcześniej?",
    "Kto najlepiej poradziłby sobie jako elf?",
    "Kto najprędzej zjadłby wszystkie świąteczne ciasta?",
    "Kto najprawdopodobniej zostałby milionerem?",
    "Kto najdłużej przetrwałby na bezludnej wyspie?",
    "Kto zawsze wie, gdzie schowano zapasowe słodycze?",
    "Kto najdłużej wybierałby prezent, a na końcu kupiłby skarpetki?",
    "Kto zrobiłby najbardziej przesadzoną dekorację domu?",
    "Kto zapomniałby, komu kupił jaki prezent?",
    "Kto pierwszy zaproponowałby dokładkę?",
    "Kto najprędzej zacząłby tańczyć do kolęd?",
    "Kto pomyliłby sól z cukrem podczas pieczenia?",
    "Kto najprędzej zaprzyjaźniłby się z reniferem?",
    "Kto kupiłby prezent samemu sobie i podpisał go od Mikołaja?",
    "Kto spakowałby walizkę na wyjazd w pięć minut?",
    "Kto potrafiłby zasnąć w dowolnym miejscu?",
    "Kto najprędzej zgubiłby się w drodze do własnego domu?",
    "Kto zrobiłby najlepszy domek z piernika?",
    "Kto najprędzej zgubiłby telefon, trzymając go w ręce?",
    "Kto zostałby kapitanem rodzinnej wyprawy?",
    "Kto kupiłby bilet na wyjazd bez sprawdzenia pogody?",
    "Kto wymyśliłby najgorszy, ale najśmieszniejszy dowcip?",
    "Kto najprędzej zrobiłby spontaniczny remont?",
    "Kto wybrałby święta na plaży zamiast przy kominku?",
    "Kto zrobiłby najwięcej zdjęć jedzenia?",
    "Kto najłatwiej wzruszyłby się przy świątecznym filmie?",
    "Kto najprędzej zaśpiewałby kolędę w środku lata?",
    "Kto spędziłby godzinę na wybieraniu papieru do pakowania?",
    "Kto przetrwałby tydzień, jedząc tylko pierogi?",
    "Kto najczęściej mówi, że już wychodzi, ale nadal siedzi?",
    "Kto pierwszy zauważyłby, że brakuje jednego pierniczka?",
]

ACTIONS = [
    "upiec sto pierników w jeden wieczór",
    "zorganizować święta na drugim końcu świata",
    "zapomnieć, gdzie schował bombki",
    "zostać szefem kuchni wigilijnej",
    "przekonać wszystkich do karaoke",
    "zrobić zakupy na ostatnią chwilę",
    "przypadkiem zdradzić, co jest w prezencie",
    "zorganizować konkurs na najładniejszy sweter",
    "zbudować igloo dla całej rodziny",
    "wymyślić nową kolędę",
    "przetrwać dzień bez słodyczy",
    "zrobić najbardziej kreatywną choinkę",
    "zorganizować rodzinny turniej planszówek",
    "zgubić się w galerii handlowej",
    "zostać gwiazdą świątecznego talent show",
    "zaproponować wyjazd bez planu",
    "przygotować najlepszy gorący napój",
    "zostać opiekunem reniferów",
    "zorganizować bitwę na śnieżki",
    "zrobić idealne zdjęcie całej rodziny",
    "wygrać konkurs jedzenia pierogów",
    "zostać detektywem i odnaleźć ukryty prezent",
    "założyć własną świąteczną cukiernię",
    "zaproponować wspólne morsowanie",
    "rozśmieszyć wszystkich podczas poważnej chwili",
    "spędzić cały dzień w piżamie",
    "zjeść deser przed obiadem",
]

for action in ACTIONS:
    FAMILY_QUESTIONS.append(
        f"Kto z nas najprędzej {action}?"
    )

PREDICTIONS = [
    "Przed Tobą podróż, której długo nie zapomnisz.",
    "Ktoś z rodziny sprawi Ci niespodziankę w najmniej spodziewanym momencie.",
    "W końcu zrealizujesz plan, który odkładasz od miesięcy.",
    "Twoje konto bankowe przeżyje trudne chwile przez jedną zachciankę.",
    "Szczęście znajdzie Cię wtedy, gdy przestaniesz go szukać.",
    "Poznasz miejsce, do którego będziesz chciał_a wrócić.",
    "Czeka Cię rozmowa, która poprawi Ci humor.",
    "Zrobisz coś spontanicznego i okaże się to świetną decyzją.",
    "Ktoś doceni coś, co robisz bez rozgłosu.",
    "W Twoim życiu pojawi się nowa pasja.",
    "Zostaniesz bohaterem rodzinnej anegdoty.",
    "Przed Tobą wyjątkowo udany dzień.",
    "Spełni się małe marzenie, o którym prawie już zapomniałeś_aś.",
    "Znajdziesz coś, czego szukałeś_aś od dawna.",
    "Przypadek zaprowadzi Cię w bardzo dobre miejsce.",
    "Twoja cierpliwość zostanie nagrodzona.",
    "W 2027 roku częściej będziesz mówić „dlaczego nie?”.",
    "Zaskoczy Cię wiadomość, która wywoła szeroki uśmiech.",
    "Przed Tobą rok pełen dobrego jedzenia i spontanicznych przygód.",
    "Spotkasz osobę, która podsunie Ci świetny pomysł.",
    "Wreszcie znajdziesz czas na odpoczynek.",
    "Twoja kreatywność uratuje sytuację.",
    "Przed Tobą dzień, w którym wszystko pójdzie gładko.",
    "Ktoś przygotuje dla Ciebie coś od serca.",
    "Zrobisz porządek w sprawie, którą odkładasz od dawna.",
]

WORLD_QUESTIONS = [
    {
        "question": "W którym kraju popularne jest chowanie mioteł w Wigilię?",
        "options": ["Norwegia", "Hiszpania", "Japonia", "Kanada"],
        "answer": "Norwegia",
        "explanation": "To norweski zwyczaj wywodzący się z dawnych wierzeń ludowych."
    },
    {
        "question": "Jak nazywa się meksykańska tradycja procesji przed Bożym Narodzeniem?",
        "options": ["Las Posadas", "La Tomatina", "Día de Muertos", "Carnaval"],
        "answer": "Las Posadas",
        "explanation": "Las Posadas odbywają się w Meksyku w dniach przed Bożym Narodzeniem."
    },
    {
        "question": "W którym kraju La Befana przynosi dzieciom prezenty w styczniu?",
        "options": ["Włochy", "Finlandia", "Irlandia", "Grecja"],
        "answer": "Włochy",
        "explanation": "La Befana to postać włoskiego folkloru związana ze świętem Trzech Króli."
    },
    {
        "question": "Jak nazywa się katalońska figurka obecna w szopkach?",
        "options": ["Caganer", "Krampus", "Tomte", "Belsnickel"],
        "answer": "Caganer",
        "explanation": "Caganer to humorystyczna figurka z katalońskich szopek."
    },
    {
        "question": "W którym kraju popularny jest świąteczny posiłek z KFC?",
        "options": ["Japonia", "Norwegia", "Brazylia", "Islandia"],
        "answer": "Japonia",
        "explanation": "W Japonii kampania marketingowa z lat 70. spopularyzowała świąteczny zestaw KFC."
    },
    {
        "question": "Jak nazywają się islandzkie postacie odwiedzające dzieci przed świętami?",
        "options": ["Jólasveinar", "Lutin", "Nisse", "Trolle"],
        "answer": "Jólasveinar",
        "explanation": "Jólasveinar to postacie z islandzkiego folkloru."
    },
    {
        "question": "Jak nazywa się niemieckie ciasto bożonarodzeniowe z bakaliami?",
        "options": ["Stollen", "Panettone", "Pavlova", "Turrón"],
        "answer": "Stollen",
        "explanation": "Stollen to niemiecki wypiek drożdżowy z bakaliami."
    },
    {
        "question": "Z jakim krajem kojarzy się panettone?",
        "options": ["Włochy", "Niemcy", "Meksyk", "Szwecja"],
        "answer": "Włochy",
        "explanation": "Panettone wywodzi się z Mediolanu."
    },
    {
        "question": "Jak nazywa się francuski deser w kształcie polana?",
        "options": ["Bûche de Noël", "Stollen", "Kransekake", "Mince pie"],
        "answer": "Bûche de Noël",
        "explanation": "To ciasto dekorowane tak, by przypominało drewniane polano."
    },
    {
        "question": "W którym kraju sauna może być częścią przygotowań do Wigilii?",
        "options": ["Finlandia", "Portugalia", "Argentyna", "Belgia"],
        "answer": "Finlandia",
        "explanation": "Sauna jest ważnym elementem fińskiej kultury."
    },
    {
        "question": "Jak nazywa się szwedzki kozioł ze słomy?",
        "options": ["Julbock", "Caganer", "Krampus", "La Befana"],
        "answer": "Julbock",
        "explanation": "Julbock to tradycyjna skandynawska ozdoba."
    },
    {
        "question": "Jak nazywa się islandzka tradycja obdarowywania książkami?",
        "options": ["Jólabókaflóð", "Las Posadas", "Simbang Gabi", "Julbock"],
        "answer": "Jólabókaflóð",
        "explanation": "To islandzka tradycja książkowa związana z Bożym Narodzeniem."
    },
    {
        "question": "Jak nazywa się duński deser ryżowy z migdałem?",
        "options": ["Risalamande", "Panettone", "Stollen", "Turrón"],
        "answer": "Risalamande",
        "explanation": "Risalamande to duński deser świąteczny."
    },
    {
        "question": "Jak nazywa się hiszpański nugat migdałowy?",
        "options": ["Turrón", "Stollen", "Pavlova", "Panettone"],
        "answer": "Turrón",
        "explanation": "Turrón to tradycyjny hiszpański słodki przysmak."
    },
    {
        "question": "W którym kraju znane są lampiony parol?",
        "options": ["Filipiny", "Islandia", "Niemcy", "Kanada"],
        "answer": "Filipiny",
        "explanation": "Parol to gwiaździsty lampion będący ważnym symbolem filipińskich świąt."
    },
]

QUIZ_QUESTIONS = [
    {
        "question": "Ile niedziel obejmuje tradycyjnie Adwent?",
        "options": ["Dwie", "Trzy", "Cztery", "Pięć"],
        "answer": "Cztery",
        "explanation": "Adwent obejmuje cztery niedziele poprzedzające Boże Narodzenie."
    },
    {
        "question": "Kiedy w Polsce obchodzimy Wigilię Bożego Narodzenia?",
        "options": ["6 grudnia", "24 grudnia", "25 grudnia", "31 grudnia"],
        "answer": "24 grudnia",
        "explanation": "Wigilia Bożego Narodzenia przypada 24 grudnia."
    },
    {
        "question": "Jak nazywa się okres przygotowania do Bożego Narodzenia?",
        "options": ["Wielki Post", "Adwent", "Oktawa", "Karnawał"],
        "answer": "Adwent",
        "explanation": "Adwent jest okresem przygotowania do Bożego Narodzenia."
    },
    {
        "question": "Ile potraw tradycyjnie często podaje się na polskim stole wigilijnym?",
        "options": ["Siedem", "Dziewięć", "Dwanaście", "Piętnaście"],
        "answer": "Dwanaście",
        "explanation": "W polskiej tradycji często mówi się o dwunastu potrawach wigilijnych."
    },
    {
        "question": "Co symbolizuje dodatkowe nakrycie na polskim stole wigilijnym?",
        "options": [
            "Miejsce dla gospodarza",
            "Gotowość przyjęcia niespodziewanego gościa",
            "Pamięć o Mikołaju",
            "Koniec postu"
        ],
        "answer": "Gotowość przyjęcia niespodziewanego gościa",
        "explanation": "Dodatkowe nakrycie jest znakiem pamięci i gościnności."
    },
    {
        "question": "Jak nazywa się cienki wypiek, którym dzielimy się przed kolacją wigilijną?",
        "options": ["Maca", "Opłatek", "Chałka", "Podpłomyk"],
        "answer": "Opłatek",
        "explanation": "Dzielenie się opłatkiem jest ważnym polskim zwyczajem wigilijnym."
    },
    {
        "question": "Kiedy w Polsce obchodzimy Mikołajki?",
        "options": ["1 grudnia", "6 grudnia", "24 grudnia", "6 stycznia"],
        "answer": "6 grudnia",
        "explanation": "Mikołajki przypadają 6 grudnia."
    },
    {
        "question": "Jak nazywa się pieśń religijna związana z Bożym Narodzeniem?",
        "options": ["Mazur", "Kolęda", "Hymn państwowy", "Psalm pokutny"],
        "answer": "Kolęda",
        "explanation": "Kolędy są pieśniami związanymi z narodzeniem Jezusa."
    },
    {
        "question": "Jak nazywa się przedstawienie ukazujące narodzenie Jezusa?",
        "options": ["Jasełka", "Dożynki", "Misterium pasyjne", "Andrzejki"],
        "answer": "Jasełka",
        "explanation": "Jasełka przedstawiają scenę narodzenia Jezusa."
    },
    {
        "question": "Co tradycyjnie umieszcza się na szczycie choinki?",
        "options": ["Dzwonek rowerowy", "Gwiazdę lub szpic", "Wieniec laurowy", "Wstążkę z imieniem"],
        "answer": "Gwiazdę lub szpic",
        "explanation": "Na czubku choinki często umieszcza się gwiazdę lub ozdobny szpic."
    },
    {
        "question": "Jak nazywa się roślina o czerwonych liściach, często używana jako dekoracja świąteczna?",
        "options": ["Poinsecja", "Lawenda", "Frezja", "Narcyz"],
        "answer": "Poinsecja",
        "explanation": "Poinsecja jest znana także jako gwiazda betlejemska."
    },
    {
        "question": "Którego dnia przypada święto Trzech Króli?",
        "options": ["24 grudnia", "25 grudnia", "31 grudnia", "6 stycznia"],
        "answer": "6 stycznia",
        "explanation": "Uroczystość Objawienia Pańskiego obchodzona jest 6 stycznia."
    },
    {
        "question": "Jak nazywa się wieniec z czterema świecami używany w Adwencie?",
        "options": ["Wieniec dożynkowy", "Wieniec adwentowy", "Korona królewska", "Girlanda paschalna"],
        "answer": "Wieniec adwentowy",
        "explanation": "Na wieńcu adwentowym znajdują się cztery świece."
    },
    {
        "question": "Jak nazywa się scena z figurkami przedstawiająca narodzenie Jezusa?",
        "options": ["Szopka", "Palma", "Ołtarz polowy", "Kapliczka majowa"],
        "answer": "Szopka",
        "explanation": "Szopki bożonarodzeniowe przedstawiają scenę narodzenia Jezusa."
    },
    {
        "question": "Który składnik często pojawia się w piernikach?",
        "options": ["Bazylia", "Przyprawy korzenne", "Ocet", "Koperek"],
        "answer": "Przyprawy korzenne",
        "explanation": "Pierniki zawdzięczają charakterystyczny smak m.in. przyprawom korzennym."
    },
]


# -------------------- ROZBUDOWANIE PUL --------------------

# Tworzymy różne warianty pytań rodzinnych.
# Dzięki temu losowania są bardziej różnorodne.

FAMILY_ACTIONS = [
    "zrobiłby najlepszy domek z piernika",
    "zorganizowałby święta na plaży",
    "zapomniałby o kupieniu prezentów",
    "zjadłby najwięcej pierogów",
    "najdłużej wybierałby prezent",
    "zostałby najlepszym elfem",
    "najprędzej zgubiłby się w galerii",
    "wymyśliłby nową kolędę",
    "zrobiłby najbardziej kreatywną choinkę",
    "zorganizowałby rodzinne karaoke",
    "najprędzej zaprzyjaźniłby się z reniferem",
    "wyjechałby spontanicznie w góry",
    "zrobiłby najwięcej zdjęć",
    "zorganizowałby bitwę na śnieżki",
    "zostałby gwiazdą świątecznego filmu",
    "najprędzej pomyliłby prezenty",
    "zjadłby deser przed obiadem",
    "przetrwałby tydzień bez telefonu",
    "przygotowałby najlepszy barszcz",
    "najprędzej zasnąłby na kanapie",
]

for action in FAMILY_ACTIONS:
    FAMILY_QUESTIONS.append(f"Kto z nas {action}?")

# -------------------- FUNKCJE --------------------

def create_pool():
    pool = []

    for item in CAROLS:
        pool.append({"type": "carol", "data": item})

    for item in WORLD_QUESTIONS:
        pool.append({"type": "world", "data": item})

    for item in FAMILY_QUESTIONS:
        pool.append({"type": "family", "data": item})

    for item in PREDICTIONS:
        pool.append({"type": "prediction", "data": item})

    for item in QUIZ_QUESTIONS:
        pool.append({"type": "quiz", "data": item})

    random.shuffle(pool)
    return pool


def start_new_round():
    st.session_state.pool = create_pool()
    st.session_state.current = None
    st.session_state.completed = 0
    st.session_state.points = 0
    st.session_state.answered = False
    st.session_state.revealed = False
    st.session_state.final = False



def draw_task():
    if st.session_state.pool:
        st.session_state.current = st.session_state.pool.pop()
        st.session_state.answered = False
        st.session_state.revealed = False
        st.session_state.was_correct = False

        # Jeśli wylosowano kolędę, przygotuj odpowiedzi
        if st.session_state.current["type"] == "carol":
            correct_title = st.session_state.current["data"]["title"]

            wrong_answers = [
                item["title"]
                for item in CAROLS
                if item["title"] != correct_title
            ]

            options = random.sample(wrong_answers, 3)
            options.append(correct_title)
            random.shuffle(options)

            st.session_state.carol_options = options



def complete_task(points=0, correct=False):
    if not st.session_state.answered:
        st.session_state.points += points
        st.session_state.completed += 1
        st.session_state.answered = True
        st.session_state.was_correct = correct


# -------------------- STAN GRY --------------------

if "pool" not in st.session_state:
    start_new_round()

if "current" not in st.session_state:
    st.session_state.current = None

if "answered" not in st.session_state:
    st.session_state.answered = False

if "revealed" not in st.session_state:
    st.session_state.revealed = False

if "completed" not in st.session_state:
    st.session_state.completed = 0

if "points" not in st.session_state:
    st.session_state.points = 0

if "final" not in st.session_state:
    st.session_state.final = False


# -------------------- NAGŁÓWEK --------------------

st.markdown("""
<div class="hero">
    <div class="orn">✦ ❄ ✦ ❄ ✦</div>
    <h1>🎄 ŚWIĄTECZNE ZAGADKI 🎄</h1>
    <p>Wielka rodzinna gra wigilijna</p>
    <div class="orn">✧ ✧ ✧</div>
</div>
""", unsafe_allow_html=True)

a, b, c = st.columns(3)
a.metric("🎁 Wykonane zadania", st.session_state.completed)
b.metric("⭐ Punkty", st.session_state.points)
c.metric("🎲 Pozostało", len(st.session_state.pool))


# -------------------- LOSOWANIE --------------------

if st.session_state.current is None and not st.session_state.final:

    if st.session_state.pool:
        st.markdown("""
        <div class="panel">
            <div class="question">Co tym razem kryje świąteczna pula?</div>
            <p class="muted">Pięć rodzajów zabawy. Jedno losowanie. Zero przewidywania!</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🎲 LOSUJ ZADANIE", use_container_width=True):
            draw_task()
            st.rerun()

    else:
        st.markdown("""
        <div class="panel">
            <div class="question">Wszystkie zadania odkryte! 🎉</div>
            <p class="muted">Czas na wielki finał albo kolejną rundę.</p>
        </div>
        """, unsafe_allow_html=True)

        x, y = st.columns(2)

        if x.button("🏆 WIELKI FINAŁ", use_container_width=True):
            st.session_state.final = True
            st.rerun()

        if y.button("🔄 NOWA RUNDA", use_container_width=True):
            start_new_round()
            st.rerun()


# -------------------- WYŚWIETLANIE ZADANIA --------------------

if st.session_state.current is not None:

    task = st.session_state.current
    data = task["data"]
    task_type = task["type"]

    st.markdown('<div class="panel">', unsafe_allow_html=True)

   
    # KOLĘDA
    if task_type == "carol":

        st.markdown("### 🎶 Zgadnij kolędę!")

        st.markdown(
            '<div class="question">Rozpoznaj świąteczny utwór!</div>',
            unsafe_allow_html=True
        )

        st.info("💡 " + data["hint"])

        choice = st.radio(
            "Wybierz prawidłowy tytuł:",
            st.session_state.carol_options,
            key=f"carol_choice_{st.session_state.completed}",
            index=None
        )

        if not st.session_state.answered:
            if st.button(
                "SPRAWDŹ ODPOWIEDŹ",
                use_container_width=True,
                disabled=choice is None
            ):
                correct = choice == data["title"]

                complete_task(
                    1 if correct else 0,
                    correct
                )

                st.rerun()

        if st.session_state.answered:

            if st.session_state.was_correct:
                st.success("Brawo! Poprawna odpowiedź! +1 punkt ⭐")
            else:
                st.error("Niestety, tym razem się nie udało!")

            st.info("Prawidłowa odpowiedź: " + data["title"])

    # CIEKAWOSTKI ZE ŚWIATA
    elif task_type == "world":

        st.markdown("### 🌍 Świąteczne ciekawostki")

        st.markdown(
            f'<div class="question">{data["question"]}</div>',
            unsafe_allow_html=True
        )

        choice = st.radio(
            "Wybierz jedną odpowiedź:",
            data["options"],
            key="world_choice",
            index=None
        )

        if not st.session_state.answered:
            if st.button(
                "SPRAWDŹ ODPOWIEDŹ",
                use_container_width=True,
                disabled=choice is None
            ):
                correct = choice == data["answer"]
                complete_task(1 if correct else 0, correct)
                st.rerun()

        if st.session_state.answered:
            if st.session_state.was_correct:
                st.success("Świetnie! Poprawna odpowiedź. +1 punkt ⭐")
            else:
                st.error(f"Poprawna odpowiedź: {data['answer']}")

            st.info(data["explanation"])

    # PYTANIA RODZINNE
    elif task_type == "family":

        st.markdown("### 😂 Kto z nas...?")

        st.markdown(
            f'<div class="question">{data}</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<p class="muted">Wskażcie osobę przy stole! '
            'Aplikacja nie zbiera odpowiedzi.</p>',
            unsafe_allow_html=True
        )

        if st.button("GOTOWE — LOSUJEMY DALEJ", use_container_width=True):
            complete_task()
            st.rerun()

    # ZŁOTA KARTA
    elif task_type == "prediction":

        st.markdown("### ✨ Złota karta")

        if not st.session_state.revealed:

            st.markdown("""
            <div class="gold">
                <div style="font-size:2.5rem">✧ ✨ ✧</div>
                <h2>Twoja przepowiednia na 2027</h2>
                <p>Los przygotował dla Ciebie małą niespodziankę…</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                "✨ ODKRYJ SWOJĄ PRZYSZŁOŚĆ",
                use_container_width=True
            ):
                st.session_state.revealed = True
                st.rerun()

        else:

            st.markdown(f"""
            <div class="gold">
                <div style="font-size:2rem">✧ ✨ ✧</div>
                <h2>Twoja przepowiednia na 2027</h2>
                <p style="font-size:1.3rem;font-weight:700">{data}</p>
                <small>Potraktuj to z przymrużeniem oka — to tylko zabawa!</small>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                "ZACHOWUJĘ PRZEPOWIEDNIĘ — DALEJ",
                use_container_width=True
            ):
                complete_task()
                st.rerun()

    # WIELKI QUIZ
    elif task_type == "quiz":

        st.markdown("### 🎅 Wielki quiz świąteczny")

        st.markdown(
            f'<div class="question">{data["question"]}</div>',
            unsafe_allow_html=True
        )

        choice = st.radio(
            "Wybierz poprawną odpowiedź:",
            data["options"],
            key="quiz_choice",
            index=None
        )

        if not st.session_state.answered:
            if st.button(
                "SPRAWDŹ ODPOWIEDŹ",
                use_container_width=True,
                disabled=choice is None
            ):
                correct = choice == data["answer"]
                complete_task(1 if correct else 0, correct)
                st.rerun()

        if st.session_state.answered:
            if st.session_state.was_correct:
                st.success("Brawo! Zdobywasz 1 punkt! ⭐")
            else:
                st.error(f"Poprawna odpowiedź: {data['answer']}")

            st.info(data["explanation"])

    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.answered:
        if st.button("🎲 LOSUJ KOLEJNE", use_container_width=True):
            draw_task()
            st.rerun()


# -------------------- WIELKI FINAŁ --------------------

if st.session_state.final:

    score = st.session_state.points

    if score >= 45:
        title = "Profesor Bożego Narodzenia"
    elif score >= 25:
        title = "Świąteczny ekspert"
    elif score >= 10:
        title = "Pomocnik Mikołaja"
    else:
        title = "Mistrz świątecznego relaksu"

    st.markdown(f"""
    <div class="panel">
        <div class="question">🏆 Wielki finał! 🏆</div>
        <h2 style="text-align:center">{title}</h2>
        <p style="text-align:center;font-size:1.2rem">
            Zdobyte punkty: <b>{score}</b><br>
            Wykonane zadania: <b>{st.session_state.completed}</b>
        </p>
        <p class="muted">
            Najważniejsze, że spędziliście ten czas razem.
            Wesołych Świąt! 🎄
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔄 ZAGRAJ PONOWNIE", use_container_width=True):
        start_new_round()
        st.rerun()


st.markdown("---")
st.markdown("""
<p class="muted">
🎄 Wesołych Świąt! Grajcie razem, śmiejcie się i nie podglądajcie puli. ✨
</p>
""", unsafe_allow_html=True)
