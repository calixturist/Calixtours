#!/usr/bin/env python3
"""Genera las guías de destinos (ES/EN), el sitemap y comprueba los enlaces.

Uso:  python3 scripts/build_guides.py
Si el sitio pasa a un dominio propio, cambia BASE y vuelve a ejecutarlo.
"""
import html
import json
import pathlib

BASE = "https://calixturist.github.io/Calixtours/"
LASTMOD = "2026-12-15"
ROOT = pathlib.Path(__file__).resolve().parent.parent
WA = "19722777553"
EMAIL = "calixtours0@gmail.com"
GOOGLE_PROFILE = "https://share.google/CCoEgpGP8pJ16wPQy"

# Cada destino: slug ES, slug EN, imágenes [(archivo, ancho, alto, alt_es, alt_en)].
DESTINATIONS = [
    {
        "key": "coatepeque",
        "slug_es": "lago-de-coatepeque",
        "slug_en": "lake-coatepeque",
        "region": ("Occidente", "Western El Salvador"),
        "place_es": "Lago de Coatepeque",
        "place_en": "Lake Coatepeque",
        "dept": "Santa Ana",
        "images": [
            ("coatepeque-1.jpg", 1280, 960, "Las aguas turquesas del lago de Coatepeque", "Turquoise waters of Lake Coatepeque"),
            ("coatepeque-2.jpg", 1280, 960, "La caldera del lago de Coatepeque desde las alturas", "The Coatepeque caldera from above"),
            ("coatepeque-3.jpg", 1280, 960, "Un muelle en la orilla de Coatepeque", "A lakeside pier at Coatepeque"),
        ],
        "es": {
            "title": "Lago de Coatepeque: qué hacer y cómo visitarlo | Calixtours",
            "desc": "Guía del lago de Coatepeque, El Salvador: miradores, actividades en la orilla, mejor época y cómo combinarlo con el volcán de Santa Ana en un tour privado.",
            "h1": "Lago de Coatepeque",
            "lead": "Un lago de origen volcánico en el departamento de Santa Ana, rodeado por las paredes verdes de una antigua caldera. Es uno de los paisajes más fotografiados de El Salvador.",
            "sections": [
                ("Por qué visitarlo", [
                    "Coatepeque ocupa una caldera formada por grandes erupciones hace miles de años. Desde la carretera que baja hacia la orilla se abren miradores con vista a todo el lago y a la isla Teopán, en su interior.",
                    "Según la época y la luz, el agua cambia de azul profundo a tonos turquesa, algo que sorprende a quien llega por primera vez.",
                ]),
                ("Qué hacer en Coatepeque", [
                    "Detenerte en un mirador al llegar y ver la caldera completa.",
                    "Almorzar frente al agua en alguno de los restaurantes y hoteles de la orilla.",
                    "Pasear en lancha o en kayak con operadores locales, según disponibilidad.",
                    "Quedarte una noche para ver el atardecer y el amanecer sobre el lago.",
                ]),
                ("Consejos para tu visita", [
                    "La mayor parte de la orilla es de acceso privado: restaurantes, hoteles y casas. Conviene llegar con un plan de dónde comer o alojarte.",
                    "La época seca (aproximadamente de noviembre a abril) suele dar cielos más despejados para las fotos; en época lluviosa las tardes pueden traer tormentas.",
                    "Lleva protección solar y ropa cómoda; en los miradores la brisa puede ser fresca.",
                ]),
                ("Cómo combinarlo", [
                    "Coatepeque está muy cerca del Parque Nacional Los Volcanes. La combinación clásica es subir por la mañana al volcán de Santa Ana y bajar a descansar al lago por la tarde.",
                ]),
            ],
            "faq": [
                ("¿Se puede nadar en el lago de Coatepeque?", "Muchas personas se bañan desde muelles de hoteles y restaurantes. Consulta las condiciones del día y nada solo en zonas habilitadas."),
                ("¿Cuánto tiempo necesito?", "Medio día alcanza para miradores y almuerzo. Si quieres sumar el volcán de Santa Ana o descansar, considera un día completo o una noche."),
            ],
        },
        "en": {
            "title": "Lake Coatepeque, El Salvador: Things to Do & Tips | Calixtours",
            "desc": "Guide to Lake Coatepeque in El Salvador: viewpoints, lakeside activities, best time to go and how to pair it with Santa Ana Volcano on a private tour.",
            "h1": "Lake Coatepeque",
            "lead": "A volcanic crater lake in Santa Ana department, ringed by the green walls of an ancient caldera. It is one of the most photographed landscapes in El Salvador.",
            "sections": [
                ("Why go", [
                    "Coatepeque fills a caldera formed by massive eruptions thousands of years ago. The road down to the shore passes viewpoints overlooking the whole lake and Teopán Island at its center.",
                    "Depending on the season and the light, the water shifts from deep blue to turquoise, something that surprises most first-time visitors.",
                ]),
                ("Things to do at Lake Coatepeque", [
                    "Stop at a viewpoint on the way in to take in the whole caldera.",
                    "Have lunch on the water at one of the lakeside restaurants or hotels.",
                    "Go out by boat or kayak with local operators, subject to availability.",
                    "Stay overnight to see sunset and sunrise over the lake.",
                ]),
                ("Tips for your visit", [
                    "Most of the shoreline is privately accessed through restaurants, hotels and homes, so plan where you will eat or stay.",
                    "The dry season (roughly November to April) usually brings clearer skies for photos; in the rainy season afternoons can bring storms.",
                    "Bring sun protection and comfortable clothes; the breeze at the viewpoints can be cool.",
                ]),
                ("Pair it with", [
                    "Coatepeque sits right next to Los Volcanes National Park. The classic combination is a morning hike up Santa Ana Volcano followed by an afternoon at the lake.",
                ]),
            ],
            "faq": [
                ("Can you swim in Lake Coatepeque?", "Many visitors swim from hotel and restaurant piers. Check the day’s conditions and only swim in designated areas."),
                ("How much time do I need?", "Half a day covers the viewpoints and lunch. To add Santa Ana Volcano or simply relax, plan a full day or an overnight stay."),
            ],
        },
        "related": ["santa-ana", "centro"],
    },
    {
        "key": "santa-ana",
        "slug_es": "volcan-de-santa-ana",
        "slug_en": "santa-ana-volcano",
        "region": ("Occidente", "Western El Salvador"),
        "place_es": "Volcán de Santa Ana",
        "place_en": "Santa Ana Volcano",
        "dept": "Santa Ana",
        "images": [
            ("santa-ana-1.jpg", 1280, 960, "La laguna verde en el cráter del volcán de Santa Ana", "The green crater lagoon of Santa Ana Volcano"),
            ("santa-ana-2.jpg", 1280, 960, "Paredes del cráter del Ilamatepec", "Crater walls of Ilamatepec"),
            ("santa-ana-3.jpg", 1280, 960, "El volcán de Santa Ana entre árboles", "Santa Ana Volcano beyond the trees"),
        ],
        "es": {
            "title": "Volcán de Santa Ana (Ilamatepec): caminata, tour y consejos | Calixtours",
            "desc": "Guía para subir al volcán de Santa Ana, el más alto de El Salvador: cómo es la caminata, qué llevar, la laguna del cráter y cómo combinarlo con Coatepeque.",
            "h1": "Volcán de Santa Ana",
            "lead": "El Ilamatepec es el volcán más alto de El Salvador, con unos 2,380 metros sobre el nivel del mar. Desde el borde de su cráter se ve una laguna de color verde y, en días claros, buena parte del occidente del país.",
            "sections": [
                ("Por qué visitarlo", [
                    "El volcán forma parte del Parque Nacional Los Volcanes, junto con el Cerro Verde y el volcán de Izalco. La caminata termina en el borde del cráter, desde donde se observa la laguna y las fumarolas.",
                    "En el camino la vegetación cambia de bosque a terreno abierto de roca volcánica, y desde la cima se ve el lago de Coatepeque.",
                ]),
                ("Cómo es la caminata", [
                    "Es una subida de dificultad moderada, con tramos de pendiente y piedra suelta. Para la mayoría de las personas toma varias horas ida y vuelta.",
                    "El ingreso al sendero se hace con guías autorizados y en horarios que define el parque, normalmente por la mañana. Confirmamos el horario vigente al cotizar.",
                    "Las condiciones del volcán y del clima pueden cerrar el acceso; en ese caso proponemos otra actividad.",
                ]),
                ("Qué llevar", [
                    "Calzado con buen agarre y ropa en capas: en la cima puede hacer frío y viento.",
                    "Agua, algo de comida ligera, protección solar y gorra.",
                    "Efectivo para entradas y servicios locales, si no están incluidos en tu cotización.",
                ]),
                ("Cómo combinarlo", [
                    "Después de la caminata, el lago de Coatepeque queda muy cerca para almorzar y descansar. Es la ruta de occidente que más nos piden.",
                ]),
            ],
            "faq": [
                ("¿Necesito experiencia para subir?", "No hace falta experiencia técnica, pero sí una condición física básica. Si en tu grupo hay niños o personas mayores, cuéntanos para valorar la ruta."),
                ("¿Cuál es la mejor época?", "La época seca, aproximadamente de noviembre a abril, suele ofrecer más visibilidad. En época lluviosa conviene salir temprano."),
            ],
        },
        "en": {
            "title": "Santa Ana Volcano (Ilamatepec) Hike: Guide & Tips | Calixtours",
            "desc": "How to hike Santa Ana Volcano, the highest in El Salvador: what the trail is like, what to bring, the crater lagoon and pairing it with Lake Coatepeque.",
            "h1": "Santa Ana Volcano",
            "lead": "Ilamatepec is the highest volcano in El Salvador, at about 2,380 meters above sea level. From the crater rim you look down on a green lagoon and, on clear days, across much of the west of the country.",
            "sections": [
                ("Why go", [
                    "The volcano is part of Los Volcanes National Park, together with Cerro Verde and Izalco Volcano. The hike ends at the crater rim, overlooking the lagoon and its fumaroles.",
                    "Along the way the forest gives way to open volcanic rock, and from the top you can see Lake Coatepeque.",
                ]),
                ("What the hike is like", [
                    "It is a moderate climb with steep stretches and loose rock. Most people need several hours for the round trip.",
                    "Hikers enter the trail with authorized guides at times set by the park, usually in the morning. We confirm the current schedule when we quote.",
                    "Volcanic activity or weather can close access; if so, we suggest another activity.",
                ]),
                ("What to bring", [
                    "Shoes with good grip and layers: it can be cold and windy at the top.",
                    "Water, a light snack, sunscreen and a hat.",
                    "Cash for entrance fees and local services if they are not included in your quote.",
                ]),
                ("Pair it with", [
                    "After the hike, Lake Coatepeque is close by for lunch and a rest. It is the western route travelers ask us for most.",
                ]),
            ],
            "faq": [
                ("Do I need hiking experience?", "No technical experience is needed, but basic fitness is. If your group includes children or older travelers, let us know so we can assess the route."),
                ("When is the best time to go?", "The dry season, roughly November to April, usually offers the best visibility. In the rainy season, start early."),
            ],
        },
        "related": ["coatepeque", "tunco"],
    },
    {
        "key": "tunco",
        "slug_es": "playa-el-tunco",
        "slug_en": "el-tunco-beach",
        "region": ("Centro", "Central El Salvador"),
        "place_es": "El Tunco · Puerto de La Libertad",
        "place_en": "El Tunco · Puerto de La Libertad",
        "dept": "La Libertad",
        "images": [
            ("tunco-1.jpg", 1280, 951, "El sol se pone detrás de la roca de El Tunco", "Sunset behind the rock at El Tunco"),
            ("tunco-2.webp", 1226, 816, "La formación rocosa de playa El Tunco", "The rock formation at El Tunco Beach"),
            ("tunco-4.webp", 960, 720, "Mirador en la costa de La Libertad", "A lookout on the coast of La Libertad"),
        ],
        "es": {
            "title": "Playa El Tunco, El Salvador: surf, atardeceres y consejos | Calixtours",
            "desc": "Guía de playa El Tunco en La Libertad: surf, atardeceres frente a la roca, playas cercanas de la costa del bálsamo y cómo visitarla en un viaje privado.",
            "h1": "Playa El Tunco",
            "lead": "En la costa de La Libertad, El Tunco es una de las playas más conocidas de El Salvador por sus olas, su ambiente y la roca que le da nombre.",
            "sections": [
                ("Por qué visitarla", [
                    "La playa toma su nombre de una gran formación rocosa frente a la orilla: en El Salvador, «tunco» significa cerdo, y la roca recuerda su silueta.",
                    "Forma parte de la costa que se ha hecho famosa entre surfistas de todo el mundo, con olas para distintos niveles y atardeceres sobre el Pacífico.",
                ]),
                ("Qué hacer en El Tunco", [
                    "Tomar una clase de surf con escuelas locales o ver a los surfistas desde la orilla.",
                    "Esperar el atardecer frente a la roca, el momento más fotografiado del día.",
                    "Recorrer otras playas de la zona, como El Sunzal o El Zonte, y el malecón del Puerto de La Libertad.",
                    "Probar mariscos frescos en los restaurantes de la costa.",
                ]),
                ("Consejos para tu visita", [
                    "El oleaje y las corrientes pueden ser fuertes: báñate con precaución y sigue las indicaciones locales.",
                    "La arena es volcánica y oscura, y se calienta al mediodía: lleva sandalias.",
                    "Los fines de semana hay más ambiente y más gente; entre semana es más tranquilo.",
                ]),
                ("Cómo combinarlo", [
                    "El Tunco queda bien con una mañana en el Centro Histórico de San Salvador, o como cierre de playa después de una ruta por los volcanes de occidente.",
                ]),
            ],
            "faq": [
                ("¿El Tunco es para principiantes en surf?", "Hay escuelas que dan clases para principiantes. Ellas eligen el punto y la hora según el oleaje del día."),
                ("¿Se puede visitar en un día?", "Sí. Muchas personas llegan por la mañana y se quedan hasta el atardecer. También puedes pedir alojamiento cerca de la playa en tu cotización."),
            ],
        },
        "en": {
            "title": "El Tunco Beach, El Salvador: Surf, Sunsets & Tips | Calixtours",
            "desc": "Guide to El Tunco Beach in La Libertad: surfing, sunsets by the famous rock, nearby beaches and how to visit on a private trip in El Salvador.",
            "h1": "El Tunco Beach",
            "lead": "On the coast of La Libertad, El Tunco is one of El Salvador’s best-known beaches, loved for its waves, its laid-back vibe and the rock that gives it its name.",
            "sections": [
                ("Why go", [
                    "The beach is named after a large rock formation just offshore: in El Salvador, “tunco” means pig, and the rock resembles one.",
                    "It is part of a coastline that has become famous with surfers worldwide, with waves for different levels and sunsets over the Pacific.",
                ]),
                ("Things to do in El Tunco", [
                    "Take a surf lesson with a local school or watch the surfers from the shore.",
                    "Wait for sunset in front of the rock, the most photographed moment of the day.",
                    "Explore nearby beaches such as El Sunzal and El Zonte, and the Puerto de La Libertad boardwalk.",
                    "Try fresh seafood at the coastal restaurants.",
                ]),
                ("Tips for your visit", [
                    "Waves and currents can be strong: swim with care and follow local advice.",
                    "The sand is dark volcanic sand and gets hot at midday, so bring sandals.",
                    "Weekends are livelier and busier; weekdays are quieter.",
                ]),
                ("Pair it with", [
                    "El Tunco pairs well with a morning in San Salvador’s Historic Center, or as a beach finale after a route through the western volcanoes.",
                ]),
            ],
            "faq": [
                ("Is El Tunco good for beginner surfers?", "Local surf schools teach beginners. They choose the spot and time based on the day’s swell."),
                ("Can I visit in a day?", "Yes. Many visitors arrive in the morning and stay until sunset. You can also request a stay near the beach in your quote."),
            ],
        },
        "related": ["centro", "cuco"],
    },
    {
        "key": "cuco",
        "slug_es": "playa-el-cuco",
        "slug_en": "el-cuco-beach",
        "region": ("Oriente", "Eastern El Salvador"),
        "place_es": "Playa El Cuco",
        "place_en": "El Cuco Beach",
        "dept": "San Miguel",
        "images": [
            ("cuco-2.jpg", 1280, 960, "Palmeras y olas en playa El Cuco", "Palms and waves at El Cuco Beach"),
            ("cuco-1.jpg", 1280, 960, "Reflejos en la arena de El Cuco", "Reflections on the sand at El Cuco"),
            ("cuco-3.jpg", 1280, 960, "La playa de El Cuco a marea baja", "El Cuco Beach at low tide"),
        ],
        "es": {
            "title": "Playa El Cuco, San Miguel: guía para visitarla | Calixtours",
            "desc": "Playa El Cuco en el oriente de El Salvador: qué hacer, playas cercanas, consejos y cómo combinarla con el mirador de Conchagua en un viaje privado.",
            "h1": "Playa El Cuco",
            "lead": "Una playa amplia y tranquila del oriente salvadoreño, en el municipio de Chirilagua, departamento de San Miguel. Ideal para caminar, descansar y comer mariscos frente al Pacífico.",
            "sections": [
                ("Por qué visitarla", [
                    "El Cuco tiene una franja de arena larga y abierta, con palmeras y menos movimiento que las playas cercanas a la capital.",
                    "Es una buena base para conocer la costa oriental: cerca están playas como Las Flores, conocida por el surf, y los esteros de la zona.",
                ]),
                ("Qué hacer en El Cuco", [
                    "Caminar por la orilla a marea baja, cuando la playa se vuelve muy ancha.",
                    "Comer pescado y mariscos en los comedores y restaurantes de la playa.",
                    "Conocer playas cercanas del oriente si tienes más tiempo.",
                    "Quedarte en un hotel frente al mar y ver el atardecer sin prisa.",
                ]),
                ("Consejos para tu visita", [
                    "El oriente es caluroso todo el año: lleva agua, sombrero y protector solar.",
                    "Consulta el estado del mar antes de bañarte y evita nadar solo.",
                    "Si vienes desde San Salvador, el trayecto es largo: conviene dormir en la zona o combinarlo con otros lugares del oriente.",
                ]),
                ("Cómo combinarlo", [
                    "Nuestra ruta de oriente une El Cuco con Espíritu de la Montaña, en Conchagua: montaña y vista al golfo de Fonseca por la mañana, playa por la tarde.",
                ]),
            ],
            "faq": [
                ("¿Desde dónde salen los viajes a El Cuco?", "Solemos proponer salida desde San Miguel, pero puedes pedir recogida en tu hotel, alojamiento o aeropuerto."),
                ("¿Es buena para familias?", "Sí, por su amplitud y ambiente tranquilo. Aun así, vigila siempre a los niños en el agua."),
            ],
        },
        "en": {
            "title": "El Cuco Beach, El Salvador: Travel Guide | Calixtours",
            "desc": "El Cuco Beach in eastern El Salvador: things to do, nearby beaches, tips and how to pair it with the Conchagua viewpoint on a private trip.",
            "h1": "El Cuco Beach",
            "lead": "A wide, quiet beach in eastern El Salvador, in Chirilagua, San Miguel department. Perfect for long walks, rest and seafood by the Pacific.",
            "sections": [
                ("Why go", [
                    "El Cuco has a long, open stretch of sand lined with palms and is calmer than the beaches near the capital.",
                    "It is a good base for exploring the eastern coast, with nearby spots such as Las Flores, known for surfing, and the local estuaries.",
                ]),
                ("Things to do at El Cuco", [
                    "Walk along the shore at low tide, when the beach gets very wide.",
                    "Eat fresh fish and seafood at beachside restaurants.",
                    "Visit other eastern beaches if you have more time.",
                    "Stay at a beachfront hotel and enjoy an unhurried sunset.",
                ]),
                ("Tips for your visit", [
                    "The east is hot all year: bring water, a hat and sunscreen.",
                    "Check sea conditions before swimming and avoid swimming alone.",
                    "The drive from San Salvador is long, so plan to stay overnight or combine it with other eastern destinations.",
                ]),
                ("Pair it with", [
                    "Our eastern route combines El Cuco with Espíritu de la Montaña in Conchagua: mountain views over the Gulf of Fonseca in the morning, beach in the afternoon.",
                ]),
            ],
            "faq": [
                ("Where do trips to El Cuco start?", "We usually suggest leaving from San Miguel, but you can request pickup at your hotel, accommodation or the airport."),
                ("Is it good for families?", "Yes, thanks to its size and calm atmosphere. Still, always keep an eye on children in the water."),
            ],
        },
        "related": ["espiritu", "tunco"],
    },
    {
        "key": "espiritu",
        "slug_es": "espiritu-de-la-montana-conchagua",
        "slug_en": "espiritu-de-la-montana-conchagua",
        "region": ("Oriente", "Eastern El Salvador"),
        "place_es": "Espíritu de la Montaña",
        "place_en": "Espíritu de la Montaña – Mountain Viewpoint",
        "dept": "La Unión",
        "images": [
            ("espiritu-1.jpg", 1280, 509, "El golfo de Fonseca desde Conchagua", "The Gulf of Fonseca from Conchagua"),
            ("espiritu-2.webp", 960, 311, "La luz del atardecer sobre el golfo de Fonseca", "Sunset over the Gulf of Fonseca"),
            ("espiritu-3.webp", 640, 422, "El volcán de Conchagua desde la costa", "Conchagua Volcano from the coast"),
        ],
        "es": {
            "title": "Espíritu de la Montaña, Conchagua: mirador del golfo de Fonseca | Calixtours",
            "desc": "Visita Espíritu de la Montaña en el volcán de Conchagua, La Unión: vistas al golfo de Fonseca y sus islas, salidas al amanecer y ruta de oriente con El Cuco.",
            "h1": "Espíritu de la Montaña",
            "lead": "En las alturas del volcán de Conchagua, en La Unión, este mirador ofrece una de las vistas más amplias del oriente: el golfo de Fonseca, sus islas y, en días claros, las costas de los países vecinos.",
            "sections": [
                ("Por qué visitarlo", [
                    "El golfo de Fonseca lo comparten El Salvador, Honduras y Nicaragua. Desde Conchagua se ven islas como Meanguera y Conchagüita y el contorno de la costa.",
                    "Al amanecer, la luz sobre el golfo y las nubes bajas hacen que valga la pena madrugar.",
                ]),
                ("Qué hacer", [
                    "Subir temprano para ver la salida del sol sobre el golfo.",
                    "Fotografiar las islas y la bahía de La Unión desde los miradores.",
                    "Disfrutar del clima más fresco de la montaña antes de bajar a la costa.",
                ]),
                ("Consejos para tu visita", [
                    "El acceso es por camino de montaña: confirmamos el estado de la ruta y el tipo de vehículo antes de salir.",
                    "Lleva una chaqueta ligera para la madrugada y calzado cómodo.",
                    "La visibilidad depende del clima del día; la época seca suele ser más despejada.",
                ]),
                ("Cómo combinarlo", [
                    "Por la mañana en Conchagua y por la tarde en playa El Cuco: así es nuestra ruta de oriente, con salida sugerida desde San Miguel.",
                ]),
            ],
            "faq": [
                ("¿Hay salidas al amanecer?", "Sí, pregúntanos por ellas al cotizar. El horario depende de la fecha y del punto de recogida."),
                ("¿Es una caminata difícil?", "El objetivo principal es el mirador. Si quieres caminar más, dinos el nivel de tu grupo y lo valoramos."),
            ],
        },
        "en": {
            "title": "Espíritu de la Montaña, Conchagua: Gulf of Fonseca Viewpoint | Calixtours",
            "desc": "Visit Espíritu de la Montaña on Conchagua Volcano, La Unión: views over the Gulf of Fonseca and its islands, sunrise trips and an eastern route with El Cuco.",
            "h1": "Espíritu de la Montaña",
            "lead": "High on Conchagua Volcano in La Unión, this viewpoint offers one of the widest views in eastern El Salvador: the Gulf of Fonseca, its islands and, on clear days, the coasts of neighboring countries.",
            "sections": [
                ("Why go", [
                    "The Gulf of Fonseca is shared by El Salvador, Honduras and Nicaragua. From Conchagua you can see islands such as Meanguera and Conchagüita and the outline of the coast.",
                    "At sunrise, the light over the gulf and the low clouds make the early start worth it.",
                ]),
                ("Things to do", [
                    "Head up early to watch the sun rise over the gulf.",
                    "Photograph the islands and the bay of La Unión from the viewpoints.",
                    "Enjoy the cooler mountain air before heading down to the coast.",
                ]),
                ("Tips for your visit", [
                    "Access is by mountain road: we confirm road conditions and the right vehicle before leaving.",
                    "Bring a light jacket for the early morning and comfortable shoes.",
                    "Visibility depends on the weather; the dry season is usually clearer.",
                ]),
                ("Pair it with", [
                    "Morning in Conchagua, afternoon at El Cuco Beach: that is our eastern route, with a suggested departure from San Miguel.",
                ]),
            ],
            "faq": [
                ("Are there sunrise trips?", "Yes, ask about them when you request a quote. Timing depends on the date and your pickup point."),
                ("Is it a hard hike?", "The main goal is the viewpoint. If you want a longer walk, tell us your group’s level and we will look into it."),
            ],
        },
        "related": ["cuco", "coatepeque"],
    },
    {
        "key": "centro",
        "slug_es": "centro-historico-de-san-salvador",
        "slug_en": "san-salvador-historic-center",
        "region": ("Centro", "Central El Salvador"),
        "place_es": "Centro Histórico de San Salvador",
        "place_en": "San Salvador Historic Center",
        "dept": "San Salvador",
        "images": [
            ("centro-1.jpg", 1280, 789, "El Palacio Nacional en la plaza Gerardo Barrios", "National Palace on Gerardo Barrios Square"),
            ("centro-2.webp", 1200, 700, "El Centro Histórico de San Salvador al anochecer", "San Salvador’s Historic Center at dusk"),
            ("centro-3.webp", 500, 665, "La Catedral Metropolitana de San Salvador", "Metropolitan Cathedral of San Salvador"),
        ],
        "es": {
            "title": "Centro Histórico de San Salvador: qué ver en un recorrido | Calixtours",
            "desc": "Qué ver en el Centro Histórico de San Salvador: Catedral Metropolitana, Palacio Nacional, Teatro Nacional, iglesia El Rosario y plazas. Recorridos privados.",
            "h1": "Centro Histórico de San Salvador",
            "lead": "El corazón de la capital salvadoreña reúne en pocas cuadras sus edificios más emblemáticos, plazas renovadas y la historia del país.",
            "sections": [
                ("Qué ver", [
                    "Catedral Metropolitana: en su cripta descansan los restos de san Óscar Arnulfo Romero.",
                    "Palacio Nacional: el antiguo edificio de gobierno, frente a la plaza Gerardo Barrios.",
                    "Teatro Nacional: uno de los teatros más antiguos de Centroamérica, con un interior de estilo clásico.",
                    "Iglesia El Rosario: arquitectura moderna y vitrales que llenan su interior de color.",
                    "Plaza Libertad y Plaza Gerardo Barrios, puntos de encuentro de la vida del centro.",
                ]),
                ("Consejos para tu visita", [
                    "Ve de día y con calzado cómodo: el recorrido se hace a pie.",
                    "Algunos edificios tienen horarios de visita o cierran en actos oficiales; los confirmamos antes del recorrido.",
                    "Aprovecha para probar pupusas y comida típica en los alrededores.",
                ]),
                ("Cómo combinarlo", [
                    "Un recorrido por el centro ocupa una mañana y se combina bien con una tarde de playa en El Tunco o con la salida hacia los volcanes de occidente.",
                ]),
            ],
            "faq": [
                ("¿Cuánto tiempo necesito?", "Entre dos y cuatro horas, según cuántos edificios quieras visitar por dentro."),
                ("¿Pueden recogerme en el aeropuerto o en mi hotel?", "Sí. Indica el punto de recogida en el planificador y lo coordinamos contigo."),
            ],
        },
        "en": {
            "title": "San Salvador Historic Center: What to See | Calixtours",
            "desc": "What to see in San Salvador’s Historic Center: Metropolitan Cathedral, National Palace, National Theater, El Rosario Church and its squares. Private tours.",
            "h1": "San Salvador Historic Center",
            "lead": "The heart of El Salvador’s capital brings together its landmark buildings, renovated squares and the country’s history within a few blocks.",
            "sections": [
                ("What to see", [
                    "Metropolitan Cathedral: its crypt holds the tomb of Saint Óscar Arnulfo Romero.",
                    "National Palace: the former seat of government, facing Gerardo Barrios Square.",
                    "National Theater: one of the oldest theaters in Central America, with a classic interior.",
                    "El Rosario Church: modern architecture and stained glass that fills the interior with color.",
                    "Plaza Libertad and Gerardo Barrios Square, the meeting points of downtown life.",
                ]),
                ("Tips for your visit", [
                    "Go during the day and wear comfortable shoes: the tour is on foot.",
                    "Some buildings have set visiting hours or close for official events; we confirm before the tour.",
                    "Try pupusas and traditional food nearby.",
                ]),
                ("Pair it with", [
                    "A downtown tour takes a morning and pairs well with an afternoon at El Tunco Beach or a trip west to the volcanoes.",
                ]),
            ],
            "faq": [
                ("How much time do I need?", "Two to four hours, depending on how many buildings you want to visit inside."),
                ("Can you pick me up at the airport or my hotel?", "Yes. Enter your pickup point in the trip planner and we will coordinate with you."),
            ],
        },
        "related": ["tunco", "santa-ana"],
    },
]
from extra_content import NEW_DESTINATIONS, LANDINGS  # noqa: E402

