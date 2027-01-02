import glob, os
SITE='/home/claude/site'
T={
'de':dict(h="Bereit, in Indien einzukaufen?",p="Senden Sie uns Ihre Anfrage. Wir antworten innerhalb eines Werktags.",q="Angebot anfragen",rate="★ Bewerten",visit="Wie war Ihr Besuch? 🙂",tap="Wählen Sie einen Stern und sagen Sie uns: Haben Sie gefunden, was Sie gesucht haben?",yes="👍 Ja",no="👎 Noch nicht",send="Feedback senden",worked="Mit uns gearbeitet? <b>Bewerten Sie uns bei Google</b> ↗",how="Wie machen wir uns?",help="Ihre Bewertung hilft uns, Einkäufern besser zu helfen.",rev="★ Bei Google bewerten",share="Feedback geben"),
'fr':dict(h="Prêt à vous approvisionner en Inde ?",p="Envoyez-nous votre besoin. Nous répondons sous un jour ouvré.",q="Demander un devis",rate="★ Votre avis",visit="Comment s'est passée votre visite ? 🙂",tap="Choisissez une étoile et dites-nous si vous avez trouvé ce que vous cherchiez.",yes="👍 Oui",no="👎 Pas encore",send="Envoyer",worked="Vous avez travaillé avec nous ? <b>Laissez un avis Google</b> ↗",how="Votre avis compte",help="Votre note nous aide à mieux servir les acheteurs.",rev="★ Avis Google",share="Donner votre avis"),
'it':dict(h="Pronti ad acquistare in India?",p="Inviateci la vostra richiesta. Rispondiamo entro un giorno lavorativo.",q="Richiedi un preventivo",rate="★ Valutaci",visit="Com'è andata la visita? 🙂",tap="Scegliete una stella e diteci se avete trovato ciò che cercavate.",yes="👍 Sì",no="👎 Non ancora",send="Invia feedback",worked="Avete lavorato con noi? <b>Recensiteci su Google</b> ↗",how="Come stiamo andando?",help="La vostra valutazione ci aiuta a servire meglio gli acquirenti.",rev="★ Recensione Google",share="Lascia un feedback"),
'es':dict(h="¿Listo para comprar en la India?",p="Envíenos su requerimiento. Respondemos en un día hábil.",q="Solicitar cotización",rate="★ Valórenos",visit="¿Qué tal su visita? 🙂",tap="Elija una estrella y díganos si encontró lo que buscaba.",yes="👍 Sí",no="👎 Todavía no",send="Enviar opinión",worked="¿Ha trabajado con nosotros? <b>Déjenos una reseña en Google</b> ↗",how="¿Cómo lo estamos haciendo?",help="Su valoración nos ayuda a atender mejor a los compradores.",rev="★ Reseña en Google",share="Dar su opinión"),
'nl':dict(h="Klaar om in India in te kopen?",p="Stuur ons uw aanvraag. We reageren binnen één werkdag.",q="Offerte aanvragen",rate="★ Beoordeel ons",visit="Hoe was uw bezoek? 🙂",tap="Kies een ster en laat ons weten of u hebt gevonden wat u zocht.",yes="👍 Ja",no="👎 Nog niet",send="Feedback versturen",worked="Met ons gewerkt? <b>Beoordeel ons op Google</b> ↗",how="Hoe doen we het?",help="Uw beoordeling helpt ons kopers beter te helpen.",rev="★ Google-review",share="Feedback geven"),
'pl':dict(h="Gotowi na zakupy w Indiach?",p="Wyślij nam swoje zapytanie. Odpowiadamy w ciągu jednego dnia roboczego.",q="Zapytaj o wycenę",rate="★ Oceń nas",visit="Jak oceniasz wizytę? 🙂",tap="Wybierz gwiazdkę i powiedz nam, czy znalazłeś to, czego szukałeś.",yes="👍 Tak",no="👎 Jeszcze nie",send="Wyślij opinię",worked="Współpracowałeś z nami? <b>Oceń nas w Google</b> ↗",how="Jak nam idzie?",help="Twoja ocena pomaga nam lepiej obsługiwać kupujących.",rev="★ Opinia w Google",share="Podziel się opinią"),
'pt':dict(h="Pronto para comprar na Índia?",p="Envie-nos o seu pedido. Respondemos em até um dia útil.",q="Pedir orçamento",rate="★ Avalie-nos",visit="Como foi a sua visita? 🙂",tap="Escolha uma estrela e diga-nos se encontrou o que procurava.",yes="👍 Sim",no="👎 Ainda não",send="Enviar opinião",worked="Trabalhou connosco? <b>Avalie-nos no Google</b> ↗",how="Como estamos a ir?",help="A sua avaliação ajuda-nos a servir melhor os compradores.",rev="★ Avaliação no Google",share="Dar opinião"),
'ar':dict(h="هل أنت مستعد للاستيراد من الهند؟",p="أرسل لنا طلبك، ونرد خلال يوم عمل واحد.",q="اطلب عرض سعر",rate="★ قيّمنا",visit="كيف كانت زيارتك؟ 🙂",tap="اختر نجمة وأخبرنا: هل وجدت ما تبحث عنه؟",yes="👍 نعم",no="👎 ليس بعد",send="إرسال الرأي",worked="تعاملت معنا؟ <b>قيّمنا على Google</b> ↗",how="ما رأيك بخدمتنا؟",help="تقييمك يساعدنا على خدمة المشترين بشكل أفضل.",rev="★ قيّمنا على Google",share="شاركنا رأيك"),
'ja':dict(h="インドからの調達を始めませんか？",p="ご要望をお送りください。1営業日以内にご返信します。",q="見積もりを依頼",rate="★ 評価する",visit="ご訪問はいかがでしたか？ 🙂",tap="星を選び、お探しの情報が見つかったか教えてください。",yes="👍 はい",no="👎 まだです",send="送信",worked="ご利用いただきましたか？ <b>Googleでレビュー</b> ↗",how="ご意見をお聞かせください",help="評価はバイヤーの皆様へのサービス向上に役立ちます。",rev="★ Googleでレビュー",share="ご意見を送る"),
'ko':dict(h="인도에서 소싱을 시작하시겠습니까?",p="요청 사항을 보내 주세요. 영업일 기준 1일 이내에 답변드립니다.",q="견적 요청",rate="★ 평가하기",visit="방문은 어떠셨나요? 🙂",tap="별을 선택하고 원하시던 정보를 찾으셨는지 알려 주세요.",yes="👍 예",no="👎 아직요",send="의견 보내기",worked="함께 일해 보셨나요? <b>Google 리뷰 남기기</b> ↗",how="저희 서비스는 어떠신가요?",help="평가는 바이어 서비스 개선에 도움이 됩니다.",rev="★ Google 리뷰",share="의견 남기기"),
}
EN=dict(h='<h2>Ready to source from India?</h2>',p='<p>Send your requirement. We reply within one business day.</p>',q='href="/contact/">Get a quote</a>',
rate='>★ Rate us</button>',visit='<h4>How was your visit? 🙂</h4>',tap='<p>Tap a star, then tell us: did you find what you were looking for?</p>',
yes='data-v="yes">👍 Yes</button>',no='data-v="no">👎 Not yet</button>',send='id="fbSend" type="button">Send feedback</button>',
worked='rel="noopener">Worked with us? <b>Review us on Google</b> ↗</a>',how='<h3>How are we doing?</h3>',help='<p>Your rating and feedback help us serve buyers better.</p>',
rev='rel="noopener">★ Review us on Google</a>',share='onclick="ttOpenFeedback()">Share feedback</button>')
def new(k,v):
    o=EN[k]
    m={'h':f'<h2>{v}</h2>','p':f'<p>{v}</p>','q':f'href="/contact/">{v}</a>','rate':f'>{v}</button>','visit':f'<h4>{v}</h4>','tap':f'<p>{v}</p>',
       'yes':f'data-v="yes">{v}</button>','no':f'data-v="no">{v}</button>','send':f'id="fbSend" type="button">{v}</button>','worked':f'rel="noopener">{v}</a>',
       'how':f'<h3>{v}</h3>','help':f'<p>{v}</p>','rev':f'rel="noopener">{v}</a>','share':f'onclick="ttOpenFeedback()">{v}</button>'}
    return m[k]
tot=0
for lang,tr in T.items():
    for f in glob.glob(f'{SITE}/{lang}/**/index.html',recursive=True):
        s=open(f).read(); o=s
        for k,v in tr.items():
            if k=='q':
                a=s.find('<section class="cta-band"'); b=s.find('</section>',a)
                if a>=0: s=s[:a]+s[a:b].replace(EN['q'],new(k,v))+s[b:]
            else:
                s=s.replace(EN[k],new(k,v))
        if s!=o: open(f,'w').write(s); tot+=1
print('files changed',tot)
