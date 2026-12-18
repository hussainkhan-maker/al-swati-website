from landing_content import *
import build_landing as B

IMG = {
    'rs04': ('/images/pages/cases/commercial-riyadh-stone-irqa-2025/mechanical-stone-cladding-irqa-riyadh-04.jpg', 1195, 1600,
             'White Riyadh stone fins between windows and a black screen on the Irqa building', 'زعانف من حجر الرياض الأبيض بين النوافذ والشاشة السوداء في مبنى عرقة'),
    'wh03': ('/images/pages/cases/commercial-white-riyadh-stone-irqa-2025/mechanical-stone-cladding-irqa-riyadh-03.jpg', 1195, 1600,
             'White Riyadh stone feature panel with two vertical grooves between glass curtain walls, Irqa', 'لوحة مميزة من حجر الرياض الأبيض بخطين رأسيين بين الواجهات الزجاجية في عرقة'),
    'fin01': ('/images/pages/cases/tower-riyadh-limestone-fins-al-aqiq-2025/mechanical-stone-cladding-al-aqiq-riyadh-01.jpg', 1195, 1600,
              'Riyadh limestone tower in Al Aqiq with tall vertical fins above the entrance', 'برج بحجر الرياض في حي العقيق بزعانف رأسية مرتفعة فوق المدخل'),
    'vil02': ('/images/pages/cases/villas-porcelain-al-nakheel-2026/mechanical-porcelain-cladding-al-nakheel-riyadh-02.jpg', 1195, 1600,
              'Villa in Al Nakheel with porcelain-clad columns, frames and a cantilevered box', 'فيلا في حي النخيل بأعمدة وإطارات وكتلة بارزة مركّب عليها البورسلان'),
    'por04': ('/images/pages/cases/towers-porcelain-al-muhammadiyah-2026/mechanical-porcelain-cladding-al-muhammadiyah-riyadh-04.jpg', 1195, 1600,
              'Raised box with wood-look porcelain above dark steel columns', 'صندوق مرتفع ببورسلان بمظهر الخشب فوق أعمدة حديدية داكنة'),
}
def H(key, lang):  # hero tuple for B.hero
    s, w, h, en, ar = IMG[key]; return s, (ar if lang == 'ar' else en), w, h

# ======================================================================================================
# 1. Price per m² (upgrades the existing price pages, same addresses)
# ======================================================================================================
PRICE_EN = dict(
    path='/blog/mechanical-stone-installation-price-riyadh-guide/',
    title='Stone Cladding Cost in Riyadh per m² (2026) | AL-Swati',
    desc='Stone cladding cost in Riyadh, 2026: from SAR 230–280 per m² supplied and installed, without VAT. Prices by stone and fixing system, and a cost calculator.',
    crumb='Stone Cladding Cost in Riyadh', crumbs=[], service='Stone cladding supply and installation in Riyadh', service_type='Stone facade cladding with mechanical fixing',
    hero_alt=IMG['rs04'][3],
    faq=[
        ('How much is stone cladding per m² with installation in Riyadh?',
         'From SAR 230–280 per m² for Riyadh white stone up to SAR 505–700 for travertine marble, supplied and installed on Up-Down brackets for a villa facade with 30 × 60 cm panels, without 15% VAT. The stone, the fixing system, the panel size and the height of the building decide the final price.'),
        ('Does the price include the stone, or installation only?',
         'Every price in our table is supply and installation together: the stone, its installation, the fixing angles and accessories, the scaffolding and the site supervisor. Check this line in any offer you compare: an installation-only offer looks cheaper without being cheaper.'),
        ('Do you publish an installation-only (labour) price?',
         'No. All our stone prices are for supply and installation together. The only item priced as installation only is the steel frame behind the stone: SAR 125 per m² installation only, or SAR 250 per m² supplied and installed, without VAT.'),
        ('Why does C-Channel cost more than Up-Down?',
         'Up-Down angles are fixed straight to a sound wall. C-Channel adds vertical steel channels on wall brackets, with the panel brackets bolted to them, so it takes more steel, more anchors and more time. For Riyadh white stone that is SAR 350–410 per m² instead of SAR 230–280.'),
        ('What does a 300 m² villa facade cost?',
         'In Riyadh white stone on Up-Down brackets: SAR 69,000 to 84,000 without VAT. If the project has no approved shop drawings yet, drawings with calculation and approval are 5% of the estimate, at least SAR 6,000. Work out your own facade in the calculator on this page.'),
        ('Do you offer a free site visit and a written quote?',
         'Yes. We visit the site free of charge, measure the facade, suggest the stone and the fixing system, and send a detailed written quote. Send your details on WhatsApp or through the <a href="/contact/#contact-form">contact form</a>.'),
    ],
)
PRICE_AR = dict(
    path='/ar/blog/stone-installation-price-riyadh/',
    title='سعر متر تركيب الحجر في الرياض 2026 | شركة السواتي للمقاولات',
    desc='سعر متر تركيب الحجر في الرياض 2026 من 230–280 ريالاً توريداً وتركيباً على زوايا Up-Down بدون الضريبة. جدول الأسعار حسب الحجر ونظام التثبيت، وحاسبة تكلفة فورية.',
    crumb='سعر متر تركيب الحجر في الرياض', crumbs=[], service='توريد وتركيب الحجر في الرياض', service_type='تركيب واجهات الحجر بالتثبيت الميكانيكي',
    hero_alt=IMG['rs04'][4],
    faq=[
        ('كم سعر متر الحجر مع التركيب في الرياض؟',
         'من 230–280 ريالاً للمتر المربع لحجر الرياض الأبيض إلى 505–700 ريالاً لرخام الترافرتين، توريداً وتركيباً على زوايا Up-Down لواجهة فيلا بألواح 30 × 60 سم، بدون ضريبة القيمة المضافة 15%. ويحدد السعر النهائي نوع الحجر ونظام التثبيت ومقاس الألواح وارتفاع المبنى.'),
        ('هل السعر يشمل توريد الحجر أم التركيب فقط؟',
         'كل الأسعار في جدولنا توريد وتركيب معاً: الحجر وتركيبه وزوايا وإكسسوارات التثبيت والسقالات ومشرف الموقع. تأكد من هذا البند في أي عرض تقارنه، لأن عرض التركيب فقط يبدو أرخص دون أن يكون كذلك.'),
        ('هل تنشرون سعر المصنعية فقط؟',
         'لا. أسعار الحجر عندنا كلها للتوريد والتركيب معاً. والبند الوحيد المسعَّر تركيباً فقط هو الهيكل الحديدي خلف الحجر: 125 ريالاً للمتر المربع تركيباً فقط، و250 ريالاً توريداً وتركيباً، بدون الضريبة.'),
        ('لماذا يكون C-Channel أغلى من Up-Down؟',
         'زوايا Up-Down تُثبَّت مباشرة على جدار سليم. أما C-Channel فيضيف مجاري حديد رأسية على زوايا جدارية تُربط عليها زوايا الألواح، فيحتاج حديداً وانكرات ووقتاً أكثر. لحجر الرياض الأبيض يصبح السعر 350–410 ريالاً للمتر بدلاً من 230–280.'),
        ('كم تكلفة واجهة فيلا مساحتها 300 متر مربع؟',
         'بحجر الرياض الأبيض على زوايا Up-Down: من 69,000 إلى 84,000 ريال بدون الضريبة. وإذا لم تكن لدى المشروع مخططات تنفيذية معتمدة، فالمخططات مع الحسابات والاعتماد 5% من التقدير وبحد أدنى 6,000 ريال. احسب واجهتك في الحاسبة أعلى هذه الصفحة.'),
        ('هل تقدمون زيارة موقع وعرض سعر مجاني؟',
         'نعم. نزور الموقع مجاناً ونقيس الواجهة ونقترح الحجر ونظام التثبيت، ثم نرسل عرض سعر مكتوباً مفصلاً. أرسل تفاصيلك على واتساب أو عبر <a href="/ar/contact/#contact-form">نموذج التواصل</a>.'),
    ],
)