DESTINATIONS += NEW_DESTINATIONS
BY_KEY = {d["key"]: d for d in DESTINATIONS}
DEFAULT_IMAGE = "coatepeque-1.jpg"
ANALYTICS_HOST = "https://calixtours-contador.khakiitem128.chatgpt.site"


def webp(name):
    """Versión WebP de una foto (las JPG quedan para og:image)."""
    return name.rsplit(".", 1)[0] + ".webp"


def csp(script_hashes=()):
    hashes = "".join(f" 'sha256-{h}'" for h in script_hashes)
    return ("default-src 'self'; script-src 'self'" + hashes + "; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data:; font-src 'self'; connect-src 'self' " + ANALYTICS_HOST + "; "
            "object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")

T = {
    "es": {
        "lang": "es", "locale": "es_SV", "home": "index.html", "hub_dir": "destinos",
        "hub_title": "Lugares turísticos de El Salvador: guía de destinos | Calixtours",
        "hub_desc": "Guía de lugares turísticos de El Salvador por región: lagos, volcanes, playas del Pacífico y el Centro Histórico de San Salvador. Ideas para tu viaje privado.",
        "hub_h1": "Lugares turísticos de <em>El Salvador</em>",
        "hub_lead": "El Salvador es el país más pequeño de Centroamérica, y eso es una ventaja: en pocos días puedes subir a un volcán, almorzar frente a un lago de cráter y ver el atardecer en una playa del Pacífico. Esta guía reúne los destinos que recorremos, ordenados por región.",
        "regions": [
            ("Occidente", "Volcanes, lagos y pueblos de montaña. Es la zona ideal para una primera visita."),
            ("Centro", "La capital, el lago de Ilopango, Suchitoto y las playas de La Libertad y La Paz, cerca del aeropuerto internacional."),
            ("Oriente", "Playas amplias y tranquilas, y vistas al golfo de Fonseca."),
        ],
        "skip": "Saltar al contenido", "nav_dest": "Destinos", "nav_routes": "Recorridos", "nav_faq": "Preguntas",
        "quote": "Cotizar viaje", "crumb_home": "Inicio", "crumb_hub": "Destinos",
        "photos": "Fotos", "faq": "Preguntas frecuentes", "related": "Otros destinos",
        "cta_title": "{}: cotiza tu viaje privado",
        "cta_text": "Te preparamos un viaje privado para hasta 6 personas, con recogida donde nos indiques. Cotización en USD, sin compromiso.",
        "cta_plan": "Planear mi viaje", "cta_wa": "Escribir por WhatsApp",
        "wa_text": "¡Hola, Calixtours! Quisiera cotizar un viaje privado a {}.",
        "read": "Leer guía", "region_label": "Región", "lang_name": "Español", "other": "en",
        "lang_switch_label": "Idioma", "lang_short": "ES",
        "routes_title": "Rutas sugeridas",
        "routes": [
            ("Occidente en un día", "Volcán de Santa Ana por la mañana y lago de Coatepeque por la tarde.", ["santa-ana", "coatepeque"]),
            ("Capital y playa", "Centro Histórico de San Salvador y atardecer en El Tunco.", ["centro", "tunco"]),
            ("Oriente", "Mirador de Conchagua al amanecer y descanso en playa El Cuco.", ["espiritu", "cuco"]),
        ],
        "disclaimer": "La información es orientativa. Horarios, accesos y condiciones pueden cambiar; los confirmamos al preparar tu cotización.",
        "footer": "Viajes privados por El Salvador.",
        "credits": "Fotografías de Wikimedia Commons; créditos y licencias en la página principal.",
        "param": "destino",
        "services_title": "Servicios para tu viaje",
        "nav_event": "Fútbol playa 2027",
        "related_dest": "Destinos cercanos",
    },
    "en": {
        "lang": "en", "locale": "en_US", "home": "en.html", "hub_dir": "en/destinations",
        "hub_title": "Best Places to Visit in El Salvador: Destination Guide | Calixtours",
        "hub_desc": "Guide to the best places to visit in El Salvador by region: crater lakes, volcanoes, Pacific beaches and San Salvador’s Historic Center. Ideas for your private trip.",
        "hub_h1": "Places to visit in <em>El Salvador</em>",
        "hub_lead": "El Salvador is the smallest country in Central America, and that works in your favor: in just a few days you can hike a volcano, have lunch by a crater lake and watch the sunset on a Pacific beach. This guide brings together the destinations we visit, by region.",
        "regions": [
            ("Western El Salvador", "Volcanoes, lakes and mountain towns. The ideal area for a first visit."),
            ("Central El Salvador", "The capital, Lake Ilopango, Suchitoto and the beaches of La Libertad and La Paz, close to the international airport."),
            ("Eastern El Salvador", "Wide, quiet beaches and views over the Gulf of Fonseca."),
        ],
        "skip": "Skip to content", "nav_dest": "Destinations", "nav_routes": "Routes", "nav_faq": "FAQ",
        "quote": "Get a quote", "crumb_home": "Home", "crumb_hub": "Destinations",
        "photos": "Photos", "faq": "Frequently asked questions", "related": "More destinations",
        "cta_title": "{}: get a private trip quote",
        "cta_text": "We plan private trips for up to 6 travelers, with pickup wherever you need. Quotes in USD, no commitment.",
        "cta_plan": "Plan my trip", "cta_wa": "Message us on WhatsApp",
        "wa_text": "Hi Calixtours! I'd like a quote for a private trip to {}.",
        "read": "Read guide", "region_label": "Region", "lang_name": "English", "other": "es",
        "lang_switch_label": "Language", "lang_short": "EN",
        "routes_title": "Suggested routes",
        "routes": [
            ("The west in one day", "Santa Ana Volcano in the morning and Lake Coatepeque in the afternoon.", ["santa-ana", "coatepeque"]),
            ("Capital and beach", "San Salvador’s Historic Center and sunset at El Tunco.", ["centro", "tunco"]),
            ("The east", "Sunrise at the Conchagua viewpoint and a rest at El Cuco Beach.", ["espiritu", "cuco"]),
        ],
        "disclaimer": "This information is a guide only. Schedules, access and conditions can change; we confirm them when preparing your quote.",
        "footer": "Private trips in El Salvador.",
        "credits": "Photos from Wikimedia Commons; credits and licenses on the home page.",
        "param": "place",
        "services_title": "Services for your trip",
        "nav_event": "Beach soccer 2027",
        "related_dest": "Nearby destinations",
    },
}
REGION_INDEX = {"Occidente": 0, "Centro": 1, "Oriente": 2}

