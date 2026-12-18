# Content of the three landing pages (English and Arabic). Facts only from company_profile and the handbook's
# "Company claims" (owner-approved): prices = the calculator's price table, warranty and "since 1994" wordings exact.
LRI, PDI = '⁦', '⁩'
PH_EN = '+966 51 182 6313'
PH_AR = '<bdi dir="ltr">+966 51 182 6313</bdi>'
WA = 'https://wa.me/966511826313'
WARRANTY_EN = '5-year written workmanship warranty attested by the Chamber of Commerce, issued by the contracting company'
WARRANTY_AR = 'ضمان مكتوب على التنفيذ لمدة 5 سنوات، مصدّق من الغرفة التجارية، تصدره شركة المقاولات'

# SAR per m², supply and installation, villa facade, 30x60 cm, without VAT (company_profile.price_table, 4 Dec 2026)
MATRIX = [
    ('Riyadh white stone', 'حجر رياض أبيض', (230, 280), (350, 410), (485, 545), (530, 590)),
    ('Riyadh limestone, beige / yellow', 'حجر رياض بيج / أصفر', (290, 375), (410, 505), (545, 640), (590, 690)),
    ('Granite', 'الجرانيت', (265, 340), (385, 470), (520, 605), (570, 650)),
    ('Travertine marble', 'رخام ترافرتين', (505, 700), (630, 835), (760, 965), (810, 1015)),
    ('Large-format porcelain', 'بورسلان بمقاسات كبيرة', (265, 340), (385, 470), (520, 605), (570, 650)),
]
def rng(r, ar=False):
    s = f'{r[0]:,}–{r[1]:,}'
    return f'{LRI}{s}{PDI}' if ar else s

CASES = {  # case studies: (path, English title, English line, Arabic title, Arabic line)
    'rs': ('commercial-riyadh-stone-irqa-2025', 'Riyadh stone, Irqa', 'White and chiselled Riyadh stone on a commercial building. Completed 2025.',
           'حجر الرياض في عرقة', 'حجر الرياض الأبيض والمنحوت على مبنى تجاري. اكتمل 2025.'),
    'wh': ('commercial-white-riyadh-stone-irqa-2025', 'White Riyadh stone, Irqa', 'Up-Down brackets around a glass facade on a commercial building. Completed 2025.',
           'حجر الرياض الأبيض في عرقة', 'زوايا Up-Down حول واجهة زجاجية لمبنى تجاري. اكتمل 2025.'),
    'fin': ('tower-riyadh-limestone-fins-al-aqiq-2025', 'Stone fins, Al Aqiq', 'Yellow Riyadh limestone on steel C-Channels, a tower with tall vertical fins. Completed 2025.',
            'زعانف حجرية في العقيق', 'حجر الرياض الأصفر على مجاري C-Channel لبرج بزعانف رأسية. اكتمل 2025.'),
    'ct': ('tower-limestone-c-channel-al-aqiq-2025', 'Office tower, Al Aqiq', 'Riyadh limestone on steel C-Channels. Completed 2025.',
           'برج مكتبي في العقيق', 'حجر الرياض على مجاري C-Channel. اكتمل 2025.'),
    'a26': ('tower-limestone-al-aqiq-2026', 'Limestone tower, Al Aqiq', 'Limestone on Up-Down brackets. In progress, 2026.',
            'برج بالحجر الجيري في العقيق', 'حجر جيري على زوايا Up-Down. قيد التنفيذ، 2026.'),
    'trv': ('commercial-travertine-irqa-2025', 'Travertine, Irqa', 'Travertine marble on a commercial building. Completed 2025.',
            'الترافرتين في عرقة', 'رخام الترافرتين على مبنى تجاري. اكتمل 2025.'),
    'por': ('towers-porcelain-al-muhammadiyah-2026', 'Porcelain towers, Al Muhammadiyah', 'Porcelain on steel C-Channels on two towers; our scope was the installation. Completed 2026.',
            'أبراج البورسلان في المحمدية', 'بورسلان على مجاري C-Channel لبرجين، وكان نطاق عملنا التركيب. اكتمل 2026.'),
    'dir': ('villas-yellow-riyadh-stone-diriyah-2026', 'Three villas, Diriyah', 'Yellow Riyadh stone, smooth and chiselled, on Up-Down brackets and steel C-Channels; shop drawings, supply and installation. Completed 2026.',
            'ثلاث فلل في الدرعية', 'حجر الرياض الأصفر الناعم والمنحوت على زوايا Up-Down ومجاري C-Channel، مع المخططات التنفيذية والتوريد والتركيب. اكتمل 2026.'),
    'sah': ('commercial-porcelain-al-sahafa-2026', 'Commercial building, Al Sahafa', 'Beige porcelain on Up-Down brackets, including a curved wall; our scope is the installation. In progress, 2026.',
            'مبنى تجاري في الصحافة', 'بورسلان بيج على زوايا Up-Down مع جدار منحنٍ، ونطاق عملنا التركيب. قيد التنفيذ، 2026.'),
    'vil': ('villas-porcelain-al-nakheel-2026', 'Porcelain villas, Al Nakheel', 'Travertine-look porcelain on villa columns, frames and a cantilevered box. In progress, 2026.',
            'فلل البورسلان في النخيل', 'بورسلان بمظهر الترافرتين على أعمدة وإطارات وكتلة بارزة. قيد التنفيذ، 2026.'),
}

SYS = {  # 3D fixing-system cards (assets/sys3d.js), words as on the services pages
    'updown': ('/images/pages/services/method-updown.webp', 800, 800,
               ('Up-Down brackets', 'Up-Down angles locate in grooves cut into the top and bottom edges of each panel, so every panel is carried on its own, with no mortar behind the stone.'),
               ('زوايا Up-Down', 'لزاوية Up-Down لسان للأعلى ولسان للأسفل يدخلان في مجرى محفور في حافة اللوح، فيُحمل كل لوح وحده من الأعلى والأسفل دون خلطة أسمنتية خلف الحجر.')),
    'pen': ('/images/pages/services/method-pen.webp', 800, 800,
            ('PEN pins', 'Pins sit in holes drilled into the panel edges, hidden behind the stone face for a clean facade with no visible fixings.'),
            ('دبابيس PEN', 'دبابيس تدخل في ثقوب محفورة في حواف اللوح، وتختفي خلف وجه الحجر، فتظهر الواجهة نظيفة دون قطع ظاهرة.')),
    'cchannel': ('/images/pages/services/method-cchannel.webp', 800, 800,
                 ('Steel C-Channels', 'Vertical steel channels are fixed to the wall on brackets, and the panel brackets bolt to the channels. Used where the wall cannot take brackets directly, on tall storeys and large facades.'),
                 ('مجاري C-Channel', 'مجارٍ حديدية رأسية تُثبَّت على الجدار بالزوايا، وتُربط عليها زوايا الألواح. تُستخدم حين لا يتحمل الجدار الزوايا مباشرة، وفي الأدوار العالية والواجهات الكبيرة.')),
    'undercut': ('/images/pages/services/method-hilti.webp', 800, 601,
                 ('Undercut anchors', 'A stainless-steel anchor locks by its shape inside a hole drilled in the back of the panel, without going through it, and its hidden bracket hangs on a rail. No fixing shows on the face.'),
                 ('مراسي Undercut', 'مرساة من الستانلس ستيل تُقفل بشكلها داخل ثقب محفور في ظهر اللوح دون أن تخترقه، ويُعلَّق مشبكها المخفي على مجرى، فلا يظهر أي تثبيت على وجه الواجهة.')),
}