def price_main(lang):
    ar = lang == 'ar'; P = PRICE_AR if ar else PRICE_EN; pre = '/ar' if ar else ''
    img, alt, w, h = H('rs04', lang)
    hero = B.hero('الأسعار · التثبيت الميكانيكي · الرياض' if ar else 'Prices · Mechanical Fixing · Riyadh',
                  'سعر متر تركيب الحجر في الرياض 2026' if ar else 'Stone Cladding Cost in Riyadh per m² (2026)',
                  ('سعر متر تركيب الحجر في الرياض يبدأ من 230–280 ريالاً لحجر الرياض الأبيض، توريداً وتركيباً على زوايا Up-Down لواجهة فيلا وبدون ضريبة القيمة المضافة. ويحدد السعر النهائي نوع الحجر ونظام التثبيت ومقاس الألواح وارتفاع المبنى.' if ar else
                   'Stone cladding in Riyadh costs from SAR 230–280 per m² for Riyadh white stone, supplied and installed on Up-Down brackets for a villa facade, without VAT. The stone, the fixing system, the panel size and the height of the building decide the final price.'),
                  img, alt, w, h,
                  [B.btn('btn-gold', '#estimator', 'احسب تكلفة واجهتك' if ar else 'Calculate your facade'),
                   B.btn('btn-line', WA, 'واتساب' if ar else 'WhatsApp', ext=True, arrow=False), B.call_btn(lang)])
    est = B.est_section(lang)
    side_ar = ('<div class="est-side"><h3>ما الذي يغيّر السعر أيضاً</h3><table class="est-table"><tbody>'
               f'<tr><th scope="row">برج تجاري</th><td>زيادة {LRI}20–25{PDI} ريالاً للمتر المربع لسقالات السلامة</td></tr>'
               '<tr><th scope="row">عمارة سكنية أو تجارية</th><td>نفس أسعار واجهة الفيلا</td></tr>'
               '<tr><th scope="row">الألواح الأكبر</th><td>40 × 80 و60 × 120 سم أعلى قليلاً للمتر، والحاسبة تحسب الفرق</td></tr>'
               '<tr><th scope="row">المخططات التنفيذية والمهندس</th><td>عند الحاجة: 5% من التقدير، وبحد أدنى 6,000 ريال</td></tr>'
               '<tr><th scope="row">ضريبة القيمة المضافة</th><td>غير مشمولة: تضاف 15%</td></tr></tbody></table>'
               '<h3>هيكل الحديد خلف الحجر</h3><table class="est-table"><tbody>'
               '<tr><th scope="row">توريد وتركيب</th><td>250 ريالاً للمتر المربع</td></tr>'
               '<tr><th scope="row">تركيب فقط، والحديد من العميل</th><td>125 ريالاً للمتر المربع</td></tr></tbody></table>'
               '<p>يلزم الهيكل فقط إذا كان الحجر بارزاً كثيراً عن الجدار أو كان الجدار لا يتحمل التثبيت، وأغلب الفلل لا تحتاجه. ونؤكد ذلك عند زيارة الموقع.</p></div>')
    side_en = ('<div class="est-side"><h3>What else changes the price</h3><table class="est-table"><tbody>'
               '<tr><th scope="row">Commercial tower</th><td>+SAR 20–25 per m² for safety scaffolding</td></tr>'
               '<tr><th scope="row">Residential or commercial building</th><td>Same prices as a villa facade</td></tr>'
               '<tr><th scope="row">Larger panels</th><td>40 × 80 and 60 × 120 cm cost a little more per m²; the calculator adds it</td></tr>'
               '<tr><th scope="row">Shop drawings and engineer</th><td>When needed: 5% of the estimate, at least SAR 6,000</td></tr>'
               '<tr><th scope="row">VAT</th><td>Not included: add 15%</td></tr></tbody></table>'
               '<h3>Steel frame behind the stone</h3><table class="est-table"><tbody>'
               '<tr><th scope="row">Supply and installation</th><td>SAR 250 per m²</td></tr>'
               '<tr><th scope="row">Installation only, steel from the client</th><td>SAR 125 per m²</td></tr></tbody></table>'
               '<p>A frame is needed only where the stone stands far off the wall or the wall cannot carry the fixings. Most villas do not need one, and we confirm it on the site visit.</p></div>')
    prices = ('<section class="bt" id="prices"><div class="wrap">' +
              B.head_c('قائمة الأسعار' if ar else 'Price list',
                       'جدول سعر متر الحجر مع التركيب حسب نظام التثبيت (2026)' if ar else 'Price per m² by stone and fixing system (2026)',
                       'توريد وتركيب للمتر المربع على واجهة فيلا بألواح 30 × 60 سم، بدون ضريبة القيمة المضافة 15%. كل سعر يشمل الحجر والتركيب وزوايا وإكسسوارات التثبيت والسقالات ومشرف الموقع.' if ar else
                       'Supply and installation per m² on a villa facade with 30 × 60 cm panels, without 15% VAT. Each price covers the stone, its installation, the fixing angles and accessories, the scaffolding and the site supervisor.')
              + f'<div class="est-tables">{B.matrix_table(lang)}{side_ar if ar else side_en}</div></div></section>')
    factors = B.cards('التوريد والتركيب' if ar else 'Supply and installation',
                      'ما الذي تدفع مقابله في سعر المتر' if ar else 'What you pay for in the price per m²',
                      'السعر الواحد يجمع ستة بنود. اقرأ الجدول أعلاه بها لتعرف مصدر الفرق بين عرض وآخر.' if ar else 'One price per m² combines six items. Read the table above with them to see where one offer differs from another.',
                      ([('توريد الحجر', f'نوع الحجر ودرجته وتجانس لونه وسماكته. على النظام نفسه، الفرق بين حجر الرياض الأبيض ({rng((230,280),True)}) والبيج أو الأصفر ({rng((290,375),True)}) هو فرق المادة وحدها.'),
                        ('نظام التثبيت والتركيب', f'على الحجر نفسه ينقل النظام السعر: حجر الرياض الأبيض {rng((230,280),True)} على Up-Down، و{rng((350,410),True)} على C-Channel، و{rng((485,545),True)} مع Kerf، و{rng((530,590),True)} مع Undercut.'),
                        ('السقالات وارتفاع المبنى', f'الفلل والعمارات بسقالات عادية ضمن السعر. والأبراج التجارية تزيد نحو {rng((20,25),True)} ريالاً للمتر لسقالات السلامة.'),
                        ('مقاس الألواح', 'المقاس الأساسي 30 × 60 سم. الألواح الأكبر أثقل في الرفع والتثبيت فتزيد قليلاً للمتر، والبورسلان يأتي بمقاسات كبيرة أصلاً.'),
                        ('الهيكل الحديدي عند الحاجة', '250 ريالاً للمتر توريداً وتركيباً، أو 125 ريالاً تركيباً فقط إذا ورّد العميل الحديد. أغلب الفلل لا تحتاجه.'),
                        ('المخططات والمهندس', 'إذا لم تكن لدى المشروع مخططات تنفيذية معتمدة: 5% من التقدير وبحد أدنى 6,000 ريال، وتشمل الحسابات والاعتماد وزيارة موقع أسبوعية.')] if ar else
                       [('The stone', 'Its type, grade, evenness of colour and thickness. On the same system, the gap between Riyadh white stone (230–280) and beige or yellow (290–375) is the material alone.'),
                        ('The fixing system and installation', 'On the same stone the system moves the price: Riyadh white stone is 230–280 on Up-Down, 350–410 on C-Channel, 485–545 with kerf and 530–590 with undercut anchors.'),
                        ('Scaffolding and height', 'Villas and buildings need normal scaffolding, included in the price. Commercial towers add about SAR 20–25 per m² for safety scaffolding.'),
                        ('Panel size', 'The base size is 30 × 60 cm. Larger panels are heavier to lift and fix, so they cost a little more per m²; porcelain comes large-format as standard.'),
                        ('A steel frame, where needed', 'SAR 250 per m² supplied and installed, or SAR 125 installation only when the client supplies the steel. Most villas do not need one.'),
                        ('Drawings and the engineer', 'If the project has no approved shop drawings: 5% of the estimate, at least SAR 6,000, covering calculation, approval and a weekly site visit.')]),
                      alt=True)
    cmp = B.table('مقارنة الأنظمة' if ar else 'Fixing systems compared',
                  'أنظمة التثبيت الميكانيكي: السعر وأين يُستخدم كل نظام' if ar else 'Mechanical fixing systems: price and where each is used',
                  'أسعار حجر الرياض الأبيض توريداً وتركيباً، ريال للمتر المربع بدون الضريبة. ويختار مهندس المشروع النظام حسب الحجر ووزن اللوح والجدار والارتفاع.' if ar else
                  'Riyadh white stone, supplied and installed, SAR per m² without VAT. The project engineer chooses the system for the stone, the panel weight, the wall and the height.',
                  (['النظام', 'حجر الرياض الأبيض', 'كيف يُحمل اللوح', 'الاستخدام المعتاد'] if ar else ['System', 'Riyadh white stone', 'How the panel is carried', 'Typical use']),
                  ([['زوايا Up-Down', rng((230,280),True), 'زوايا على الجدار تدخل في مجرى بحافتي اللوح العلوية والسفلية', 'الفلل والمباني المنخفضة والمتوسطة، وجدار خلفي مصمت'],
                    ['مجاري C-Channel', rng((350,410),True), 'مجارٍ حديد رأسية على زوايا جدارية، تُربط عليها زوايا الحجر', 'جدران البلك المفرغ أو الضعيفة، والفراغات الكبيرة، والأدوار العالية'],
                    ['نظام Kerf', rng((485,545),True), 'شفرة مجرى أفقي تدخل في شق على طول حافتي اللوح', 'الشبكات المنتظمة من ألواح متساوية والواجهات المهوّاة'],
                    ['مراسي Undercut', rng((530,590),True), 'مرساة مخفية في ظهر اللوح يُعلَّق مشبكها على مجرى', 'الحجر الصلب الرقيق والبورسلان والألواح الكبيرة']] if ar else
                   [['Up-Down brackets', '230–280', 'Angles on the wall locate in grooves in the top and bottom edges', 'Villas, low and mid-rise buildings, a solid wall behind'],
                    ['Steel C-Channels', '350–410', 'Vertical steel channels on wall brackets; the stone brackets bolt to them', 'Hollow or weak block walls, deep cavities, tall storeys'],
                    ['Kerf rail', '485–545', 'The blade of a horizontal rail runs in a slot along both edges', 'Regular grids of equal panels, ventilated facades'],
                    ['Undercut anchors', '530–590', 'A hidden anchor in the back of the panel; its clip hangs on a rail', 'Thin hard stone, porcelain and large panels']]),
                  note=B.taglinks([(f'{pre}/technical-specs/', 'المواصفات الفنية لكل نظام ←' if ar else 'Technical specs of each system →'),
                                   (f'{pre}/riyadh-stone-installation/', 'تركيب حجر الرياض الطبيعي للواجهات ←' if ar else 'Riyadh stone facade installation →'),
                                   (f'{pre}/porcelain-facades-riyadh/', 'تركيب واجهات بورسلان بالرياض ←' if ar else 'Porcelain facades in Riyadh →')]))
    quote = B.cards('قبل أن توقّع' if ar else 'Before you sign',
                    'ما يجب أن يذكره عرض السعر' if ar else 'What a quote should state',
                    'قارن العروض بالبنود نفسها، لا بسعر المتر وحده.' if ar else 'Compare offers line by line, not by the price per m² alone.',
                    ([('الحجر بالتفصيل', 'نوع الحجر ودرجته وسماكته ومقاس الألواح والتشطيب، لا عبارة «حجر طبيعي» وحدها.'),
                      ('نظام التثبيت', 'النظام ونوع الزوايا والمجاري: ستانلس ستيل أو حديد مجلفن على الساخن حسب مواصفة المشروع، والانكرات حسب حساب المهندس ومواصفة الاستشاري.'),
                      ('ما يشمله السعر', 'هل يشمل توريد الحجر أم التركيب فقط، والسقالات والنقل والكرانيش والأعمدة، وكيف تُحتسب الزوايا والفتحات.')] if ar else
                     [('The stone in full', 'Type, grade, thickness, panel size and finish, not just "natural stone".'),
                      ('The fixing system', 'The system and its angles and channels: stainless steel or hot-dip galvanised steel according to the project specification, with anchors per the engineer\'s calculation and the consultant\'s specification.'),
                      ('What the price covers', 'Supply and installation or installation only, scaffolding, transport, cornices and columns, and how corners and openings are measured.')]))
    proj = B.projects('من مشاريعنا' if ar else 'Our projects', 'أمثلة لكل نظام من واجهات نفّذها فريقنا' if ar else 'Each system on facades our own team installed',
                      'أكثر من 500 مشروع من الخبرة منذ 1994. هذه صفحات مشاريع بصور من الموقع.' if ar else '500+ projects of experience since 1994. These project pages have photos from the site.',
                      ['wh', 'ct', 'por'], lang, alt=True)
    fq = B.faq('أسئلة شائعة' if ar else 'Common questions', 'أسئلة عن سعر متر تركيب الحجر' if ar else 'Stone cladding cost: questions', P['faq'])
    c = B.cta('زيارة موقع مجانية' if ar else 'Free site visit', 'اطلب سعراً دقيقاً لواجهتك' if ar else 'Get an exact price for your facade',
              'أرسل صور الواجهة أو المخططات والمساحة التقريبية، وسنرد عليكم في أقرب وقت.' if ar else 'Send photos or drawings of the facade and its rough area. We will reply as soon as possible.',
              [B.wa_btn(lang, 'أرسل على واتساب' if ar else 'Send on WhatsApp'), B.call_btn(lang), B.btn('btn-line', f'{pre}/contact/#contact-form', 'نموذج طلب السعر' if ar else 'Quote form', arrow=False)])
    return '\n'.join([hero, est, prices, factors, cmp, quote, proj, fq, c])