e = html.escape


def page_path(lang, d=None):
    """Ruta relativa a la raíz del sitio."""
    t = T[lang]
    if d is None:
        return t["hub_dir"] + "/"
    return f'{t["hub_dir"]}/{d["slug_" + lang]}.html'


def url(path):
    return BASE + path


def rel(from_path, to_path):
    depth = from_path.count("/")
    return "../" * depth + to_path


def place_name(d, lang):
    return d["place_" + lang] if lang == "en" else d["place_es"]


def short_name(d, lang):
    return d[lang]["h1"]


def head(lang, path, title, desc, image, alt_path, jsonld):
    t = T[lang]
    up = rel(path, "")
    other = t["other"]
    es_path, en_path = (path, alt_path) if lang == "es" else (alt_path, path)
    return f"""<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <meta name="theme-color" content="#143f49" />
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}" />
    <link rel="canonical" href="{url(path)}" />
    <link rel="alternate" hreflang="es" href="{url(es_path)}" />
    <link rel="alternate" hreflang="en" href="{url(en_path)}" />
    <link rel="alternate" hreflang="x-default" href="{url(es_path)}" />
    <meta property="og:type" content="article" />
    <meta property="og:site_name" content="Calixtours" />
    <meta property="og:locale" content="{t['locale']}" />
    <meta property="og:title" content="{e(title)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:url" content="{url(path)}" />
    <meta property="og:image" content="{url('images/' + image)}" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="icon" href="{up}icon.svg" />
    <link rel="preload" href="{up}fonts/instrument-serif-normal.woff2" as="font" type="font/woff2" crossorigin />
    <meta http-equiv="Content-Security-Policy" content="{csp()}" />
    <link rel="stylesheet" href="{up}guia.css?v=2" />
    <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
  </head>
"""


