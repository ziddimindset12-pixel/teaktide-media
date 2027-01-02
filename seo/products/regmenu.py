import os,re,html
T={
'en':('Registration','Become our global partner','For sourcing and buying firms outside India','Register as a supplier','For manufacturers and exporters in India','Buying from India? No registration needed.','Send an enquiry →'),
'de':('Registrierung','Globaler Partner werden','Für Einkaufs- und Sourcing-Firmen außerhalb Indiens','Als Lieferant registrieren','Für Hersteller und Exporteure in Indien','Sie kaufen in Indien ein? Keine Registrierung nötig.','Anfrage senden →'),
'fr':('Inscription','Devenir partenaire international',"Pour les sociétés de sourcing et d'achat hors d'Inde",'S\u2019inscrire comme fournisseur','Pour les fabricants et exportateurs en Inde','Vous achetez en Inde\u00a0? Aucune inscription nécessaire.','Envoyer une demande →'),
'es':('Registro','Hágase socio global','Para empresas de abastecimiento y compras fuera de la India','Regístrese como proveedor','Para fabricantes y exportadores en la India','¿Compra en la India? No necesita registrarse.','Envíe una consulta →'),
'it':('Registrazione','Diventa nostro partner globale',"Per società di sourcing e acquisto fuori dall'India",'Registrati come fornitore','Per produttori ed esportatori in India',"Compri dall'India? Nessuna registrazione necessaria.",'Invia una richiesta →'),
'pt':('Registo','Seja nosso parceiro global','Para empresas de sourcing e compras fora da Índia','Registe-se como fornecedor','Para fabricantes e exportadores na Índia','Compra na Índia? Não precisa de registo.','Envie um pedido →'),
'nl':('Aanmelden','Word onze wereldwijde partner','Voor inkoop- en sourcingbedrijven buiten India','Aanmelden als leverancier','Voor fabrikanten en exporteurs in India','Koopt u in India in? Aanmelden is niet nodig.','Stuur een aanvraag →'),
'pl':('Rejestracja','Zostań naszym partnerem','Dla firm zakupowych i sourcingowych spoza Indii','Zarejestruj się jako dostawca','Dla producentów i eksporterów w Indiach','Kupujesz w Indiach? Rejestracja nie jest potrzebna.','Wyślij zapytanie →'),
'ja':('登録','グローバルパートナーになる','インド国外の調達・バイイング会社向け','サプライヤー登録','インドのメーカー・輸出業者向け','インドから仕入れたい方は登録不要です。','お問い合わせ →'),
'ko':('등록','글로벌 파트너 되기','인도 외 소싱·구매 대행사 대상','공급업체로 등록','인도 제조업체·수출업체 대상','인도에서 구매하시나요? 등록은 필요 없습니다.','문의 보내기 →'),
'ar':('التسجيل','كن شريكنا العالمي','لشركات التوريد والشراء خارج الهند','سجّل كمورد','للمصنّعين والمصدّرين في الهند','تشتري من الهند؟ لا حاجة للتسجيل.','أرسل طلبك ←'),
}
def items(t,cur):
    c=lambda p:' aria-current="page"' if cur==p else ''
    return ('<a class="rg" href="/partner-program/"%s><b>%s</b><span>%s</span></a>'%(c('pp'),t[1],t[2])+
            '<a class="rg" href="/supplier-registration/"%s><b>%s</b><span>%s</span></a>'%(c('sr'),t[3],t[4])+
            '<a class="rg rg-buyer" href="/contact/"><span>%s</span><b>%s</b></a>'%(t[5],t[6]))
n=0
for root,d,fs in os.walk('.'):
    if '.git' in root or root.startswith('./build'): continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(root,f); s=open(p,encoding='utf-8').read(); o=s
        if 'class="nav-dd' not in s or 'reg-dd' in s: continue
        m=re.search(r'<html[^>]*lang="([a-z]{2})',s); L=m.group(1) if m and m.group(1) in T else 'en'; t=T[L]
        cur='pp' if root.endswith('partner-program') else 'sr' if root.endswith('supplier-registration') else ''
        on=' tk-on' if cur else ''
        # desktop
        i=s.find('<nav class="main"'); j=s.find('</nav>',i); nav=s[i:j]
        nav=re.sub(r'\n\s*<a href="/supplier-registration/"[^>]*>[^<]*</a>','',nav)
        nav,k=re.subn(r'<a href="/partner-program/"[^>]*>[^<]*</a>','<details class="nav-dd reg-dd%s"><summary>%s</summary><div class="nav-dd-menu">%s</div></details>'%(on,t[0],items(t,cur)),nav,count=1)
        s=s[:i]+nav+s[j:]
        # mobile
        k0=s.find('id="mobile-nav"'); e=s.find('</nav>',k0) if s.find('</nav>',k0)>0 else len(s)
        e=s.find('\n    </div>',s.find('</details>',k0))
        mob=s[k0:e]
        mob=re.sub(r'\n\s*<a href="/supplier-registration/"[^>]*>[^<]*</a>','',mob)
        mob=re.sub(r'<a href="/partner-program/"[^>]*>[^<]*</a>','<details class="m-dd reg-dd"><summary>%s</summary><div class="m-dd-menu">%s</div></details>'%(t[0],items(t,cur)),mob,count=1)
        s=s[:k0]+mob+s[e:]
        if s!=o: open(p,'w',encoding='utf-8').write(s); n+=1
print(n)