PRICE_EN['main'] = price_main; PRICE_AR['main'] = price_main

# ======================================================================================================
# 2. Riyadh natural stone facades
# ======================================================================================================
STONE_EN = dict(
    path='/riyadh-stone-installation/',
    title='Riyadh Stone Facade Installation | AL-Swati',
    desc='Riyadh natural stone facades in white, cream and beige on Up-Down brackets or PEN pins, installed by our own team. From SAR 230–280 per m² with installation.',
    crumb='Riyadh Stone Facade Installation', crumbs=[('Services', 'https://al-swaticontracting.com/services/')],
    service='Riyadh natural stone facade installation', service_type='Natural stone facade cladding with mechanical fixing', hero_alt=IMG['wh03'][3],
    faq=[
        ('What is the difference between white and beige Riyadh stone?',
         'White Riyadh stone is light and even and suits modern facades, fins and frames around glass: SAR 230–280 per m² with installation. Cream, beige and yellow shades are warmer and closer to a traditional look: SAR 290–375 per m² for beige and yellow. Both prices are supply and installation on Up-Down brackets for a villa facade, without VAT.'),
        ('Is mechanical fixing better than cement mortar for Riyadh stone?',
         'On an outside wall, yes. Each panel is carried by metal fixings anchored into the structure, with an air gap behind the stone and no mortar. The white stains seen on some limestone facades mostly come from salts in cement mortar that moisture carries to the face of the stone.'),
        ('What is the difference between Up-Down brackets and PEN pins?',
         'Up-Down angles locate in grooves cut along the top and bottom edges of each panel, and are the usual system for villas. PEN pins sit in holes drilled into the panel edges and stay hidden behind the face. The project engineer chooses between them for the stone, the panel size and the wall.'),
        ('How thick is Riyadh stone for a facade?',
         'Natural stone for mechanical fixing is typically 30 mm, thicker on demand: the edge of the panel needs enough stone for the groove or the pin hole.'),
        ('Is there a warranty on the installation?',
         'Yes: a ' + WARRANTY_EN + '.'),
        ('How much does Riyadh stone cost per m² with installation?',
         'In 2026: SAR 230–280 per m² for white Riyadh stone and SAR 290–375 for beige and yellow, supplied and installed on Up-Down brackets for a villa facade, without VAT. C-Channel, kerf and undercut systems cost more. See the full <a href="/blog/mechanical-stone-installation-price-riyadh-guide/">price list per m²</a>.'),
    ],
)
STONE_AR = dict(
    path='/ar/riyadh-stone-installation/',
    title='تركيب حجر الرياض الطبيعي للواجهات | شركة السواتي للمقاولات',
    desc='تركيب حجر الرياض الطبيعي للواجهات بالأبيض والكريمي والبيج على زوايا Up-Down أو دبابيس PEN، بفريقنا المباشر. من 230–280 ريالاً للمتر توريداً وتركيباً.',
    crumb='تركيب حجر الرياض الطبيعي للواجهات', crumbs=[('خدماتنا', 'https://al-swaticontracting.com/ar/services/')],
    service='تركيب حجر الرياض الطبيعي للواجهات', service_type='تركيب واجهات الحجر الطبيعي بالتثبيت الميكانيكي', hero_alt=IMG['wh03'][4],
    faq=[
        ('ما الفرق بين حجر الرياض الأبيض والبيج؟',
         f'حجر الرياض الأبيض فاتح ومتجانس ويناسب الواجهات العصرية والزعانف والإطارات حول الزجاج: {rng((230,280),True)} ريالاً للمتر مع التركيب. أما الدرجات الكريمية والبيج والأصفر فأدفأ وأقرب إلى الطابع التقليدي: {rng((290,375),True)} ريالاً للمتر للبيج والأصفر. والسعران توريد وتركيب على زوايا Up-Down لواجهة فيلا بدون الضريبة.'),
        ('هل التثبيت الميكانيكي أفضل من الخلطة الأسمنتية لحجر الرياض؟',
         'على الواجهات الخارجية نعم. فكل لوح تحمله قطع تثبيت معدنية مثبتة في هيكل المبنى، مع فراغ هوائي خلف الحجر ودون خلطة أسمنتية. والبقع البيضاء التي تظهر على بعض واجهات الحجر الجيري مصدرها غالباً أملاح الخلطة الأسمنتية التي تحملها الرطوبة إلى وجه الحجر.'),
        ('ما الفرق بين زوايا Up-Down ودبابيس PEN؟',
         'زوايا Up-Down تدخل في مجرى محفور على طول الحافتين العلوية والسفلية لكل لوح، وهي النظام المعتاد للفلل. ودبابيس PEN تدخل في ثقوب محفورة في حواف اللوح وتبقى مخفية خلف وجهه. ويختار مهندس المشروع بينهما حسب الحجر ومقاس اللوح والجدار.'),
        ('كم سماكة حجر الرياض للواجهات؟',
         'الحجر الطبيعي للتثبيت الميكانيكي سماكته 30 مم غالباً، وأكثر عند الطلب، لأن حافة اللوح تحتاج سماكة كافية للمجرى أو لثقب الدبوس.'),
        ('هل يوجد ضمان على التركيب؟', 'نعم: ' + WARRANTY_AR + '.'),
        ('كم سعر متر حجر الرياض مع التركيب؟',
         f'في 2026: {rng((230,280),True)} ريالاً للمتر المربع لحجر الرياض الأبيض، و{rng((290,375),True)} للبيج والأصفر، توريداً وتركيباً على زوايا Up-Down لواجهة فيلا بدون الضريبة. وأنظمة C-Channel وKerf وUndercut أعلى سعراً. راجع <a href="/ar/blog/stone-installation-price-riyadh/">جدول سعر متر تركيب الحجر</a> كاملاً.'),
    ],
)