def header(lang, path, alt_path):
    t = T[lang]
    up = rel(path, "")
    home = up + t["home"]
    hub = rel(path, page_path(lang))
    other = T[t["other"]]
    alt_href = rel(path, alt_path)
    return f"""  <body>
    <a class="skip" href="#contenido">{t['skip']}</a>
    <header class="site-header">
      <div class="wrap nav">
        <a class="brand" href="{home}">
          <svg class="mark" viewBox="0 0 54 44" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="sun"><path d="M15 20a12 12 0 0 1 24 0M27 1v3M17 4l1.5 2.6M10 11l2.5 1.5M37 4l-1.5 2.6M44 11l-2.5 1.5"/></g><path d="m2 30 14-12 10 8 9-11 17 14M9 32q8-4 18 0t18 0M15 38q5-2 12 0t12 0"/></svg>
          Calixtours
        </a>
        <nav class="nav-links" aria-label="{'Main' if lang == 'en' else 'Principal'}">
          <a href="{hub}">{t['nav_dest']}</a>
          <a href="{home}#recorridos">{t['nav_routes']}</a>
          <a href="{rel(path, landing_path(lang, LANDINGS[0]))}">{t['nav_event']}</a>
          <a href="{alt_href}" lang="{t['other']}" hreflang="{t['other']}">{other['lang_name']}</a>
        </nav>
        <a class="button small" href="{home}#planifica">{t['quote']}</a>
      </div>
    </header>
    <main id="contenido">
"""


