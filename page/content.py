"""Every text on the page, in both languages. build.py stops if one is missing.

Rule: only facts that are already public, each with its source and date.
"""

T = {
    "lang_name": {"en": "English", "bg": "Български"},
    "title": {
        "en": "MapsLab: maps and data for land",
        "bg": "MapsLab: карти и данни за земята",
    },
    "description": {
        "en": "Six works by MapsLab, Sofia: a national parcel map, land reports, farm checks by satellite, a drone survey, a building count and an open coordinate library.",
        "bg": "Шест работи на MapsLab, София: национална карта на имотите, справки за земя, сателитна проверка на парцели, заснемане с дрон, преброяване на сгради и отворена библиотека за координати.",
    },
    "skip": {"en": "Skip to content", "bg": "Към съдържанието"},
    "nav_works": {"en": "Works", "bg": "Работи"},
    "nav_code": {"en": "Open code", "bg": "Отворен код"},
    "nav_contact": {"en": "Contact", "bg": "Контакт"},
    "h1": {
        "en": ["Maps and data for land.", "See what we built."],
        "bg": ["Карти и данни за земята.", "Вижте какво изградихме."],
    },
    "lead": {
        "en": "MapsLab is a land-data practice in Sofia, led by Todor Lubenov. These are six of our works as they stand in December 2026. Each key figure has its source and date.",
        "bg": "MapsLab е практика за данни за земята в София, водена от Тодор Любенов. Това са шест от работите ни към декември 2026 г. Всяко основно число е с източник и дата.",
    },
    "field_label": {"en": "Six works, choose one", "bg": "Шест работи, изберете една"},
    "clients_h": {
        "en": "For wind, solar and battery developers",
        "bg": "За инвеститори във вятърни, фотоволтаични и батерийни паркове",
    },
    "clients_p": {
        "en": "Access roads for an 18-turbine wind park in north-east Bulgaria: the network we proposed is about 40% shorter than the one in the existing transport study. We delivered reports in Bulgarian and English and a web map.",
        "bg": "Пътен достъп за вятърен парк с 18 турбини в Североизточна България: предложената от нас мрежа е с около 40% по-къса от тази в съществуващото транспортно проучване. Предадохме доклади на български и английски и уеб карта.",
    },
    "clients_rec": {
        "en": "MapsLab Engineering · 2026 · concept level",
        "bg": "MapsLab Engineering · 2026 · концептуално ниво",
    },
    "clients_a": {"en": "See the studies we offer", "bg": "Вижте проучванията, които предлагаме"},
    "code_h": {"en": "Open code", "bg": "Отворен код"},
    "code_p": {
        "en": "Most of our code is private, because it runs products and client work. These three projects are public.",
        "bg": "Повечето ни код е частен, защото с него работят продуктите и проектите за клиенти. Тези три проекта са публични.",
    },
    "contact_h": {
        "en": "Tell us the place and what you need to decide.",
        "bg": "Кажете ни мястото и какво трябва да решите.",
    },
    "contact_p": {
        "en": "Send a short message through the form on mapslab.io. We reply by email.",
        "bg": "Изпратете кратко съобщение през формата на mapslab.io. Отговаряме по имейл.",
    },
    "contact_a": {"en": "Write to us", "bg": "Пишете ни"},
    "credits": {
        "en": "Pictures: our own live pages, captured on 31 December 2026. Map data: cadastre АГКК; farm blocks and aerial photo МЗХ; © OpenStreetMap contributors, © OpenMapTiles, OpenFreeMap; modified Copernicus Sentinel data 2022–2026; rents НСИ; boundaries © EuroGeographics.",
        "bg": "Изображения: нашите страници на живо, заснети на 31 декември 2026 г. Данни за картите: кадастър АГКК; физически блокове и ортофото МЗХ; © участниците в OpenStreetMap, © OpenMapTiles, OpenFreeMap; променени данни от Copernicus Sentinel 2022–2026; ренти НСИ; граници © EuroGeographics.",
    },
}

SITE = {"en": "https://www.mapslab.io/", "bg": "https://www.mapslab.io/bg/"}