def stone_main(lang):
    ar = lang == 'ar'; P = STONE_AR if ar else STONE_EN; pre = '/ar' if ar else ''
    img, alt, w, h = H('wh03', lang); im2, alt2, w2, h2 = H('fin01', lang)
    hero = B.hero('حجر الرياض · تركيب ميكانيكي · الرياض' if ar else 'Riyadh Stone · Mechanical Fixing · Riyadh',
                  'تركيب حجر الرياض الطبيعي للواجهات' if ar else 'Riyadh Natural Stone Facade Installation',
                  (f'نورّد ونركّب حجر الرياض الطبيعي بالأبيض والكريمي والبيج على واجهات الفلل والمباني بالتثبيت الميكانيكي على زوايا Up-Down أو دبابيس PEN، دون خلطة أسمنتية خلف الحجر. ويبدأ سعر المتر من {rng((230,280),True)} ريالاً للأبيض توريداً وتركيباً بدون الضريبة، مع {WARRANTY_AR}.' if ar else
                   f'We supply and install Riyadh natural stone in white, cream and beige on villa and building facades, mechanically fixed on Up-Down brackets or PEN pins, with no mortar behind the stone. From SAR 230–280 per m² for white stone supplied and installed, without VAT, with a {WARRANTY_EN}.'),
                  img, alt, w, h,
                  [B.wa_btn(lang, 'اطلب عرض سعر على واتساب' if ar else 'Get a quote on WhatsApp'), B.call_btn(lang)])
    intro = B.split('حجر محلي بتثبيت ميكانيكي' if ar else 'A local stone, mechanically fixed',
                    'حجر الرياض على واجهتك، كل لوح محمول وحده' if ar else 'Riyadh stone on your facade, every panel carried on its own',
                    ([f'حجر الرياض حجر جيري طبيعي محلي بلون فاتح من الأبيض إلى الكريمي والبيج والأصفر، وكل لوح يختلف قليلاً في درجته وملمسه فتظهر الواجهة طبيعية لا مكررة. نركّبه بفريقنا المباشر دون مقاولي باطن، ولفريقنا أكثر من 500 مشروع من الخبرة منذ 1994.',
                      'نقدّم طلبات اعتماد المواد والعينات قبل البدء، وتأتي المخططات التنفيذية والحسابات من مهندس المشروع، ونركّب حسب المخططات المعتمدة. الزوايا من الستانلس ستيل أو الحديد المجلفن على الساخن حسب مواصفة المشروع، والانكرات حسب حساب المهندس ومواصفة الاستشاري.'] if ar else
                     ['Riyadh stone is a local natural limestone, light in colour from white to cream, beige and yellow. Every panel differs slightly in shade and texture, so the facade looks natural rather than repeated. Our own direct workforce installs it, with no subcontracting, and our team has 500+ projects of experience since 1994.',
                      'Material submittals and samples are submitted for approval before work starts. Shop drawings and calculations come from the project engineer, and we install to the approved drawings. Brackets and angles are stainless steel or hot-dip galvanised steel according to the project specification, with anchors per the engineer\'s calculation and the consultant\'s specification.']),
                    (['أبيض', 'كريمي وبيج', 'أصفر', 'ناعم ومنحوت', 'زوايا Up-Down', 'دبابيس PEN'] if ar else ['White', 'Cream & beige', 'Yellow', 'Honed & chiselled', 'Up-Down', 'PEN pins']),
                    im2, alt2, w2, h2)
    colours = B.cards('الألوان والتشطيب' if ar else 'Colours and finish', 'أي حجر رياض يناسب واجهتك؟' if ar else 'Which Riyadh stone suits your facade?',
                      'اختر على عينة حقيقية في ضوء النهار، فالدرجة تختلف بين مورّد وآخر ومن دفعة لأخرى.' if ar else 'Choose on a real sample in daylight: the shade varies between suppliers and from one batch to the next.',
                      ([('الأبيض', 'فاتح ومتجانس بخطوط عصرية نظيفة. يناسب الواجهات الحديثة والزعانف والإطارات حول الزجاج، ويعكس جزءاً كبيراً من حرارة الشمس.'),
                        ('الكريمي والبيج', 'دافئ وهادئ، يناسب الفلل والجدران العريضة، ويُسعَّر مع البيج والأصفر في جدول الأسعار.'),
                        ('الناعم والمنحوت', 'الناعم للجدران الرئيسية والزعانف، والمنحوت للقواعد والأعمدة في مستوى الشارع لأنه يُظهر الغبار والخدوش أقل.')] if ar else
                       [('White', 'Light and even, with clean modern lines. It suits modern facades, fins and frames around glass, and reflects much of the sun\'s heat.'),
                        ('Cream and beige', 'Warm and calm, for villas and wide walls; priced with beige and yellow in the price list.'),
                        ('Honed or chiselled', 'Honed for main walls and fins, chiselled for bases and piers at street level, where it shows dust and small marks less.')]),
                      alt=True, after=B.taglinks([(f'{pre}/blog/riyadh-stone-facades/', 'دليل ألوان وأنواع حجر الرياض ←' if ar else 'Guide to Riyadh stone colours and types →')]))
    sysx = B.systems('أنظمة التثبيت' if ar else 'Fixing systems', 'كيف نثبّت حجر الرياض' if ar else 'How we fix Riyadh stone',
                     'للفلل غالباً زوايا Up-Down أو دبابيس PEN على الجدار مباشرة، وللأبراج والجدران الضعيفة مجاري C-Channel.' if ar else 'Villas mostly take Up-Down brackets or PEN pins straight on the wall; towers and weak walls take steel C-Channels.',
                     ['updown', 'pen', 'cchannel'], lang, alt=False,
                     links=B.taglinks([(f'{pre}/technical-specs/', 'المواصفات الفنية ←' if ar else 'Technical specs →'), (f'{pre}/for-consultants/fixing-systems/', 'مقارنة أنظمة التثبيت ←' if ar else 'Fixing systems compared →')]))
    cmp = B.table('المقارنة' if ar else 'Comparison', 'زوايا Up-Down أم دبابيس PEN أم C-Channel لحجر الرياض؟' if ar else 'Up-Down, PEN or C-Channel for Riyadh stone?',
                  'أسعار حجر الرياض توريداً وتركيباً لواجهة فيلا، ريال للمتر المربع بدون الضريبة.' if ar else 'Riyadh stone supplied and installed on a villa facade, SAR per m² without VAT.',
                  (['', 'زوايا Up-Down', 'دبابيس PEN', 'مجاري C-Channel'] if ar else ['', 'Up-Down brackets', 'PEN pins', 'Steel C-Channels']),
                  ([['كيف يُحمل اللوح', 'زوايا تدخل في مجرى بحافتي اللوح العلوية والسفلية', 'دبابيس في ثقوب بحواف اللوح', 'زوايا الحجر مربوطة على مجارٍ حديد رأسية'],
                    ['ما يظهر من الخارج', 'لا شيء بعد التركيب', 'لا شيء: الدبابيس خلف وجه الحجر', 'لا شيء بعد التركيب'],
                    ['الجدار المناسب', 'جدار خرسانة أو بلك مصمت', 'خرسانة أو بلك مصمت، وحجر 30 مم فأكثر', 'جدار بلك مفرغ أو ضعيف، أو فراغ كبير خلف الحجر'],
                    ['الاستخدام المعتاد', 'الفلل والمباني المنخفضة والمتوسطة', 'الواجهات التي تريد مظهراً نظيفاً جداً', 'الأبراج والأدوار العالية والواجهات الكبيرة'],
                    ['حجر رياض أبيض', rng((230,280),True), 'يُسعَّر مع المشروع', rng((350,410),True)],
                    ['حجر رياض بيج / أصفر', rng((290,375),True), 'يُسعَّر مع المشروع', rng((410,505),True)]] if ar else
                   [['How the panel is carried', 'Angles locate in grooves in the top and bottom edges', 'Pins in holes in the panel edges', 'Stone brackets bolted to vertical steel channels'],
                    ['What shows outside', 'Nothing once installed', 'Nothing: pins stay behind the face', 'Nothing once installed'],
                    ['Wall it suits', 'Concrete or solid block', 'Concrete or solid block, stone 30 mm or more', 'Hollow or weak block, or a deep cavity behind the stone'],
                    ['Typical use', 'Villas, low and mid-rise buildings', 'Facades that want a very clean look', 'Towers, tall storeys and large facades'],
                    ['Riyadh white stone', '230–280', 'Priced per project', '350–410'],
                    ['Riyadh stone, beige / yellow', '290–375', 'Priced per project', '410–505']]),
                  note=B.taglinks([(PRICE_AR['path'] if ar else PRICE_EN['path'], 'جدول الأسعار الكامل ←' if ar else 'Full price list →'), (f'{pre}/stone-cladding-cost-calculator/', 'حاسبة التكلفة ←' if ar else 'Cost calculator →')]), alt=True)
    why = B.cards('لماذا يصمد' if ar else 'Why it lasts', 'حجر الرياض في حرارة الرياض' if ar else 'Riyadh stone in Riyadh\'s heat', None,
                  ([('فراغ هوائي خلف الحجر', 'يتحرك الهواء خلف الألواح، فيصل إلى الجدار حرارة أقل وتجف الرطوبة.'),
                    ('فواصل للحركة', 'كل لوح مثبّت ميكانيكياً وحوله فاصل، فلا ينتقل تمدده وانكماشه اليومي إلى اللوح المجاور.'),
                    ('دون أملاح الخلطة', 'لا خلطة أسمنتية خلف الحجر، فلا أملاح تحملها الرطوبة إلى وجهه. ويُنظّف بالماء ومنظف لطيف وفرشاة ناعمة، ولا يُستخدم الحمض على الحجر الجيري أبداً.')] if ar else
                   [('An air gap behind the stone', 'Air moves behind the panels, so less heat reaches the wall and moisture dries out.'),
                    ('Movement joints', 'Every panel is fixed on its own with a joint around it, so its daily expansion and contraction does not pass to the next panel.'),
                    ('No mortar salts', 'No cement mortar behind the stone, so no salts for moisture to carry to its face. Clean it with water, a mild cleaner and a soft brush; never use acid on limestone.')]))
    proj = B.projects('من مشاريعنا' if ar else 'Our projects', 'حجر الرياض على واجهات نفّذها فريقنا' if ar else 'Riyadh stone on facades our team installed',
                      'صفحات مشاريع بصور من الموقع.' if ar else 'Project pages with photos from the site.', ['dir', 'wh', 'rs', 'fin', 'ct', 'a26'], lang, alt=True)
    fq = B.faq('أسئلة شائعة' if ar else 'Common questions', 'أسئلة عن تركيب حجر الرياض' if ar else 'Riyadh stone installation: questions', P['faq'])
    c = B.cta('زيارة موقع مجانية' if ar else 'Free site visit', 'هل تخطط لواجهة من حجر الرياض؟' if ar else 'Planning a Riyadh stone facade?',
              'أرسل صور الواجهة أو المخططات، وسنرد عليكم في أقرب وقت.' if ar else 'Send photos or drawings of the facade. We will reply as soon as possible.',
              [B.wa_btn(lang, 'أرسل على واتساب' if ar else 'Send on WhatsApp'), B.call_btn(lang), B.btn('btn-line', f'{pre}/stone-cladding-cost-calculator/', 'احسب التكلفة' if ar else 'Calculate the cost', arrow=False)])
    return '\n'.join([hero, intro, colours, sysx, cmp, why, proj, fq, c])