def footer(lang, path):
    t = T[lang]
    up = rel(path, "")
    return f"""    </main>
    <footer>
      <div class="wrap footer-inner">
        <div><a class="footer-brand" href="{up}{t['home']}">Calixtours</a><p>{t['footer']}</p></div>
        <div class="footer-contact">
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener noreferrer">WhatsApp +1 972-277-7553</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
          <a href="{GOOGLE_PROFILE}" target="_blank" rel="noopener noreferrer">{'Google Maps · Déjanos una reseña' if lang == 'es' else 'Google Maps · Leave us a review'}</a>
        </div>
      </div>
      <div class="wrap footer-bottom"><span>© 2026 Calixtours</span><span>{t['credits']}</span></div>
    </footer>
    <script src="{up}analytics.js?v=guias1"></script>
  </body>
</html>
"""


def cta(lang, path, d):
    t = T[lang]
    up = rel(path, "")
    name = short_name(d, lang)
    plan = f'{up}{t["home"]}?{t["param"]}={d["key"]}#planifica'
    wa = f'https://wa.me/{WA}?text=' + html.escape(
        __import__("urllib.parse").parse.quote(t["wa_text"].format(name)))
    return f"""      <section class="cta wrap" aria-labelledby="cta-title">
        <h2 id="cta-title">{e(t['cta_title'].format(name))}</h2>
        <p>{t['cta_text']}</p>
        <div class="actions">
          <a class="button gold" href="{plan}">{t['cta_plan']}</a>
          <a class="button outline" href="{wa}" target="_blank" rel="noopener noreferrer">{t['cta_wa']}</a>
        </div>
      </section>
"""