# In page order. `img` with {l} has one capture per language.
WORKS = [
    {
        "id": "map",
        "mark": "maps-mark.svg",
        "strip": "strip-map.webp",
        "img": "map.webp",
        "name": {"en": "National parcel map", "bg": "Национална карта на имотите"},
        "short": {"en": "National map", "bg": "Национална карта"},
        "text": {
            "en": [
                "Bulgaria's cadastre, farm blocks, aerial imagery and terrain come in different formats and projections. We joined them into one map of the whole country.",
                "Click a parcel to see its record, or colour the map by ownership or land use. The vector map is a single 2.6 GB file that the browser reads directly, so there is no tile server to run.",
            ],
            "bg": [
                "Кадастърът, физическите блокове, ортофотото и релефът на България идват в различни формати и проекции. Обединихме ги в една карта на цялата страна.",
                "Кликнете имот, за да видите записа му, или оцветете картата по собственост или начин на ползване. Векторната карта е един файл от 2,6 GB, който браузърът чете директно, без сървър за тайлове.",
            ],
        },
        "figure": {"en": "10.8M", "bg": "10,8 млн."},
        "figure_label": {"en": "farmland parcels with data", "bg": "земеделски имота с данни"},
        "record": {
            "en": "cadastre · as of 10.2026 · 28 oblasts",
            "bg": "кадастър · към 10.2026 · 28 области",
        },
        "links": [
            ({"en": "Open the map", "bg": "Отворете картата"}, {"en": "https://bulgaria.mapslab.io/", "bg": "https://bulgaria.mapslab.io/"}),
        ],
        "alt": {
            "en": "The national map over farmland: strip parcels coloured by ownership, a village and a wooded river valley",
            "bg": "Националната карта над земеделска земя: ивици имоти, оцветени по собственост, село и залесена речна долина",
        },
    },
    {
        "id": "lms",
        "mark": "lms-mark.svg",
        "strip": "strip-lms-{l}.webp",
        "img": "lms-{l}.webp",
        "name": {"en": "LMS.bg", "bg": "LMS.bg"},
        "short": {"en": "LMS.bg", "bg": "LMS.bg"},
        "text": {
            "en": [
                "Check the land before you buy it. Cadastre, protected zones, environmental procedures, auctions, rent and price sit in separate registers. LMS.bg puts them in one report about one parcel, each fact with its source and date.",
                "Two of its maps are open to everyone: the auctions of the private bailiffs and the environmental procedures.",
            ],
            "bg": [
                "Проверете имота, преди да го купите. Кадастър, защитени зони, процедури по ОВОС и ЕО, търгове, рента и цена стоят в отделни регистри. LMS.bg ги събира в една справка за имота, всеки факт с източник и дата.",
                "Две от картите са отворени за всички: търговете на частните съдебни изпълнители и процедурите по ОВОС и ЕО.",
            ],
        },
        "figure": {"en": "46,434", "bg": "46 434"},
        "figure_label": {
            "en": "environmental procedures you can search",
            "bg": "процедури по ОВОС и ЕО, в които можете да търсите",
        },
        "record": {
            "en": "МОСВ registers · moew.lms.bg · 31.12.2026",
            "bg": "регистри на МОСВ · moew.lms.bg · 31.12.2026",
        },
        "links": [
            ({"en": "Open LMS.bg", "bg": "Отворете LMS.bg"}, {"en": "https://lms.bg/en/", "bg": "https://lms.bg/"}),
            ({"en": "Map of auctions", "bg": "Карта на търговете"}, {"en": "https://bcpea.lms.bg/", "bg": "https://bcpea.lms.bg/"}),
            ({"en": "Map of procedures", "bg": "Карта на процедурите"}, {"en": "https://moew.lms.bg/", "bg": "https://moew.lms.bg/"}),
        ],
        "alt": {
            "en": "LMS.bg home page with a map of average farmland rent by region",
            "bg": "Началната страница на LMS.bg с карта на средната рента по райони",
        },
    },
    {
        "id": "agromonitor",
        "mark": "agro-mark.svg",
        "strip": "strip-agro.webp",
        "img": "agro-{l}.webp",
        "name": {"en": "AgroMonitor", "bg": "AgroMonitor"},
        "short": {"en": "AgroMonitor", "bg": "AgroMonitor"},
        "text": {
            "en": [
                "ДФЗ, Bulgaria's State Fund Agriculture, checks subsidised fields by satellite. Many farms learn about a problem when it is already a penalty.",
                "AgroMonitor looks at the same Sentinel images earlier. It shows which parcels may be flagged, why, and by when to act. Three of its checks are still being tested on real cases.",
            ],
            "bg": [
                "ДФЗ проверява със сателит парцелите, за които се получават субсидии. Много стопанства научават за проблем, когато той вече е санкция.",
                "AgroMonitor гледа същите снимки на Sentinel по-рано. Показва кои парцели може да получат флаг, защо и до кога да действате. Три от проверките още се изпитват върху истински случаи.",
            ],
        },
        "figure": {"en": "13", "bg": "13"},
        "figure_label": {
            "en": "conditions ДФЗ monitors by satellite",
            "bg": "условия, които ДФЗ следи със сателит",
        },
        "record": {
            "en": "agromonitor.bg · as of 12.2026",
            "bg": "agromonitor.bg · към 12.2026",
        },
        "links": [
            ({"en": "Open AgroMonitor", "bg": "Отворете AgroMonitor"}, {"en": "https://agromonitor.bg/en/", "bg": "https://agromonitor.bg/"}),
        ],
        "alt": {
            "en": "AgroMonitor home page: one field near Dobrich seen from Sentinel-2 over five years",
            "bg": "Началната страница на AgroMonitor: една нива край Добрич от Sentinel-2 за пет години",
        },
    },
    {
        "id": "razgrad",
        "mark": "drone-mark.svg",
        "strip": "strip-razgrad.webp",
        "img": "razgrad-{l}.webp",
        "name": {"en": "Razgrad landfill in 3D", "bg": "Депо Разград в 3D"},
        "short": {"en": "Razgrad in 3D", "bg": "Разград в 3D"},
        "text": {
            "en": [
                "We surveyed the regional landfill near Razgrad by drone and put the result in the browser, about 40 ha in all.",
                "Switch between photo, relief, contours and control points, or draw a line anywhere to get its height profile. Surveys like this one are the work of DroneKarta.",
            ],
            "bg": [
                "Заснехме с дрон регионалното депо край Разград, около 40 ха, и сложихме резултата в браузъра.",
                "Превключвайте между снимка, релеф, хоризонтали и контролни точки или начертайте линия където и да е, за да видите височинния ѝ профил. Такива заснемания правим с DroneKarta.",
            ],
        },
        "figure": {"en": "501", "bg": "501"},
        "figure_label": {"en": "photos and 11 control points", "bg": "снимки и 11 контролни точки"},
        "record": {
            "en": "drone survey · as of 25.11.2026",
            "bg": "заснемане с дрон · към 25.11.2026",
        },
        "links": [
            ({"en": "Open the 3D map", "bg": "Отворете 3D картата"}, {"en": "https://raz-depo.mapslab.io/razgrad-depo?lang=en", "bg": "https://raz-depo.mapslab.io/razgrad-depo?lang=bg"}),
            ({"en": "Open DroneKarta", "bg": "Отворете DroneKarta"}, {"en": "https://dronekarta.com/en/", "bg": "https://dronekarta.com/"}),
        ],
        "alt": {
            "en": "Drone photo of the landfill in the 3D web map, with its layers and height profile tool",
            "bg": "Снимка от дрон на депото в 3D уеб картата, със слоевете и инструмента за височинен профил",
        },
    },
    {
        "id": "urbancensus",
        "mark": "urban-mark.svg",
        "strip": "strip-urban.webp",
        "img": "urban-{l}.webp",
        "name": {"en": "UrbanCensus", "bg": "UrbanCensus"},
        "short": {"en": "UrbanCensus", "bg": "UrbanCensus"},
        "text": {
            "en": [
                "Census figures arrive once a decade, while cities change every month. UrbanCensus counts a city building by building: footprints, floors, dwellings and estimated residents, from imagery, the cadastre and census results.",
                "The numbers in the picture are invented, to show what a block profile looks like.",
            ],
            "bg": [
                "Данните от преброяването излизат веднъж на десет години, а градовете се променят всеки месец. UrbanCensus брои града сграда по сграда: застроена площ, етажи, жилища и оценка на жителите, от снимки, кадастър и резултати от преброяването.",
                "Числата на изображението са измислени и показват как изглежда профил на квартал.",
            ],
        },
        "figure": {"en": "In development", "bg": "В разработка"},
        "figure_label": {"en": "not on sale yet", "bg": "още не се продава"},
        "record": {
            "en": "urbancensus.com · as of 12.2026",
            "bg": "urbancensus.com · към 12.2026",
        },
        "links": [
            ({"en": "Open UrbanCensus", "bg": "Отворете UrbanCensus"}, {"en": "https://urbancensus.com/en/", "bg": "https://urbancensus.com/"}),
        ],
        "alt": {
            "en": "UrbanCensus home page with a drawn city block and an example profile with invented data",
            "bg": "Началната страница на UrbanCensus с нарисуван квартал и примерен профил с измислени данни",
        },
    },
    {
        "id": "coordinates",
        "mark": "maps-mark.svg",
        "strip": "strip-zones.svg",
        "img": "zones.svg",
        "name": {"en": "The 1970 coordinate system, recovered", "bg": "Координатна система 1970, възстановена"},
        "short": {"en": "1970 coordinates", "bg": "Координати 1970"},
        "text": {
            "en": [
                "Bulgaria's 1970 coordinate system has four zones, and its defining parameters were never published. That makes older data hard to place on a modern map.",
                "We recovered the conversion to and from BGS2005 out of the data itself and released it as an open Python library, with its accuracy and its limits written down.",
            ],
            "bg": [
                "Координатна система 1970 има четири зони, а параметрите ѝ никога не са публикувани. Затова по-старите данни трудно се наместват върху съвременна карта.",
                "Възстановихме преобразуването от и към БГС2005 от самите данни и го издадохме като отворена библиотека на Python, с описана точност и ограничения.",
            ],
        },
        "figure": {"en": "0.14–0.61 mm", "bg": "0,14–0,61 мм"},
        "figure_label": {
            "en": "median error against the cadastre agency's own tool",
            "bg": "медианна грешка спрямо инструмента на АГКК",
        },
        "record": {
            "en": "grid model, four zones · independent points · 09.2026",
            "bg": "модел с мрежа, четири зони · независими точки · 09.2026",
        },
        "links": [
            ({"en": "See the code", "bg": "Вижте кода"}, {"en": "https://github.com/tlubenov/bgs2005-to-bg1970-crs", "bg": "https://github.com/tlubenov/bgs2005-to-bg1970-crs"}),
        ],
        "alt": {
            "en": "Map of Bulgaria's four 1970-system zones, K3, K5, K7 and K9, with a grid of points",
            "bg": "Карта на четирите зони на система 1970 в България, К3, К5, К7 и К9, с мрежа от точки",
        },
    },
]

CODE = [
    (
        "bgs2005-to-bg1970-crs",
        {
            "en": "Python library and command line tool that converts coordinates between BGS2005 and the four zones of the 1970 system.",
            "bg": "Библиотека на Python и инструмент за командния ред, които преобразуват координати между БГС2005 и четирите зони на система 1970.",
        },
    ),
    (
        "urbancensus-editor",
        {
            "en": "Map editor for trees and green areas, built on OpenStreetMap's iD. Cadastre outlines stay locked, rules are checked while you draw, and points come in from BGS2005 files.",
            "bg": "Редактор на карти за дървета и зелени площи, изграден върху iD на OpenStreetMap. Контурите от кадастъра са заключени, правилата се проверяват, докато чертаете, а точки се внасят от файлове в БГС2005.",
        },
    ),
    (
        "bg-ekatte-lib",
        {
            "en": "Bulgaria's settlements with their EKATTE codes and map extents, as Parquet and Feather tables. Data from January 2023.",
            "bg": "Населените места в България с кодовете им по ЕКАТТЕ и обхвата им на картата, като таблици Parquet и Feather. Данни от януари 2023 г.",
        },
    ),
]