STONE_EN['main'] = stone_main; STONE_AR['main'] = stone_main

# ======================================================================================================
# 3. Porcelain facades
# ======================================================================================================
PORC_EN = dict(
    path='/porcelain-facades-riyadh/',
    title='Porcelain Facade Cladding in Riyadh | AL-Swati',
    desc='Porcelain facade cladding in Riyadh: panels on Up-Down brackets, steel C-Channels or undercut anchors, with a ventilated gap. From SAR 265–340 per m².',
    crumb='Porcelain Facade Cladding in Riyadh', crumbs=[('Services', 'https://al-swaticontracting.com/services/')],
    service='Porcelain facade cladding in Riyadh', service_type='Porcelain facade cladding with mechanical fixing', hero_alt=IMG['vil02'][3],
    faq=[
        ('Is porcelain suitable for Riyadh\'s heat?',
         'Yes, when the product is made for exterior facades. Porcelain is a dense ceramic fired at high temperature: it resists fading in strong sun and absorbs very little water. On a mechanical fixing with a ventilated gap and movement joints, the panels can move with the daily heat without cracking.'),
        ('How is porcelain fixed to an exterior wall?',
         'Mechanically, never by adhesive alone. We fix it on Up-Down brackets that locate in grooves in the panel edges, on steel C-Channels (vertical steel channels on wall brackets) or with undercut anchors set into the back of each panel, with a ventilated gap behind it. The project engineer chooses the system for the panel size and the wall.'),
        ('Up-Down, C-Channel or undercut anchors for porcelain?',
         'Up-Down brackets are the most economical where the wall is solid: SAR 265–340 per m² supplied and installed; our porcelain project in Al Sahafa uses them. C-Channel suits weak walls, deep cavities and towers: SAR 385–470. Undercut anchors hide every fixing and suit thin hard panels and large formats: SAR 570–650. All prices are for a villa facade, without VAT.'),
        ('How much is porcelain cladding per m² with installation?',
         'Large-format porcelain costs SAR 265–340 per m² on Up-Down brackets, 385–470 on C-Channel, 520–605 with a kerf rail and 570–650 with undercut anchors, supplied and installed for a villa facade, without 15% VAT. Commercial towers add about SAR 20–25 per m² for safety scaffolding.'),
        ('Can you install porcelain that the client supplies?',
         'Yes. We work as supply and installation or as installation only, as the project needs: on the porcelain towers in Al Muhammadiyah and the commercial building in Al Sahafa our scope is the installation. Installation-only work is priced per project.'),
        ('Is there a warranty on the installation?', 'Yes: a ' + WARRANTY_EN + '.'),
    ],
)
PORC_AR = dict(
    path='/ar/porcelain-facades-riyadh/',
    title='تركيب واجهات بورسلان بالرياض | شركة السواتي للمقاولات',
    desc='تركيب واجهات بورسلان بالرياض: ألواح كبيرة على زوايا Up-Down أو مجاري C-Channel أو مراسي Undercut مع فراغ هوائي يناسب الحرارة. من 265–340 ريالاً للمتر.',
    crumb='تركيب واجهات بورسلان بالرياض', crumbs=[('خدماتنا', 'https://al-swaticontracting.com/ar/services/')],
    service='تركيب واجهات بورسلان بالرياض', service_type='تركيب واجهات البورسلان بالتثبيت الميكانيكي', hero_alt=IMG['vil02'][4],
    faq=[
        ('هل البورسلان مناسب لحرارة الرياض؟',
         'نعم، إذا كان المنتج مخصصاً للواجهات الخارجية. فالبورسلان خزف كثيف يُحرق على درجة حرارة عالية: يقاوم بهتان اللون في الشمس القوية ويمتص القليل جداً من الماء. ومع التثبيت الميكانيكي والفراغ الهوائي وفواصل الحركة تتحرك الألواح مع حرارة النهار دون أن تتشقق.'),
        ('كيف يُثبّت البورسلان على الواجهة الخارجية؟',
         'ميكانيكياً، ولا يُعتمد على اللاصق وحده أبداً. نثبّته على زوايا Up-Down تدخل في مجرى بحواف اللوح، أو على مجاري C-Channel (مجارٍ حديد رأسية على زوايا جدارية)، أو بمراسي Undercut في ظهر كل لوح، مع فراغ هوائي خلفه. ويختار مهندس المشروع النظام حسب مقاس اللوح والجدار.'),
        ('Up-Down أم C-Channel أم Undercut للبورسلان؟',
         f'زوايا Up-Down الأوفر حين يكون الجدار مصمتاً: {rng((265,340),True)} ريالاً للمتر توريداً وتركيباً، وعليها مشروعنا للبورسلان في حي الصحافة. ومجاري C-Channel للجدران الضعيفة والفراغات الكبيرة والأبراج: {rng((385,470),True)}. ومراسي Undercut تخفي كل التثبيت وتناسب الألواح الصلبة الرقيقة والمقاسات الكبيرة: {rng((570,650),True)}. والأسعار لواجهة فيلا بدون الضريبة.'),
        ('كم سعر متر واجهة البورسلان مع التركيب؟',
         f'البورسلان كبير المقاس {rng((265,340),True)} ريالاً للمتر على زوايا Up-Down، و{rng((385,470),True)} على C-Channel، و{rng((520,605),True)} مع Kerf، و{rng((570,650),True)} مع Undercut، توريداً وتركيباً لواجهة فيلا بدون ضريبة القيمة المضافة 15%. والأبراج التجارية تزيد نحو {rng((20,25),True)} ريالاً للمتر لسقالات السلامة.'),
        ('هل تركّبون بورسلان يورّده العميل؟',
         'نعم. نعمل توريداً وتركيباً أو تركيباً فقط حسب المشروع، ففي أبراج البورسلان بحي المحمدية والمبنى التجاري بحي الصحافة نطاق عملنا التركيب. ويُسعَّر التركيب فقط مع كل مشروع.'),
        ('هل يوجد ضمان على التركيب؟', 'نعم: ' + WARRANTY_AR + '.'),
    ],
)