def card(lang, path, d):
    t = T[lang]
    href = rel(path, page_path(lang, d))
    if d["images"]:
        img = d["images"][0]
        thumb = img[0].rsplit(".", 1)[0] + ".webp"
        alt = img[3] if lang == "es" else img[4]
        visual = f'<img src="{rel(path, "images/thumbs/" + thumb)}" alt="{e(alt)}" loading="lazy" width="400" height="300" />'
    else:
        visual = f'<span class="card-ph" aria-hidden="true">{e(short_name(d, lang))}</span>'
    return f"""          <article class="card">
            <a href="{href}">
              {visual}
              <span class="card-region">{e(d['region'][0 if lang == 'es' else 1])} · {e(d['dept'])}</span>
              <h3>{e(short_name(d, lang))}</h3>
              <p>{e(d[lang]['lead'])}</p>
              <span class="text-link">{t['read']} →</span>
            </a>
          </article>
"""


def breadcrumb_ld(lang, items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)}
            for i, (n, p) in enumerate(items)
        ],
    }


def destination_page(lang, d):
    t = T[lang]
    c = d[lang]
    path = page_path(lang, d)
    alt_path = page_path(t["other"], d)
    hub = page_path(lang)
    hero = d["images"][0] if d["images"] else None
    alt = lambda img: img[3] if lang == "es" else img[4]
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TouristAttraction",
                "name": c["h1"],
                "description": c["desc"],
                "url": url(path),
                "image": [url("images/" + webp(i[0])) for i in d["images"]] or None,
                "address": {"@type": "PostalAddress", "addressRegion": d["dept"], "addressCountry": "SV"},
            },
            breadcrumb_ld(lang, [(t["crumb_home"], t["home"] if lang == "en" else ""), (t["crumb_hub"], hub), (c["h1"], path)]),
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in c["faq"]
                ],
            },
        ],
    }
    if not d["images"]:
        del jsonld["@graph"][0]["image"]
    out = [head(lang, path, c["title"], c["desc"], hero[0] if hero else DEFAULT_IMAGE, alt_path, jsonld), header(lang, path, alt_path)]
    hero_img = (f'<img src="{rel(path, "images/" + webp(hero[0]))}" width="{hero[1]}" height="{hero[2]}" alt="{e(alt(hero))}" fetchpriority="high" />'
                if hero else "")
    out.append(f"""      <section class="page-hero{'' if hero else ' plain'}">
        {hero_img}
        <div class="wrap page-hero-content">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{rel(path, t['home'])}">{t['crumb_home']}</a> / <a href="{rel(path, hub)}">{t['crumb_hub']}</a> / <span aria-current="page">{e(c['h1'])}</span></nav>
          <p class="eyebrow">{e(d['region'][0 if lang == 'es' else 1])} · {e(d['dept'])}, El Salvador</p>
          <h1>{e(c['h1'])}</h1>
          <p class="lead">{e(c['lead'])}</p>
        </div>
      </section>
      <article class="wrap guide">
""")
    for title, paras in c["sections"]:
        out.append(f"        <section>\n          <h2>{e(title)}</h2>\n")
        if len(paras) > 2:
            out.append("          <ul>\n" + "".join(f"            <li>{e(p)}</li>\n" for p in paras) + "          </ul>\n")
        else:
            out.append("".join(f"          <p>{e(p)}</p>\n" for p in paras))
        out.append("        </section>\n")
    if d["images"]:
        out.append(f'        <section>\n          <h2>{t["photos"]}</h2>\n          <div class="photos">\n')
        for img in d["images"]:
            full = rel(path, "images/" + webp(img[0]))
            thumb = rel(path, "images/thumbs/" + webp(img[0]))
            out.append(f'            <figure><a href="{full}"><img src="{thumb}" width="{img[1]}" height="{img[2]}" alt="{e(alt(img))}" loading="lazy" decoding="async" /></a><figcaption>{e(alt(img))}</figcaption></figure>\n')
        out.append("          </div>\n        </section>\n")
    out.append(f'        <section class="faq">\n          <h2>{t["faq"]}</h2>\n')
    for q, a in c["faq"]:
        out.append(f"          <details><summary>{e(q)}</summary><p>{e(a)}</p></details>\n")
    out.append(f'        </section>\n        <p class="note">{t["disclaimer"]}</p>\n      </article>\n')
    out.append(cta(lang, path, d))
    out.append(f'      <section class="wrap related" aria-labelledby="related-title">\n        <h2 id="related-title">{t["related"]}</h2>\n        <div class="cards">\n')
    for k in d["related"]:
        out.append(card(lang, path, BY_KEY[k]))
    out.append("        </div>\n      </section>\n")
    out.append(footer(lang, path))
    return path, "".join(out)


