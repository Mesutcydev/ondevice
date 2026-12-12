#!/usr/bin/env python3
"""Build public/tr/index.html and public/zh/index.html from the English page.

English (public/index.html) is the source. Each locale is an ordered list of
exact (english, translation) pairs; the build fails if an English string is
missing, so an edit to the English page can't silently leave stale copy.
Run after editing the English page:  python3 i18n.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent / "public"


def head(code, og_locale):
    lang_attr = {"tr": "tr", "zh": "zh-Hans"}[code]
    return [
        ('<html lang="en">', f'<html lang="{lang_attr}">'),
        ('<link rel="canonical" href="https://ondevice.fun/">', f'<link rel="canonical" href="https://ondevice.fun/{code}/">'),
        ('<meta property="og:url" content="https://ondevice.fun/">', f'<meta property="og:url" content="https://ondevice.fun/{code}/">'),
        ("/assets/og-en.png", f"/assets/og-{code}.png"),
        ('<meta property="og:locale" content="en_US">', f'<meta property="og:locale" content="{og_locale}">'),
        (f'<meta property="og:locale:alternate" content="{og_locale}">', '<meta property="og:locale:alternate" content="en_US">'),
        ('<a href="/" aria-current="page" lang="en">EN</a>', '<a href="/" lang="en">EN</a>'),
        (f'<a href="/{code}/" lang="{lang_attr}">', f'<a href="/{code}/" aria-current="page" lang="{lang_attr}">'),
        ('<a class="brand" href="/"', f'<a class="brand" href="/{code}/"'),
    ]


TR = head("tr", "tr_TR") + [
    # head
    ("OnDevice — Private AI apps that run offline on your iPhone", "OnDevice — iPhone'da internetsiz çalışan, gizliliğinize saygılı yapay zekâ uygulamaları"),
    ("Free iPhone apps that run AI offline: chat with local LLMs, see through your camera, talk by voice, generate images and serve an OpenAI-compatible API. No account, no cloud by default.",
     "iPhone'da yapay zekâyı internetsiz çalıştıran ücretsiz uygulamalar: yerel modellerle sohbet, kamerayla soru sorma, sesli konuşma, görsel üretme ve OpenAI uyumlu yerel API. Hesap gerekmez, varsayılan olarak hiçbir şey buluta gitmez."),
    ("OnDevice — AI that lives on your iPhone", "OnDevice — Yapay zekâ cebinde yaşar"),
    ("Chat, see, speak and create with open models running entirely on your iPhone. Free apps. No account, no cloud by default.",
     "Tamamen iPhone'unuzda çalışan açık kaynak modellerle sohbet edin, kamerayla sorun, sesle konuşun, görsel üretin. Ücretsiz uygulamalar; hesap gerekmez."),
    ("Free iPhone apps for offline chat, vision, voice, image generation and a local API.",
     "İnternetsiz sohbet, görüntü tanıma, sesli asistan, görsel üretimi ve yerel API için ücretsiz iPhone uygulamaları."),
    ('title="LLM-readable summary"', 'title="LLM için okunabilir özet"'),
    ('"name": "OnDevice apps"', '"name": "OnDevice uygulamaları"'),
    # FAQ
    ("How do I run an LLM on my iPhone offline?", "iPhone'da çevrimdışı LLM nasıl çalıştırılır?"),
    ("Are the OnDevice apps on the App Store?", "OnDevice uygulamaları App Store'da mı?"),
    ('Two of them are. Token AI (formerly OnDevice Max) and OnDevice Local AI Studio are free on the App Store. OnDevice LAS is available only as a sideload build, and OnDevice Image Generation is still waiting for its App Store release. The source code of OnDevice Local AI Studio and OnDevice LAS is public under the MIT licence; Token AI is not open source.', 'İkisi App Store’da. Token AI (eski adıyla OnDevice Max) ve OnDevice Local AI Studio App Store’da ücretsiz. OnDevice LAS yalnızca sideload derlemesi olarak sunuluyor; OnDevice Image Generation ise hâlâ App Store’da yayınlanmayı bekliyor. OnDevice Local AI Studio ve OnDevice LAS’ın kaynak kodu MIT lisansıyla herkese açıktır; Token AI açık kaynak değildir.'),
    ('What is the difference between Token AI and Local AI Studio?', 'Token AI ile Local AI Studio arasındaki fark nedir?'),
    ('<b>Token AI</b>, formerly OnDevice Max, is the newest all-in-one studio with the new, calmer interface and needs iOS 27. <b>OnDevice Local AI Studio</b> keeps the original Studio interface and runs on iOS 18 or later. <b>OnDevice LAS</b> turns an iPhone into a local API server, and <b>OnDevice Image Generation</b> is for making pictures.',
     "<b>Token AI</b> (eski adıyla OnDevice Max), yeni ve daha sade arayüzüyle her şeyi bir arada sunan en yeni stüdyodur ve iOS 27 gerektirir. <b>OnDevice Local AI Studio</b> özgün Studio arayüzünü korur ve iOS 18 veya üstünde çalışır. <b>OnDevice LAS</b> iPhone'u yerel bir API sunucusuna çevirir, <b>OnDevice Image Generation</b> ise görsel üretmek içindir."),
    ("Which iPhones are supported?", "Hangi iPhone'lar destekleniyor?"),
    ('OnDevice Local AI Studio and OnDevice LAS need iOS 18 or later, OnDevice Image Generation needs iOS 26, and Token AI needs iOS 27. Bigger models need more memory; the model library checks whether a model fits your device before you download it.',
     "OnDevice Local AI Studio ve OnDevice LAS iOS 18 veya üstünü, OnDevice Image Generation iOS 26'yı, Token AI ise iOS 27'yi gerektirir. Büyük modeller daha fazla bellek ister; model kütüphanesi, indirmeden önce modelin cihazınıza sığıp sığmadığını kontrol eder."),
    ("Does anything I type leave my phone?", "Yazdıklarım telefonumdan çıkıyor mu?"),
    ("Can I generate images on an iPhone without the internet?", "iPhone'da internetsiz görsel üretebilir miyim?"),
    ('Yes. OnDevice Image Generation runs Stable Diffusion 1.5, 2.1, SDXL and SDXL Turbo locally with MLX and Core ML. Token AI and OnDevice Local AI Studio also include image generation.',
     "Evet. OnDevice Image Generation, Stable Diffusion 1.5, 2.1, SDXL ve SDXL Turbo'yu MLX ve Core ML ile yerel olarak çalıştırır. Token AI ve OnDevice Local AI Studio da görsel üretimi içerir."),
    ("Can my iPhone act as an OpenAI-compatible API?", "iPhone'um OpenAI uyumlu bir API olarak çalışabilir mi?"),
    ("Yes. OnDevice LAS serves OpenAI-, Anthropic- and Ollama-compatible routes on your local network behind a bearer key. It is meant for a network you trust and stops when iOS sends the app to the background.",
     "Evet. OnDevice LAS, yerel ağınızda, bearer anahtarıyla korunan OpenAI, Anthropic ve Ollama uyumlu uç noktalar sunar. Güvendiğiniz bir ağ için tasarlanmıştır ve iOS uygulamayı arka plana gönderdiğinde durur."),
    ("Are the OnDevice apps free and open source?", "OnDevice uygulamaları ücretsiz ve açık kaynak mı?"),
    ("They are free, with no account and no subscription. OnDevice Local AI Studio and OnDevice LAS are open source, with original code under the MIT licence. Token AI is free but not open source. Model weights are downloaded separately and keep their own licences.",
     "Hepsi ücretsizdir; hesap ve abonelik yoktur. OnDevice Local AI Studio ve OnDevice LAS açık kaynaktır; özgün kod MIT lisanslıdır. Token AI ücretsizdir ancak açık kaynak değildir. Model ağırlıkları ayrıca indirilir ve kendi lisanslarını korur."),
    # chrome
    ("Skip to content", "İçeriğe geç"),
    ('aria-label="OnDevice home"', 'aria-label="OnDevice ana sayfa"'),
    ('aria-label="Primary"', 'aria-label="Ana menü"'),
    ('aria-label="Language"', 'aria-label="Dil"'),
    ('aria-label="Menu"', 'aria-label="Menü"'),
    ('aria-label="Mobile"', 'aria-label="Mobil menü"'),
    ('>Apps</a>', '>Uygulamalar</a>'),
    ('>Create</a>', '>Üret</a>'),
    ('>Privacy</a>', '>Gizlilik</a>'),
    ('>Developers</a>', '>Geliştiriciler</a>'),
    ('>FAQ</a>', '>SSS</a>'),
    ('Explore the apps', 'Uygulamaları keşfedin'),
    # hero
    ('4 apps · local by default · 2 on the App Store', '4 uygulama · varsayılan olarak yerel · 2’si App Store’da'),
    ('<span class="dots">AI that lives</span><span class="dots accent">on your iPhone.</span>', '<span class="dots">Yapay zekâ</span><span class="dots accent">cebinde yaşar.</span>'),
    ("Chat, see, speak and create with open models that run entirely on your device. Free to use, with no account, no subscription and no cloud by default.",
     "Tamamen cihazınızda çalışan açık kaynak modellerle sohbet edin, kamerayla sorun, sesle konuşun ve görsel üretin. Ücretsiz. Hesap yok, abonelik yok; varsayılan olarak hiçbir şey buluta gitmez."),
    ("★ Star on GitHub", "★ GitHub'da yıldız verin"),
    ("OnDevice LAS dashboard with the local API server controls and device health", "Yerel API sunucusu kontrolleri ve cihaz durumuyla OnDevice LAS paneli"),
    ('Token AI image studio showing a generated picture of a house beside a mountain lake', 'Dağ gölü kıyısında bir ev resmi üretmiş Token AI görsel stüdyosu'),
    ('Token AI chat answering a request to plan a focused workday with a local model', 'Yerel bir modelle odaklı bir iş gününü planlama isteğini yanıtlayan Token AI sohbeti'),
    ("OnDevice Image Generation create screen with a prompt box, style presets and featured images", "Komut kutusu, hazır stiller ve öne çıkan örneklerle OnDevice Image Generation oluşturma ekranı"),
    ("Create tab with a prompt field, style chips such as Anime, Portrait and Pixel Art, and featured examples", "Komut alanı, Anime, Portre ve Piksel Sanatı gibi stil seçenekleri ve öne çıkan örneklerle Oluştur sekmesi"),
    ('OnDevice Local AI Studio home with shortcuts for Lens, Voice and Mac, and a Generate an Image card', 'Lens, Ses ve Mac kısayolları ile görsel üretme kartı olan OnDevice Local AI Studio ana ekranı'),
    ('aria-label="Model families the apps run"', 'aria-label="Uygulamaların çalıştırdığı model aileleri"'),
    # lineup
    (">The lineup<", ">Uygulamalar<"),
    ("Four apps.<br>One idea.", "Dört uygulama.<br>Tek fikir."),
    ('Every app keeps the model on your iPhone. Pick the one that fits your phone and what you want to do. Token AI and OnDevice Local AI Studio are free on the App Store.', 'Her uygulama modeli iPhone’unuzda tutar. Telefonunuza ve ihtiyacınıza uyanı seçin. Token AI ve OnDevice Local AI Studio App Store’da ücretsiz.'),
    ("<dt>Needs</dt>", "<dt>Gereksinim</dt>"),
    ("A calmer place to think.", "Düşünmek için daha sakin bir yer."),
    ("The newest all-in-one studio, redesigned from scratch: chat, camera Lens, voice, an image studio, a model library and a local API server.",
     "Sıfırdan tasarlanan, her şeyi bir arada sunan en yeni stüdyo: sohbet, kamera Lens, ses, görsel stüdyosu, model kütüphanesi ve yerel API sunucusu."),
    ('Token AI navigation with Lens, Voice, Image studio, Models, Device and API server shortcuts above recent chats', 'Son sohbetlerin üstünde Lens, Ses, Görsel stüdyosu, Modeller, Cihaz ve API sunucusu kısayollarıyla Token AI menüsü'),
    ('The original Studio, from iOS 18.', 'Özgün Studio, iOS 18 ve üstü için.'),
    ('Chat, code, camera Lens with built-in OCR, voice conversations and local image generation, in the classic Studio interface. You choose which models to download.', 'Sohbet, kod, yerleşik OCR destekli kamera Lens, sesli konuşmalar ve yerel görsel üretimi; klasik Studio arayüzünde. Hangi modelleri indireceğinizi siz seçersiniz.'),
    ('OnDevice Local AI Studio home with a New chat button, Lens, Voice and Mac shortcuts', 'Yeni sohbet düğmesi ile Lens, Ses ve Mac kısayollarını gösteren OnDevice Local AI Studio ana ekranı'),
    ("Your iPhone as a model server.", "iPhone'unuzu model sunucusuna çevirin."),
    ("A local API server for your tools: OpenAI-, Anthropic- and Ollama-compatible routes on one port, behind a bearer key.",
     "Araçlarınız için yerel API sunucusu: tek port üzerinden, bearer anahtarıyla korunan OpenAI, Anthropic ve Ollama uyumlu uç noktalar."),
    ("OnDevice LAS dashboard with device health and the local API server switch", "Cihaz durumu ve yerel API sunucusu anahtarıyla OnDevice LAS paneli"),
    ("Create images without the cloud.", "Bulut olmadan görsel üretin."),
    ("Stable Diffusion and SDXL on your iPhone or iPad, with a model catalog that checks what fits, style presets, image-to-image and a private gallery.",
     "iPhone veya iPad'inizde Stable Diffusion ve SDXL: cihazınıza uygun modelleri gösteren katalog, hazır stiller, görselden görsele üretim ve kişisel galeri."),
    (">See it create<", ">Neler üretebildiğine bakın<"),
    ("OnDevice Image Generation launch screen: AI Image Studio. Private. No account. No cloud.", "OnDevice Image Generation açılış ekranı: AI Image Studio. Özel. Hesap yok. Bulut yok."),
    # max
    ("OD—01 · New<", "OD—01 · Yeni<"),
    ("Everything OnDevice has learned, in one quiet app. Write, look, listen and create with models that stay on your phone.",
     "OnDevice'ta biriken her şey, sade tek bir uygulamada. Telefonunuzdan çıkmayan modellerle yazın, kamerayla sorun, sesle konuşun ve görsel üretin."),
    ('aria-label="Token AI features"', 'aria-label="Token AI özellikleri"'),
    ("<strong>Chat</strong><span>Ask, write and work with your files. Answers stream from the model loaded on your iPhone.</span>",
     "<strong>Sohbet</strong><span>Sorun, yazın, dosyalarınızla çalışın. Yanıtlar iPhone'unuzdaki modelden kelime kelime gelir.</span>"),
    ("<strong>Image studio</strong><span>Describe a picture and a local image model paints it. Nothing is uploaded.</span>",
     "<strong>Görsel stüdyosu</strong><span>Aklınızdaki resmi anlatın, cihazdaki görsel modeli çizsin. Hiçbir şey internete gönderilmez.</span>"),
    ("<strong>Voice</strong><span>Pick a voice and talk an idea through. Speech recognition and synthesis run on device.</span>",
     "<strong>Ses</strong><span>Bir ses seçin, fikirlerinizi sesli konuşarak geliştirin. Konuşma tanıma ve seslendirme cihazda çalışır.</span>"),
    ("<strong>Models</strong><span>Download, load and switch models, and see what is resident and how much space it takes.</span>",
     "<strong>Modeller</strong><span>Modelleri indirin, yükleyin ve değiştirin; neyin bellekte olduğunu ve ne kadar yer kapladığını görün.</span>"),
    ("<strong>API server</strong><span>Share the loaded model with your Mac or scripts over a key-protected local API.</span>",
     "<strong>API sunucusu</strong><span>Yüklü modeli Mac'inizle veya betiklerinizle anahtar korumalı yerel API üzerinden paylaşın.</span>"),
    ('data-cap="Simulator capture"', 'data-cap="Simülatör görüntüsü"'),
    ('Token AI chat with a streamed answer from Ornith 1.5 9B', 'Ornith 1.5 9B modelinden akan bir yanıtla Token AI sohbeti'),
    ('Token AI image studio with a generated lakeside house', 'Göl kıyısında bir ev üretilmiş Token AI görsel stüdyosu'),
    ('Token AI voice picker with six English voices and a Start conversation button', 'Altı İngilizce ses ve Konuşmayı başlat düğmesiyle Token AI ses seçici'),
    ('Token AI model manager showing a loaded 9B chat model and a SmolVLM vision model', 'Yüklü 9B sohbet modeli ve SmolVLM görme modelini gösteren Token AI model yöneticisi'),
    ('Token AI API server running on port 11434 with copy IP, API and key controls', 'IP, API ve anahtar kopyalama kontrolleriyle 11434 portunda çalışan Token AI API sunucusu'),
    # create
    ("OD—04 · New<", "OD—04 · Yeni<"),
    ('<span class="dots">Paint with</span><span class="dots" style="color:var(--c-img)">your phone.</span>', '<span class="dots">Cebinizde</span><span class="dots" style="color:var(--c-img)">bir ressam.</span>'),
    ("OnDevice Image Generation runs diffusion models on the Apple silicon in your pocket. Type a prompt, pick a style and watch it render. The prompt and the picture stay on the device.",
     "OnDevice Image Generation, difüzyon modellerini cebinizdeki Apple çipinde çalıştırır. Ne istediğinizi yazın, bir stil seçin ve resmin oluşmasını izleyin. Yazdığınız da ortaya çıkan resim de cihazda kalır."),
    ('aria-label="Supported model families"', 'aria-label="Desteklenen model aileleri"'),
    ("<li>Image-to-image</li>", "<li>Görselden görsele</li>"),
    (">Lineup</a>", ">Uygulamalar</a>"),
    (">How it works</a>", ">Nasıl çalışır</a>"),
    ("Create privately: create beautiful images directly on your device, no cloud processing required", "Gizlice üretin: güzel görselleri doğrudan cihazınızda oluşturun, bulutta işlem gerekmez"),
    # privacy
    ('<p class="label">Privacy</p>', '<p class="label">Gizlilik</p>'),
    ("Local by default.<br>Online by choice.", "Varsayılan olarak yerel.<br>Ağ erişimi sizin seçiminiz."),
    ("Downloaded models run on your iPhone. Optional web tools, sync and local-network features make requests when you enable them.",
     "İndirilen modeller iPhone’unuzda çalışır. İsteğe bağlı web araçları, eşzamanlama ve yerel ağ özellikleri, etkinleştirdiğinizde ağ istekleri yapar."),
    ("03 / Honest</span><h3>No silent cloud</h3><p>If a model won't fit in memory, you're told. Inference never moves to a hosted endpoint quietly.",
     "03 / Dürüst</span><h3>Gizlice buluta geçmez</h3><p>Model belleğe sığmazsa bunu açıkça söyler; işlem hiçbir zaman gizlice bir sunucuya aktarılmaz."),
    ("04 / Open</span><h3>Read the code</h3><p>OnDevice Local AI Studio and LAS: Swift and SwiftUI over MLX, llama.cpp, whisper.cpp and Core ML. MIT licensed.",
     "04 / Açık</span><h3>Kodu okuyun</h3><p>OnDevice Local AI Studio ve LAS: Swift ve SwiftUI ile yazıldı; MLX, llama.cpp, whisper.cpp ve Core ML kullanır. MIT lisanslı."),
    # api
    (">For developers<", ">Geliştiriciler için<"),
    ("Your iPhone<br>is the server.", "Sunucu<br>iPhone'unuz."),
    ('OnDevice LAS, and the API server in Token AI, answer standard requests on your local network. Point Cursor, scripts or agents at your phone and keep the model private.',
     "OnDevice LAS ve Token AI içindeki API sunucusu, yerel ağınızda standart istekleri yanıtlar. Cursor'u, betikleri veya ajanları telefonunuza yönlendirin; model sizde kalsın."),
    ('data-done="✓ copied">copy</button>', 'data-done="✓ kopyalandı">kopyala</button>'),
    ("# placeholders, not live values", "# örnek değerler, kendi bilgilerinizle değiştirin"),
    ("model, chat and generate routes under <code>/api</code>", "<code>/api</code> altında model, sohbet ve üretim uç noktaları"),
    ("Bearer-authenticated HTTP for a network you trust. It stops when iOS backgrounds the app; don't port-forward it.",
     "Bearer anahtarıyla korunan HTTP; yalnızca güvendiğiniz ağlarda kullanın. Uygulama arka plana geçince sunucu durur. Port yönlendirmesi yapmayın."),
    ("Integration guide ↗", "Entegrasyon rehberi ↗"),
    ('Token AI API server running on port 11434 with copy IP, API and key controls', 'IP, API ve anahtar kopyalama kontrolleriyle 11434 portunda çalışan Token AI API sunucusu'),
    # install
    # faq
    ('<p class="label">FAQ</p>', '<p class="label">SSS</p>'),
    ("Good<br>questions.", "Sık sorulan<br>sorular."),
    ('Still stuck? <a href="https://github.com/Mesutcydev/ondevice-core/issues">Open an issue</a> and we\'ll help.',
     'Takıldınız mı? <a href="https://github.com/Mesutcydev/ondevice-core/issues">GitHub\'da bir issue açın</a>, yardımcı olalım.'),
    # end + footer
    ('>Support<', '>Destek<'),
    ('<span class="dots">Put the model</span><span class="dots">in your pocket.</span>', '<span class="dots">Modeli</span><span class="dots">cebine koy.</span>'),
    ("Four apps. Local models, with network features you choose.", "Dört uygulama. Yerel modeller ve sizin seçtiğiniz ağ özellikleri."),
    ("Free AI apps that run on your iPhone. No account, no cloud by default.", "iPhone'unuzda çalışan ücretsiz yapay zekâ uygulamaları. Hesap yok, varsayılan olarak bulut yok."),
    ("<h2>Apps</h2>", "<h2>Uygulamalar</h2>"),
    ("<h2>Developers</h2>", "<h2>Geliştiriciler</h2>"),
    ("<h2>Project</h2>", "<h2>Proje</h2>"),
    (">Agent integration<", ">Ajan entegrasyonu<"),
    (">Architecture<", ">Mimari<"),
    (">Reusable components<", ">Yeniden kullanılabilir bileşenler<"),
    (">Releases<", ">Sürümler<"),
    (">Token AI privacy policy<", ">Token AI gizlilik politikası<"),
    (">Security<", ">Güvenlik<"),
    ("Screens are iPhone Simulator captures; physical-device performance varies with model size and memory. Model weights are not distributed with these apps and keep their own licences. Apple, iPhone, iPad and Mac are trademarks of Apple Inc. OnDevice is an independent project, not affiliated with or endorsed by Apple. Original code of OnDevice Local AI Studio and LAS is MIT licensed.",
     "Ekranlar iPhone Simülatörü görüntüleridir; fiziksel cihaz performansı model boyutuna ve belleğe göre değişir. Model ağırlıkları bu uygulamalarla dağıtılmaz ve kendi lisanslarını korur. Apple, iPhone, iPad ve Mac, Apple Inc.'in ticari markalarıdır. OnDevice bağımsız bir projedir; Apple ile bağlantılı değildir ve Apple tarafından onaylanmamıştır. OnDevice Local AI Studio ve LAS'ın özgün kodu MIT lisanslıdır."),
]

ZH = head("zh", "zh_CN") + [
    # head
    ("OnDevice — Private AI apps that run offline on your iPhone", "OnDevice — 在 iPhone 上离线运行的私密 AI 应用"),
    ("Free iPhone apps that run AI offline: chat with local LLMs, see through your camera, talk by voice, generate images and serve an OpenAI-compatible API. No account, no cloud by default.",
     "免费的 iPhone 应用，离线运行 AI：与本地大模型聊天、用相机识别、语音对话、生成图像，并提供兼容 OpenAI 的本地 API。无需账号，默认不上云。"),
    ("OnDevice — AI that lives on your iPhone", "OnDevice — 住进 iPhone 的 AI"),
    ("Chat, see, speak and create with open models running entirely on your iPhone. Free apps. No account, no cloud by default.",
     "用完全在 iPhone 上运行的开源模型聊天、识图、对话和创作。免费应用。无需账号，默认不上云。"),
    ("Free iPhone apps for offline chat, vision, voice, image generation and a local API.",
     "免费的 iPhone 应用：离线聊天、视觉、语音、图像生成和本地 API。"),
    ('title="LLM-readable summary"', 'title="供大模型读取的摘要"'),
    ('"name": "OnDevice apps"', '"name": "OnDevice 应用"'),
    # FAQ
    ("How do I run an LLM on my iPhone offline?", "如何在 iPhone 上离线运行大语言模型？"),
    ("Are the OnDevice apps on the App Store?", "OnDevice 应用在 App Store 上吗？"),
    ('Two of them are. Token AI (formerly OnDevice Max) and OnDevice Local AI Studio are free on the App Store. OnDevice LAS is available only as a sideload build, and OnDevice Image Generation is still waiting for its App Store release. The source code of OnDevice Local AI Studio and OnDevice LAS is public under the MIT licence; Token AI is not open source.', '其中两款已上架。Token AI（原名 OnDevice Max）和 OnDevice Local AI Studio 已在 App Store 免费提供。OnDevice LAS 仅提供侧载版本，OnDevice Image Generation 仍在等待 App Store 上架。OnDevice Local AI Studio 和 OnDevice LAS 的源代码以 MIT 许可公开；Token AI 不是开源的。'),
    ('What is the difference between Token AI and Local AI Studio?', 'Token AI 和 Local AI Studio 有什么区别？'),
    ('<b>Token AI</b>, formerly OnDevice Max, is the newest all-in-one studio with the new, calmer interface and needs iOS 27. <b>OnDevice Local AI Studio</b> keeps the original Studio interface and runs on iOS 18 or later. <b>OnDevice LAS</b> turns an iPhone into a local API server, and <b>OnDevice Image Generation</b> is for making pictures.',
     '<b>Token AI</b>（原名 OnDevice Max）是采用全新、更简洁界面的最新一体化工作室，需要 iOS 27。<b>OnDevice Local AI Studio</b> 保留原版 Studio 界面，支持 iOS 18 及更高版本。<b>OnDevice LAS</b> 把 iPhone 变成本地 API 服务器，<b>OnDevice Image Generation</b> 用于生成图片。'),
    ("Which iPhones are supported?", "支持哪些 iPhone？"),
    ('OnDevice Local AI Studio and OnDevice LAS need iOS 18 or later, OnDevice Image Generation needs iOS 26, and Token AI needs iOS 27. Bigger models need more memory; the model library checks whether a model fits your device before you download it.',
     'OnDevice Local AI Studio 和 OnDevice LAS 需要 iOS 18 或更高版本，OnDevice Image Generation 需要 iOS 26，Token AI 需要 iOS 27。模型越大需要的内存越多；模型库会在下载前检查模型是否适合你的设备。'),
    ("Does anything I type leave my phone?", "我输入的内容会离开手机吗？"),
    ("Can I generate images on an iPhone without the internet?", "能在不联网的 iPhone 上生成图像吗？"),
    ('Yes. OnDevice Image Generation runs Stable Diffusion 1.5, 2.1, SDXL and SDXL Turbo locally with MLX and Core ML. Token AI and OnDevice Local AI Studio also include image generation.',
     '可以。OnDevice Image Generation 使用 MLX 和 Core ML 在本地运行 Stable Diffusion 1.5、2.1、SDXL 和 SDXL Turbo。Token AI 和 OnDevice Local AI Studio 也内置图像生成。'),
    ("Can my iPhone act as an OpenAI-compatible API?", "iPhone 能作为兼容 OpenAI 的 API 使用吗？"),
    ("Yes. OnDevice LAS serves OpenAI-, Anthropic- and Ollama-compatible routes on your local network behind a bearer key. It is meant for a network you trust and stops when iOS sends the app to the background.",
     "可以。OnDevice LAS 在局域网内以 Bearer 密钥保护，提供兼容 OpenAI、Anthropic 和 Ollama 的接口。它面向可信网络，iOS 将应用切到后台时会停止。"),
    ("Are the OnDevice apps free and open source?", "OnDevice 的应用都免费且开源吗？"),
    ("They are free, with no account and no subscription. OnDevice Local AI Studio and OnDevice LAS are open source, with original code under the MIT licence. Token AI is free but not open source. Model weights are downloaded separately and keep their own licences.",
     "均为免费，无需账号、无需订阅。OnDevice Local AI Studio 和 OnDevice LAS 是开源的，原创代码采用 MIT 许可。Token AI 免费，但不是开源的。模型权重需单独下载，并遵循各自的许可。"),
    # chrome
    ("Skip to content", "跳到正文"),
    ('aria-label="OnDevice home"', 'aria-label="OnDevice 首页"'),
    ('aria-label="Primary"', 'aria-label="主导航"'),
    ('aria-label="Language"', 'aria-label="语言"'),
    ('aria-label="Menu"', 'aria-label="菜单"'),
    ('aria-label="Mobile"', 'aria-label="移动端菜单"'),
    ('>Apps</a>', '>应用</a>'),
    ('>Create</a>', '>创作</a>'),
    ('>Privacy</a>', '>隐私</a>'),
    ('>Developers</a>', '>开发者</a>'),
    ('>FAQ</a>', '>常见问题</a>'),
    ('Explore the apps', '探索应用'),
    # hero
    ('4 apps · local by default · 2 on the App Store', '4 款应用 · 默认本地运行 · 2 款已上架 App Store'),
    ('<span class="dots">AI that lives</span><span class="dots accent">on your iPhone.</span>', '<span class="dots">AI，</span><span class="dots accent">住进你的 iPhone。</span>'),
    ("Chat, see, speak and create with open models that run entirely on your device. Free to use, with no account, no subscription and no cloud by default.",
     "用完全在设备上运行的开源模型聊天、识图、语音对话和生成图像。免费使用，无需账号，无需订阅，默认不上云。"),
    ("★ Star on GitHub", "★ 在 GitHub 点个 Star"),
    ("OnDevice LAS dashboard with the local API server controls and device health", "OnDevice LAS 面板：本地 API 服务器控制与设备状态"),
    ('Token AI image studio showing a generated picture of a house beside a mountain lake', 'Token AI 图像工作室：生成了一幅山湖边小屋的图片'),
    ('Token AI chat answering a request to plan a focused workday with a local model', 'Token AI 聊天：本地模型帮你规划专注的一天'),
    ("OnDevice Image Generation create screen with a prompt box, style presets and featured images", "OnDevice Image Generation 创作页：提示词输入框、风格预设和精选示例"),
    ("Create tab with a prompt field, style chips such as Anime, Portrait and Pixel Art, and featured examples", "创作标签页：提示词输入框、动漫、人像、像素画等风格选项和精选示例"),
    ('OnDevice Local AI Studio home with shortcuts for Lens, Voice and Mac, and a Generate an Image card', 'OnDevice Local AI Studio 首页：Lens、语音和 Mac 快捷入口，以及生成图像卡片'),
    ('aria-label="Model families the apps run"', 'aria-label="应用支持的模型系列"'),
    # lineup
    (">The lineup<", ">应用一览<"),
    ("Four apps.<br>One idea.", "四款应用，<br>一个理念。"),
    ('Every app keeps the model on your iPhone. Pick the one that fits your phone and what you want to do. Token AI and OnDevice Local AI Studio are free on the App Store.', '每款应用都将模型保留在你的 iPhone 上。选择适合你手机和需求的应用。Token AI 和 OnDevice Local AI Studio 已在 App Store 免费提供。'),
    ("<dt>Needs</dt>", "<dt>系统要求</dt>"),
    ("A calmer place to think.", "一个让思考更从容的地方。"),
    ("The newest all-in-one studio, redesigned from scratch: chat, camera Lens, voice, an image studio, a model library and a local API server.",
     "全新设计的一体化工作室：聊天、相机 Lens、语音、图像工作室、模型库和本地 API 服务器。"),
    ('Token AI navigation with Lens, Voice, Image studio, Models, Device and API server shortcuts above recent chats', 'Token AI 导航：最近聊天上方是 Lens、语音、图像工作室、模型、设备和 API 服务器入口'),
    ('The original Studio, from iOS 18.', '原版 Studio，支持 iOS 18 及更高版本。'),
    ('Chat, code, camera Lens with built-in OCR, voice conversations and local image generation, in the classic Studio interface. You choose which models to download.', '聊天、代码、内置 OCR 的相机 Lens、语音对话和本地图像生成，采用经典 Studio 界面。下载哪些模型由你决定。'),
    ('OnDevice Local AI Studio home with a New chat button, Lens, Voice and Mac shortcuts', 'OnDevice Local AI Studio 首页：新建聊天按钮，以及 Lens、语音和 Mac 快捷入口'),
    ("Your iPhone as a model server.", "让 iPhone 成为模型服务器。"),
    ("A local API server for your tools: OpenAI-, Anthropic- and Ollama-compatible routes on one port, behind a bearer key.",
     "为你的工具提供本地 API 服务器：同一端口上兼容 OpenAI、Anthropic 和 Ollama 的接口，并以 Bearer 密钥保护。"),
    ("OnDevice LAS dashboard with device health and the local API server switch", "OnDevice LAS 面板：设备状态与本地 API 服务器开关"),
    ("Create images without the cloud.", "无需云端即可生成图像。"),
    ("Stable Diffusion and SDXL on your iPhone or iPad, with a model catalog that checks what fits, style presets, image-to-image and a private gallery.",
     "在 iPhone 或 iPad 上运行 Stable Diffusion 和 SDXL：会检查设备适配的模型目录、风格预设、图生图和私密图库。"),
    (">See it create<", ">看看它如何创作<"),
    ("OnDevice Image Generation launch screen: AI Image Studio. Private. No account. No cloud.", "OnDevice Image Generation 启动页：AI Image Studio。私密，无需账号，不上云。"),
    # max
    ("OD—01 · New<", "OD—01 · 新品<"),
    ("Everything OnDevice has learned, in one quiet app. Write, look, listen and create with models that stay on your phone.",
     "OnDevice 的全部积累，浓缩进一款简洁的应用。模型始终留在手机上：写作、拍照提问、语音对话、生成图像。"),
    ('aria-label="Token AI features"', 'aria-label="Token AI 功能"'),
    ("<strong>Chat</strong><span>Ask, write and work with your files. Answers stream from the model loaded on your iPhone.</span>",
     "<strong>聊天</strong><span>提问、写作、处理文件。回答由 iPhone 上的模型逐字生成。</span>"),
    ("<strong>Image studio</strong><span>Describe a picture and a local image model paints it. Nothing is uploaded.</span>",
     "<strong>图像工作室</strong><span>描述一幅画面，本地图像模型为你绘制。不上传任何内容。</span>"),
    ("<strong>Voice</strong><span>Pick a voice and talk an idea through. Speech recognition and synthesis run on device.</span>",
     "<strong>语音</strong><span>选一个声音，把想法说出来。语音识别与合成都在设备上运行。</span>"),
    ("<strong>Models</strong><span>Download, load and switch models, and see what is resident and how much space it takes.</span>",
     "<strong>模型</strong><span>下载、加载和切换模型，查看哪些常驻内存以及占用多少空间。</span>"),
    ("<strong>API server</strong><span>Share the loaded model with your Mac or scripts over a key-protected local API.</span>",
     "<strong>API 服务器</strong><span>通过受密钥保护的本地 API，把已加载的模型分享给 Mac 或脚本。</span>"),
    ('data-cap="Simulator capture"', 'data-cap="模拟器截图"'),
    ('Token AI chat with a streamed answer from Ornith 1.5 9B', 'Token AI 聊天：Ornith 1.5 9B 流式生成的回答'),
    ('Token AI image studio with a generated lakeside house', 'Token AI 图像工作室：生成的湖边小屋'),
    ('Token AI voice picker with six English voices and a Start conversation button', 'Token AI 语音选择：六种英语声音和开始对话按钮'),
    ('Token AI model manager showing a loaded 9B chat model and a SmolVLM vision model', 'Token AI 模型管理：已加载的 9B 聊天模型和 SmolVLM 视觉模型'),
    ('Token AI API server running on port 11434 with copy IP, API and key controls', 'Token AI API 服务器运行在 11434 端口，可复制 IP、API 和密钥'),
    # create
    ("OD—04 · New<", "OD—04 · 新品<"),
    ('<span class="dots">Paint with</span><span class="dots" style="color:var(--c-img)">your phone.</span>', '<span class="dots">用手机</span><span class="dots" style="color:var(--c-img)">作画。</span>'),
    ("OnDevice Image Generation runs diffusion models on the Apple silicon in your pocket. Type a prompt, pick a style and watch it render. The prompt and the picture stay on the device.",
     "OnDevice Image Generation 在你口袋里的 Apple 芯片上运行扩散模型。输入提示词，选择风格，看着画面一点点生成。提示词和图片都留在设备上。"),
    ('aria-label="Supported model families"', 'aria-label="支持的模型系列"'),
    ("<li>Image-to-image</li>", "<li>图生图</li>"),
    (">Lineup</a>", ">应用一览</a>"),
    (">How it works</a>", ">工作原理</a>"),
    ("Create privately: create beautiful images directly on your device, no cloud processing required", "私密创作：直接在设备上生成精美图像，无需云端处理"),
    # privacy
    ('<p class="label">Privacy</p>', '<p class="label">隐私</p>'),
    ("Local by default.<br>Online by choice.", "默认本地运行。<br>联网由你选择。"),
    ("Downloaded models run on your iPhone. Optional web tools, sync and local-network features make requests when you enable them.",
     "下载的模型在你的 iPhone 上运行。可选的网页工具、同步和局域网功能会在你启用后发出网络请求。"),
    ("03 / Honest</span><h3>No silent cloud</h3><p>If a model won't fit in memory, you're told. Inference never moves to a hosted endpoint quietly.",
     "03 / 坦诚</span><h3>不偷偷上云</h3><p>模型装不进内存时会明确告诉你，推理绝不会悄悄转到托管服务。"),
    ("04 / Open</span><h3>Read the code</h3><p>OnDevice Local AI Studio and LAS: Swift and SwiftUI over MLX, llama.cpp, whisper.cpp and Core ML. MIT licensed.",
     "04 / 开放</span><h3>阅读源码</h3><p>OnDevice Local AI Studio 与 LAS：基于 MLX、llama.cpp、whisper.cpp 和 Core ML 的 Swift 与 SwiftUI。MIT 许可。"),
    # api
    (">For developers<", ">开发者<"),
    ("Your iPhone<br>is the server.", "你的 iPhone<br>就是服务器。"),
    ('OnDevice LAS, and the API server in Token AI, answer standard requests on your local network. Point Cursor, scripts or agents at your phone and keep the model private.',
     'OnDevice LAS 以及 Token AI 中的 API 服务器，可在局域网内响应标准请求。让 Cursor、脚本或智能体直接连到你的手机，模型始终留在本地。'),
    ('data-done="✓ copied">copy</button>', 'data-done="✓ 已复制">复制</button>'),
    ("# placeholders, not live values", "# 示例值，请替换为你自己的"),
    ("model, chat and generate routes under <code>/api</code>", "<code>/api</code> 下的模型、聊天和生成接口"),
    ("Bearer-authenticated HTTP for a network you trust. It stops when iOS backgrounds the app; don't port-forward it.",
     "面向可信网络的 Bearer 认证 HTTP。iOS 将应用切到后台时会停止；请勿做端口转发。"),
    ("Integration guide ↗", "集成指南 ↗"),
    ('Token AI API server running on port 11434 with copy IP, API and key controls', 'Token AI API 服务器运行在 11434 端口，可复制 IP、API 和密钥'),
    # install
    # faq
    ('<p class="label">FAQ</p>', '<p class="label">常见问题</p>'),
    ("Good<br>questions.", "常见<br>问题。"),
    ('Still stuck? <a href="https://github.com/Mesutcydev/ondevice-core/issues">Open an issue</a> and we\'ll help.',
     '还有疑问？<a href="https://github.com/Mesutcydev/ondevice-core/issues">提交 issue</a>，我们来帮你。'),
    # end + footer
    ('>Support<', '>支持<'),
    ('<span class="dots">Put the model</span><span class="dots">in your pocket.</span>', '<span class="dots">把模型</span><span class="dots">装进口袋。</span>'),
    ("Four apps. Local models, with network features you choose.", "四款应用。本地模型，联网功能由你选择。"),
    ("Free AI apps that run on your iPhone. No account, no cloud by default.", "在 iPhone 上运行的免费 AI 应用。无需账号，默认不上云。"),
    ("<h2>Apps</h2>", "<h2>应用</h2>"),
    ("<h2>Developers</h2>", "<h2>开发者</h2>"),
    ("<h2>Project</h2>", "<h2>项目</h2>"),
    (">Agent integration<", ">智能体集成<"),
    (">Architecture<", ">架构<"),
    (">Reusable components<", ">可复用组件<"),
    (">Releases<", ">发布<"),
    (">Token AI privacy policy<", ">Token AI 隐私政策<"),
    (">Security<", ">安全<"),
    ("Screens are iPhone Simulator captures; physical-device performance varies with model size and memory. Model weights are not distributed with these apps and keep their own licences. Apple, iPhone, iPad and Mac are trademarks of Apple Inc. OnDevice is an independent project, not affiliated with or endorsed by Apple. Original code of OnDevice Local AI Studio and LAS is MIT licensed.",
     "截图为 iPhone 模拟器中的画面；真机性能因模型大小和内存而异。模型权重不随应用分发，并遵循各自的许可。Apple、iPhone、iPad 和 Mac 是 Apple Inc. 的商标。OnDevice 是独立项目，与 Apple 无关联，也未获其认可。OnDevice Local AI Studio 和 LAS 的原创代码采用 MIT 许可。"),
]


# App Store availability copy, shared by generated locales.
TR += [
    ('>Availability</a>', '>Yayın durumu</a>'),
    ('App Store coming soon', 'Yakında App Store’da'),
    ('<dt>Availability</dt>', '<dt>Yayın durumu</dt>'),
    ('>Get on the App Store<', '>App Store’dan indirin<'),
    ('<p class="label">Availability</p>', '<p class="label">Yayın durumu</p>'),
    ('Two on the App Store.<br>One to sideload.', 'İkisi App Store’da.<br>Biri sideload ile.'),
    ('Token AI and OnDevice Local AI Studio are free on the App Store. OnDevice LAS ships only as a sideload build, and OnDevice Image Generation is still waiting for its App Store release.', 'Token AI ve OnDevice Local AI Studio App Store’da ücretsiz. OnDevice LAS yalnızca sideload derlemesi olarak sunuluyor; OnDevice Image Generation ise hâlâ App Store’da yayınlanmayı bekliyor.'),
    ('Get it on the App Store', 'App Store’dan indirin'),
    ('Install <a href="https://apps.apple.com/app/token-local-ai-studio/id6774354746">Token AI</a> (iOS 27) or <a href="https://apps.apple.com/app/ondevice-local-ai-studio/id6770114399">OnDevice Local AI Studio</a> (iOS 18). Both are free.', 'App Store’dan kurun: <a href="https://apps.apple.com/app/token-local-ai-studio/id6774354746">Token AI</a> (iOS 27) ya da <a href="https://apps.apple.com/app/ondevice-local-ai-studio/id6770114399">OnDevice Local AI Studio</a> (iOS 18). İkisi de ücretsiz.'),
    ('Sideload LAS', 'LAS için sideload'),
    ('OnDevice LAS ships only as a sideload build. Download the <a href="https://github.com/Mesutcydev/ios-local-llm/releases/download/sideload-3.2.6-146/OnDeviceLAS-sideload-entitled-3.2.6-146.ipa">IPA</a>, sign it with AltStore, SideStore or ForgeSign and keep the <code>increased-memory-limit</code> entitlement so large models can load.', 'OnDevice LAS yalnızca sideload derlemesi olarak sunulur. <a href="https://github.com/Mesutcydev/ios-local-llm/releases/download/sideload-3.2.6-146/OnDeviceLAS-sideload-entitled-3.2.6-146.ipa">IPA dosyasını</a> indirin, AltStore, SideStore ya da ForgeSign ile imzalayın ve büyük modellerin yüklenebilmesi için <code>increased-memory-limit</code> yetkisini koruyun.'),
    ('Get a model, go offline', 'Modeli indirin, internetsiz kullanın'),
    ('Once installed, download a model that fits your phone and load it. Then switch on airplane mode and keep going.', 'Kurulumdan sonra telefonunuza uyan bir modeli indirip yükleyin. Ardından uçak modunu açın ve devam edin.'),
]

ZH += [
    ('>Availability</a>', '>上架状态</a>'),
    ('App Store coming soon', '即将上架 App Store'),
    ('<dt>Availability</dt>', '<dt>上架状态</dt>'),
    ('>Get on the App Store<', '>在 App Store 下载<'),
    ('<p class="label">Availability</p>', '<p class="label">上架状态</p>'),
    ('Two on the App Store.<br>One to sideload.', '两款已上架 App Store，<br>一款仅限侧载。'),
    ('Token AI and OnDevice Local AI Studio are free on the App Store. OnDevice LAS ships only as a sideload build, and OnDevice Image Generation is still waiting for its App Store release.', 'Token AI 和 OnDevice Local AI Studio 已在 App Store 免费提供。OnDevice LAS 仅提供侧载版本，OnDevice Image Generation 仍在等待 App Store 上架。'),
    ('Get it on the App Store', '从 App Store 下载'),
    ('Install <a href="https://apps.apple.com/app/token-local-ai-studio/id6774354746">Token AI</a> (iOS 27) or <a href="https://apps.apple.com/app/ondevice-local-ai-studio/id6770114399">OnDevice Local AI Studio</a> (iOS 18). Both are free.', '安装 <a href="https://apps.apple.com/app/token-local-ai-studio/id6774354746">Token AI</a>（iOS 27）或 <a href="https://apps.apple.com/app/ondevice-local-ai-studio/id6770114399">OnDevice Local AI Studio</a>（iOS 18），两款均免费。'),
    ('Sideload LAS', '侧载 LAS'),
    ('OnDevice LAS ships only as a sideload build. Download the <a href="https://github.com/Mesutcydev/ios-local-llm/releases/download/sideload-3.2.6-146/OnDeviceLAS-sideload-entitled-3.2.6-146.ipa">IPA</a>, sign it with AltStore, SideStore or ForgeSign and keep the <code>increased-memory-limit</code> entitlement so large models can load.', 'OnDevice LAS 仅提供侧载版本。下载 <a href="https://github.com/Mesutcydev/ios-local-llm/releases/download/sideload-3.2.6-146/OnDeviceLAS-sideload-entitled-3.2.6-146.ipa">IPA</a>，用 AltStore、SideStore 或 ForgeSign 签名，并保留 <code>increased-memory-limit</code> 权限，以便加载大模型。'),
    ('Get a model, go offline', '下载模型，离线使用'),
    ('Once installed, download a model that fits your phone and load it. Then switch on airplane mode and keep going.', '安装后，下载适合你手机的模型并加载。然后打开飞行模式，继续使用。'),
]

# App Store lineup (2026-11): Token AI and Local AI Studio live, LAS sideload only.
TR += [
    ('<span class="chip">On the App Store</span>', '<span class="chip">App Store’da</span>'),
    ('Formerly OnDevice Max. ', 'Eski adıyla OnDevice Max. '),
    ('<span class="chip">Sideload only</span>', '<span class="chip">Yalnızca sideload</span>'),
    ('<dd>Sideload build</dd>', '<dd>Sideload derlemesi</dd>'),
    ('<dt>Build</dt>', '<dt>Derleme</dt>'),
    ('>Download IPA<', '>IPA’yı indirin<'),
]

ZH += [
    ('<span class="chip">On the App Store</span>', '<span class="chip">已上架 App Store</span>'),
    ('Formerly OnDevice Max. ', '原名 OnDevice Max。'),
    ('<span class="chip">Sideload only</span>', '<span class="chip">仅限侧载</span>'),
    ('<dd>Sideload build</dd>', '<dd>侧载版本</dd>'),
    ('<dt>Build</dt>', '<dt>版本号</dt>'),
    ('>Download IPA<', '>下载 IPA<'),
]


# Product pages and guide links
TR += [
    ('Downloaded models process your prompts on your iPhone when you use local chat.', 'Yerel sohbeti kullandığınızda, indirdiğiniz modeller istemlerinizi iPhone’unuzda işler.'),
    ('Local chat works without an OnDevice account. Optional services may require their own credentials.', 'Yerel sohbet için OnDevice hesabı gerekmez. İsteğe bağlı hizmetler kendi kimlik bilgilerini isteyebilir.'),
    ('Local chat with a downloaded model processes prompts on your iPhone. Optional web tools and external model providers can receive content you choose to send. iCloud sync and paired Mac tools also use the network when enabled.', 'İndirilmiş bir modelle yerel sohbet, istemlerinizi iPhone’unuzda işler. İsteğe bağlı web araçları ve harici model sağlayıcıları, göndermeyi seçtiğiniz içeriği alabilir. iCloud eşzamanlama ve eşleştirilmiş Mac araçları da etkinleştirildiğinde ağı kullanır.'),
    ('Install Token AI (iOS 27+) or OnDevice Local AI Studio (iOS 18+), then download a compatible local model over Wi-Fi. Try Qwen3 0.6B for a smaller first download. Once loaded, the model can answer in airplane mode.', 'Token AI’ı (iOS 27+) veya OnDevice Local AI Studio’yu (iOS 18+) kurup Wi-Fi üzerinden uyumlu bir yerel model indirin. Daha küçük bir ilk indirme için Qwen3 0.6B’yi deneyin. Model yüklendikten sonra uçak modunda da yanıt verebilir.'),
    ('Explore Token AI', 'Token AI’ı keşfedin (İngilizce)'),
    ('Explore Local AI Studio', 'Local AI Studio’yu keşfedin (İngilizce)'),
    ('Explore the iPhone local API', 'iPhone yerel API’sini keşfedin (İngilizce)'),
    ('Offline LLM setup guide', 'Çevrimdışı LLM kurulum rehberi (İngilizce)'),
    ('01 / Local</span><h3>Runs on device', '01 / Yerel</span><h3>Cihazda çalışır'),
    ('02 / Private</span><h3>No account', '02 / Özel</span><h3>Hesap yok'),
]

ZH += [
    ('Downloaded models process your prompts on your iPhone when you use local chat.', '使用本地聊天时，下载的模型会在你的 iPhone 上处理提示词。'),
    ('Local chat works without an OnDevice account. Optional services may require their own credentials.', '本地聊天无需 OnDevice 账户。可选服务可能需要各自的登录凭据。'),
    ('Local chat with a downloaded model processes prompts on your iPhone. Optional web tools and external model providers can receive content you choose to send. iCloud sync and paired Mac tools also use the network when enabled.', '使用已下载模型进行本地聊天时，提示词在 iPhone 上处理。可选的网页工具和外部模型提供方可以接收你选择发送的内容。iCloud 同步和配对的 Mac 工具在启用时也会使用网络。'),
    ('Install Token AI (iOS 27+) or OnDevice Local AI Studio (iOS 18+), then download a compatible local model over Wi-Fi. Try Qwen3 0.6B for a smaller first download. Once loaded, the model can answer in airplane mode.', '安装 Token AI（iOS 27+）或 OnDevice Local AI Studio（iOS 18+），再通过 Wi-Fi 下载兼容的本地模型。首次下载可试用体积更小的 Qwen3 0.6B。加载后，模型可以在飞行模式下回答问题。'),
    ('Explore Token AI', '了解 Token AI（英语）'),
    ('Explore Local AI Studio', '了解 Local AI Studio（英语）'),
    ('Explore the iPhone local API', '了解 iPhone 本地 API（英语）'),
    ('Offline LLM setup guide', '离线大模型设置指南（英语）'),
    ('01 / Local</span><h3>Runs on device', '01 / 本地</span><h3>在设备上运行'),
    ('02 / Private</span><h3>No account', '02 / 隐私</span><h3>无需账户'),
]


# Featured apps
TR += [
    ('<p class="label">Featured apps</p>', '<p class="label">Öne çıkan uygulamalar</p>'),
    ('Built an app that<br>runs on device?', 'Cihazda çalışan bir<br>uygulama mı yaptınız?'),
    ('We feature iPhone apps that run AI on the device. Send a short note about yours, and if it fits, it could appear here on ondevice.fun.',
     'Yapay zekâyı cihazda çalıştıran iPhone uygulamalarını öne çıkarıyoruz. Uygulamanızı kısaca anlatan bir not gönderin; uygun olursa burada, ondevice.fun’da yer alabilir.'),
    ('>Get your app featured</a>', '>Uygulamanızı öne çıkarın</a>'),
    ('aria-label="What to include"', 'aria-label="Neler eklenmeli"'),
    ('<b>App</b><span>Its name and an App Store or download link</span>', '<b>Uygulama</b><span>Adı ve App Store ya da indirme bağlantısı</span>'),
    ('<b>On device</b><span>What runs locally, and which models it uses</span>', '<b>Cihazda</b><span>Neyin yerelde çalıştığı ve hangi modelleri kullandığı</span>'),
    ('<b>Screens</b><span>A few screenshots or a short video</span>', '<b>Ekranlar</b><span>Birkaç ekran görüntüsü veya kısa bir video</span>'),
    ('Opens your email app with the subject filled in.', 'E-posta uygulamanızı, konu satırı doldurulmuş olarak açar.'),
]

ZH += [
    ('<p class="label">Featured apps</p>', '<p class="label">精选应用</p>'),
    ('Built an app that<br>runs on device?', '做了一款<br>在设备上运行的应用？'),
    ('We feature iPhone apps that run AI on the device. Send a short note about yours, and if it fits, it could appear here on ondevice.fun.',
     '我们会推荐在 iPhone 本地运行 AI 的应用。发一封邮件简单介绍你的应用，合适的话，它可能会出现在 ondevice.fun 上。'),
    ('>Get your app featured</a>', '>让你的应用上精选</a>'),
    ('aria-label="What to include"', 'aria-label="邮件中请包含"'),
    ('<b>App</b><span>Its name and an App Store or download link</span>', '<b>应用</b><span>应用名称及 App Store 或下载链接</span>'),
    ('<b>On device</b><span>What runs locally, and which models it uses</span>', '<b>本地</b><span>哪些功能在本地运行，使用了哪些模型</span>'),
    ('<b>Screens</b><span>A few screenshots or a short video</span>', '<b>截图</b><span>几张截图或一段短视频</span>'),
    ('Opens your email app with the subject filled in.', '将打开你的邮件应用，并已填好主题。'),
]


def build(code, pairs):
    s = (ROOT / "index.html").read_text()
    missing = [en for en, _ in pairs if en not in s]
    if missing:
        sys.exit(f"{code}: English source changed, update i18n.py for:\n  " + "\n  ".join(missing))
    # longest first, so a phrase nested inside a longer one can't pre-empt it
    for en, tr in sorted(pairs, key=lambda p: -len(p[0])):
        s = s.replace(en, tr)
    out = ROOT / code / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(s)
    print(f"wrote {out.relative_to(ROOT.parent)}")


if __name__ == "__main__":
    build("tr", TR)
    build("zh", ZH)