def porc_main(lang):
    ar = lang == 'ar'; P = PORC_AR if ar else PORC_EN; pre = '/ar' if ar else ''
    img, alt, w, h = H('vil02', lang); im2, alt2, w2, h2 = H('por04', lang)
    hero = B.hero('بورسلان · تركيب ميكانيكي · الرياض' if ar else 'Porcelain · Mechanical Fixing · Riyadh',
                  'تركيب واجهات بورسلان بالرياض' if ar else 'Porcelain Facade Cladding in Riyadh',
                  (f'نركّب واجهات البورسلان كبير المقاس في الرياض بالتثبيت الميكانيكي على زوايا Up-Down أو مجاري C-Channel أو بمراسي Undercut، مع فراغ هوائي خلف الألواح وفواصل تسمح بتمددها في حرارة الصيف. ويبدأ سعر المتر من {rng((265,340),True)} ريالاً على Up-Down توريداً وتركيباً بدون الضريبة.' if ar else
                   'We install large-format porcelain facades in Riyadh with mechanical fixing on Up-Down brackets, steel C-Channels or undercut anchors, with a ventilated gap behind the panels and joints that let them move in the summer heat. It costs from SAR 265–340 per m² on Up-Down, supplied and installed, without VAT.'),
                  img, alt, w, h,
                  [B.wa_btn(lang, 'اطلب عرض سعر على واتساب' if ar else 'Get a quote on WhatsApp'), B.call_btn(lang)])
    intro = B.split('بورسلان للواجهات' if ar else 'Porcelain for facades',
                    'مظهر متجانس على واجهة كبيرة' if ar else 'An even look across a large facade',
                    (['ألواح البورسلان تُصنع بمقاس وتشطيب مضبوطين، فتعطي مظهراً متجانساً على الواجهات الكبيرة يصعب تحقيقه بالحجر الطبيعي الذي تختلف عروقه ولونه من لوح لآخر. وتأتي بمظهر الحجر والترافرتين والخرسانة والخشب.',
                      'نقدّم طلبات اعتماد المواد والعينات قبل البدء، وتأتي المخططات التنفيذية والحسابات من مهندس المشروع، ويركّب فريقنا المباشر حسب المخططات المعتمدة. ونستطيع تركيب أنظمة هيلتي وفيشر وروكاني والإكسسوارات المحلية والمستوردة.'] if ar else
                     ['Porcelain panels are made to a controlled size and finish, so they give an even look across large facades, which is harder with natural stone whose veining and colour vary from panel to panel. They come in stone, travertine, concrete and wood looks.',
                      'Material submittals and samples are submitted for approval before work starts. Shop drawings and calculations come from the project engineer, and our own direct workforce installs to the approved drawings. We can install Hilti, fischer and Rockany systems and local or imported accessories.']),
                    (['بمقاسات كبيرة', 'مظهر الحجر', 'مظهر الخشب', 'زوايا Up-Down', 'مجاري C-Channel', 'مراسي Undercut'] if ar else ['Large format', 'Stone look', 'Wood look', 'Up-Down', 'C-Channel', 'Undercut']),
                    im2, alt2, w2, h2)
    heat = B.cards('الحرارة والشمس' if ar else 'Heat and sun', 'كيف يتحمل البورسلان صيف الرياض' if ar else 'How porcelain handles a Riyadh summer',
                   'تأكد أن المنتج مخصص للواجهات الخارجية، واطلب بيانات المصنّع الفنية مع العينة.' if ar else 'Make sure the product is made for exterior facades, and ask for the maker\'s technical data with the sample.',
                   ([('خزف محروق كثيف', 'يُحرق البورسلان على درجة حرارة عالية، فيقاوم بهتان اللون في الشمس القوية ويمتص القليل جداً من الماء.'),
                     ('فراغ هوائي خلف الألواح', 'يخرج الهواء الساخن والرطوبة من خلف الألواح، فيصل إلى الجدار حرارة أقل.'),
                     ('فواصل للتمدد', 'كل لوح محمول وحده وحوله فاصل، فيتمدد في حرارة النهار وينكمش ليلاً دون أن يتشقق.')] if ar else
                    [('Dense fired ceramic', 'Porcelain is fired at high temperature, so it resists fading in strong sun and absorbs very little water.'),
                     ('A ventilated gap', 'Hot air and moisture escape from behind the panels, so less heat reaches the wall.'),
                     ('Movement joints', 'Every panel is carried on its own with a joint around it, so it expands by day and contracts at night without cracking.')]), alt=True)
    sysx = B.systems('أنظمة التثبيت' if ar else 'Fixing systems', 'Up-Down وC-Channel ومراسي Undercut للبورسلان' if ar else 'Up-Down, C-Channel and undercut anchors for porcelain',
                     'ولا يُعتمد على اللاصق وحده على أي واجهة خارجية.' if ar else 'On an exterior wall, never adhesive alone.',
                     ['updown', 'cchannel', 'undercut'], lang, alt=False,
                     links=B.taglinks([(f'{pre}/technical-specs/', 'المواصفات الفنية ←' if ar else 'Technical specs →'), (f'{pre}/for-consultants/brand-systems/', 'أنظمة هيلتي وفيشر وروكاني ←' if ar else 'Hilti, fischer and Rockany systems →')]))
    cmp = B.table('المقارنة' if ar else 'Comparison', 'البورسلان أم حجر الرياض الطبيعي؟' if ar else 'Porcelain or Riyadh natural stone?',
                  'أسعار التوريد والتركيب لواجهة فيلا، ريال للمتر المربع بدون الضريبة.' if ar else 'Supply and installation on a villa facade, SAR per m² without VAT.',
                  (['', 'بورسلان بمقاسات كبيرة', 'حجر رياض أبيض'] if ar else ['', 'Large-format porcelain', 'Riyadh white stone']),
                  ([['المظهر', 'متجانس في اللون والمقاس، بمظهر حجر أو ترافرتين أو خشب', 'طبيعي، يختلف كل لوح قليلاً في درجته وملمسه'],
                    ['مقاس الألواح', 'كبير أصلاً', '30 × 60 سم أساساً، وأكبر عند الطلب'],
                    ['التثبيت المعتاد', 'زوايا Up-Down أو مجاري C-Channel أو مراسي Undercut', 'زوايا Up-Down أو دبابيس PEN، وC-Channel للأبراج'],
                    ['العناية', 'ماء ومنظف لطيف، دون تلميع أو عازل متكرر', 'ماء ومنظف لطيف وفرشاة ناعمة، ويستفيد من عازل يسمح بالتنفس'],
                    ['Up-Down', rng((265,340),True), rng((230,280),True)],
                    ['C-Channel', rng((385,470),True), rng((350,410),True)],
                    ['Undercut', rng((570,650),True), rng((530,590),True)]] if ar else
                   [['Look', 'Even in colour and size, in stone, travertine or wood looks', 'Natural: each panel differs slightly in shade and texture'],
                    ['Panel size', 'Large format as standard', '30 × 60 cm base, larger on request'],
                    ['Usual fixing', 'Up-Down brackets, steel C-Channels or undercut anchors', 'Up-Down brackets or PEN pins; C-Channel on towers'],
                    ['Care', 'Water and a mild detergent, no regular sealing or polishing', 'Water, a mild cleaner and a soft brush; benefits from a breathable sealer'],
                    ['Up-Down', '265–340', '230–280'], ['C-Channel', '385–470', '350–410'], ['Undercut', '570–650', '530–590']]),
                  note=B.taglinks([(PRICE_AR['path'] if ar else PRICE_EN['path'], 'جدول الأسعار الكامل ←' if ar else 'Full price list →'), (f'{pre}/riyadh-stone-installation/', 'تركيب حجر الرياض ←' if ar else 'Riyadh stone facades →'),
                                   (f'{pre}/blog/benefits-of-porcelain-cladding-riyadh/', 'مزايا البورسلان ←' if ar else 'Benefits of porcelain →')]), alt=True)
    proj = B.projects('من مشاريعنا' if ar else 'Our projects', 'البورسلان على واجهات نفّذها فريقنا' if ar else 'Porcelain on facades our team installed',
                      'صفحات مشاريع بصور من الموقع.' if ar else 'Project pages with photos from the site.', ['sah', 'por', 'vil'], lang)
    fq = B.faq('أسئلة شائعة' if ar else 'Common questions', 'أسئلة عن تركيب واجهات البورسلان' if ar else 'Porcelain facades: questions', P['faq'], alt=True)
    c = B.cta('زيارة موقع مجانية' if ar else 'Free site visit', 'هل تخطط لواجهة بورسلان؟' if ar else 'Planning a porcelain facade?',
              'أرسل صور الواجهة أو المخططات ونوع البورسلان إن كان محدداً، وسنرد عليكم في أقرب وقت.' if ar else 'Send photos or drawings of the facade, and the porcelain if it is chosen. We will reply as soon as possible.',
              [B.wa_btn(lang, 'أرسل على واتساب' if ar else 'Send on WhatsApp'), B.call_btn(lang), B.btn('btn-line', f'{pre}/stone-cladding-cost-calculator/', 'احسب التكلفة' if ar else 'Calculate the cost', arrow=False)])
    return '\n'.join([hero, intro, heat, sysx, cmp, proj, fq, c])
PORC_EN['main'] = porc_main; PORC_AR['main'] = porc_main

PAGES = {
    'price': {'en': PRICE_EN, 'ar': PRICE_AR, 'hero': IMG['rs04'], 'share': 'stone-cladding-cost-riyadh', 'calc': True, 'sys3d': False, 'focus': 0.45},
    'stone': {'en': STONE_EN, 'ar': STONE_AR, 'hero': IMG['wh03'], 'share': 'riyadh-stone-installation', 'sys3d': True, 'focus': 0.4},
    'porc': {'en': PORC_EN, 'ar': PORC_AR, 'hero': IMG['vil02'], 'share': 'porcelain-facades-riyadh', 'sys3d': True, 'focus': 0.42},
}