def landing_path(lang, l):
    return l["path_" + lang]


def landing_page(lang, l):
    t = T[lang]
    c = l[lang]
    path = landing_path(lang, l)
    alt_path = landing_path(t["other"], l)
    up = rel(path, "")
    plain_h1 = c["h1"].replace("<em>", "").replace("</em>", "")
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": plain_h1,
                "description": c["desc"],
                "url": url(path),
                "provider": {"@id": BASE + "#calixtours"},
                "areaServed": {"@type": "Country", "name": "El Salvador"},
            },
            breadcrumb_ld(lang, [(t["crumb_home"], t["home"] if lang == "en" else ""), (plain_h1, path)]),
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in c["faq"]
                ],
            },
        ],
    }
    out = [head(lang, path, c["title"], c["desc"], DEFAULT_IMAGE, alt_path, jsonld), header(lang, path, alt_path)]
    out.append(f"""      <section class="page-hero plain">
        <div class="wrap page-hero-content">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}{t['home']}">{t['crumb_home']}</a> / <span aria-current="page">{e(plain_h1)}</span></nav>
          <p class="eyebrow">{e(c['eyebrow'])}</p>
          <h1>{c['h1']}</h1>
          <p class="lead">{e(c['lead'])}</p>
        </div>
      </section>
      <article class="wrap guide">
""")
    for title, paras in c["sections"]:
        out.append(f"        <section>\n          <h2>{e(title)}</h2>\n")
        if len(paras) > 2:
            out.append("          <ul>\n" + "".join(f"            <li>{e(x)}</li>\n" for x in paras) + "          </ul>\n")
        else:
            out.append("".join(f"          <p>{e(x)}</p>\n" for x in paras))
        out.append("        </section>\n")
    out.append(f'        <section class="faq">\n          <h2>{t["faq"]}</h2>\n')
    for q, a in c["faq"]:
        out.append(f"          <details><summary>{e(q)}</summary><p>{e(a)}</p></details>\n")
    out.append("        </section>\n")
    if c["legal"]:
        out.append(f'        <p class="legal-note">{e(c["legal"])}</p>\n')
    out.append("      </article>\n")
    import urllib.parse
    wa = f"https://wa.me/{WA}?text=" + urllib.parse.quote(c["wa_text"])
    plan = f'{up}{t["home"]}?{t["param"]}={l["key"]}#planifica'
    out.append(f"""      <section class="cta wrap" aria-labelledby="cta-title">
        <h2 id="cta-title">{e(c['cta_title'])}</h2>
        <p>{t['cta_text']}</p>
        <div class="actions">
          <a class="button gold" href="{e(wa)}" target="_blank" rel="noopener noreferrer">{t['cta_wa']}</a>
          <a class="button outline" href="{plan}">{t['cta_plan']}</a>
        </div>
      </section>
""")
    out.append(f'      <section class="wrap related" aria-labelledby="related-title">\n        <h2 id="related-title">{t["related_dest"]}</h2>\n        <div class="cards">\n')
    for k in l["links"]:
        out.append(card(lang, path, BY_KEY[k]))
    out.append("        </div>\n      </section>\n")
    out.append(footer(lang, path))
    return path, "".join(out)


def hub_page(lang):
    t = T[lang]
    path = page_path(lang)
    alt_path = page_path(t["other"])
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "ItemList",
                "name": html.unescape(t["hub_h1"].replace("<em>", "").replace("</em>", "")),
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "url": url(page_path(lang, d)), "name": d[lang]["h1"]}
                    for i, d in enumerate(DESTINATIONS)
                ],
            },
            breadcrumb_ld(lang, [(t["crumb_home"], t["home"] if lang == "en" else ""), (t["crumb_hub"], path)]),
        ],
    }
    out = [head(lang, path, t["hub_title"], t["hub_desc"], "coatepeque-2.jpg", alt_path, jsonld), header(lang, path, alt_path)]
    out.append(f"""      <section class="page-hero">
        <img src="{rel(path, 'images/coatepeque-2.webp')}" width="1280" height="960" alt="{'La caldera del lago de Coatepeque desde las alturas' if lang == 'es' else 'The Coatepeque caldera from above'}" fetchpriority="high" />
        <div class="wrap page-hero-content">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{rel(path, t['home'])}">{t['crumb_home']}</a> / <span aria-current="page">{t['crumb_hub']}</span></nav>
          <p class="eyebrow">{'Guía de viaje' if lang == 'es' else 'Travel guide'}</p>
          <h1>{t['hub_h1']}</h1>
          <p class="lead">{t['hub_lead']}</p>
        </div>
      </section>
""")
    for i, (region, blurb) in enumerate(t["regions"]):
        ds = [d for d in DESTINATIONS if REGION_INDEX[d["region"][0]] == i]
        out.append(f'      <section class="wrap region">\n        <h2>{e(region)}</h2>\n        <p>{e(blurb)}</p>\n        <div class="cards">\n')
        for d in ds:
            out.append(card(lang, path, d))
        out.append("        </div>\n      </section>\n")
    out.append(f'      <section class="wrap region">\n        <h2>{t["routes_title"]}</h2>\n        <ul class="route-list">\n')
    for name, text, keys in t["routes"]:
        links = " + ".join(f'<a href="{rel(path, page_path(lang, BY_KEY[k]))}">{e(BY_KEY[k][lang]["h1"])}</a>' for k in keys)
        out.append(f"          <li><strong>{e(name)}.</strong> {e(text)} <span>{links}</span></li>\n")
    out.append(f'        </ul>\n        <p class="note">{t["disclaimer"]}</p>\n      </section>\n')
    out.append(f'      <section class="wrap region">\n        <h2>{t["services_title"]}</h2>\n        <ul class="route-list">\n')
    for l in LANDINGS:
        c = l[lang]
        out.append(f'          <li><a href="{rel(path, landing_path(lang, l))}">{e(c["h1"].replace("<em>", "").replace("</em>", ""))}</a><span>{e(c["desc"])}</span></li>\n')
    out.append("        </ul>\n      </section>\n")
    out.append(f"""      <section class="cta wrap">
        <h2>{'¿Listo para tu viaje?' if lang == 'es' else 'Ready for your trip?'}</h2>
        <p>{t['cta_text']}</p>
        <div class="actions"><a class="button gold" href="{rel(path, t['home'])}#planifica">{t['cta_plan']}</a></div>
      </section>
""")
    out.append(footer(lang, path))
    return path + "index.html", "".join(out)


def sitemap(pages):
    rows = []
    for es_path, en_path, prio in pages:
        for p in (es_path, en_path):
            rows.append(f"""  <url>
    <loc>{url(p)}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <xhtml:link rel="alternate" hreflang="es" href="{url(es_path)}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{url(en_path)}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{url(es_path)}"/>
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def update_home_csp():
    """Añade o actualiza la CSP de index.html y en.html con el hash de su script en línea."""
    import base64
    import hashlib
    import re
    for name in ("index.html", "en.html"):
        f = ROOT / name
        s = f.read_text(encoding="utf-8")
        hashes = [base64.b64encode(hashlib.sha256(m.encode("utf-8")).digest()).decode()
                  for m in re.findall(r"<script>(.*?)</script>", s, flags=re.S)]
        tag = f'<meta http-equiv="Content-Security-Policy" content="{csp(hashes)}" />'
        if 'http-equiv="Content-Security-Policy"' in s:
            s = re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*" />', tag, s)
        else:
            s = s.replace('<meta name="viewport"', tag + '\n    <meta name="viewport"', 1)
        f.write_text(s, encoding="utf-8")


def main():
    update_home_csp()
    written = []
    for lang in ("es", "en"):
        p, body = hub_page(lang)
        written.append(p)
        (ROOT / p).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / p).write_text(body, encoding="utf-8")
        for d in DESTINATIONS:
            p, body = destination_page(lang, d)
            written.append(p)
            (ROOT / p).write_text(body, encoding="utf-8")
        for l in LANDINGS:
            p, body = landing_page(lang, l)
            written.append(p)
            (ROOT / p).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / p).write_text(body, encoding="utf-8")
    pages = [("", "en.html", None), (page_path("es"), page_path("en"), None)]
    pages += [(page_path("es", d), page_path("en", d), None) for d in DESTINATIONS]
    pages += [(landing_path("es", l), landing_path("en", l), None) for l in LANDINGS]
    (ROOT / "sitemap.xml").write_text(sitemap(pages), encoding="utf-8")
    written.append("sitemap.xml")

    # Comprobación de enlaces y recursos locales.
    import re
    missing = []
    for p in written:
        if not p.endswith(".html"):
            continue
        text = (ROOT / p).read_text(encoding="utf-8")
        for ref in re.findall(r'(?:href|src)="([^"#?]+)', text):
            if ref.startswith(("http", "mailto:")):
                continue
            target = (ROOT / p).parent / ref
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                missing.append((p, ref))
    print("\n".join(written))
    if missing:
        raise SystemExit(f"Enlaces rotos: {missing}")
    print("OK: sin enlaces rotos")


if __name__ == "__main__":
    main()
