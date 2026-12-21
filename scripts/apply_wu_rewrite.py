#!/usr/bin/env python3
"""Replace wu_q / wu_a in raw/translations.json with rewritten 播音體 ngven."""

from __future__ import annotations

import json
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
SIDECAR = BOOK / "raw" / "translations.json"

WU = {
    1: (
        "non zon le m meq taeq sa nyin kaon ku gheq pi miq , kaon peq ngu thin .",
        "veq kaon . pi miq zy veq kaon , kaon chiq le zeu veq zy pi miq tseq .",
    ),
    2: (
        "non gheq wu ngiu pu in thi keu keu , yi cin yeu da ke gheq zy kan piau zy veq zy ? pi zy sa zen kuaon khe sy faq piau con phin taeq zan phin gheq pu in thi ven tsan ?",
        "wu ngiu pu in thi veq zy ngu keu keu gheq , ngu tsy zy tshan iu keu keu gheq nyin , taeq yi ze te nga faq shin gheq nyin . pu in thi keu keu da iaq sy iu 2009 nyie , 10 nyie gho le , ngiu faq thi shi taeq keu zy faq yi cin keu keu teq tsho veq tu tseq . con phin , zan phin , koq con ven thi tu sy ku . yi ze tsy iau gheq cin liq zy pian sia cian min hoe wu zy dian , tse iau hua wu siau zy gheq zy in , taeq din ji faq pu wu ngiu pu in thi ngiu faq taeq sia tsoq tsy tau , peq ken tu gheq nyin khu yi tsiq tshoq taeq ghoq ziq wu ngiu pu in thi .",
    ),
    3: (
        "non su tsin li gheq wu ngiu pu in thi ngiu faq zy vi , tsy iau syq ion gheq di ciu zy sa ? tsian le khu yi ke ve tau tsin keq wu ngiu ciu zy veq zy ?",
        "cin pun zaon syq ion iu wu ngiu , hue ngiu tu su di ciu , zy ghe ke nan poq wu da kua ka gho gheq ngiu faq keu keu . theu ku keu keu , zon shin su li hoe zy ciu koq ngiu yin gheq ngiu faq maq loq , thon shiau wu ngiu pu in thi ngiu faq gheq nyin , zen tsy khu yi ze keq keq ci tshu zaon paon zu lau sian ngiu , we ton ngiu , koe ngiu , ciau liau ngiu , zen tsy hoe ngiu phu thon gho , tsin ghin kau ke ngiu faq keu keu . di nga gho , hoe ngiu phu thon gho siau iau nyin cin nyin miq gheq ngiu faq su li , veq zen keq men ngiu yin te faq ghoq , zen ghoq , tsiq ghoq , ciq zy zen khu ghoq nyin cieu zy yeu tsan nge gheq .",
    ),
    4: (
        "non lau khu yi tshan syq iq gho gue ton he ven min ciu gheq ke nyian zy veq zy , da ke pau kuaq sa di faon ?",
        "se zen ngu veq shi hue ion zy ku yi le keq keq zy , dan zy zeu tau ton con koq ye nge ghon lieu , heq zau , de uae non lieu , te ma non lieu gheq ci tsiq shin in shian , ton he zy ku yi le zeu zy iq diau yeu zy ghe gheq he zaon kau soq kon lu . yi lian shi gheq zy : sae ton poe tau , liau ton poe tau , nyiq pun liq tau , zau shian poe tau kau kiu li , shin lau , paq tsi , tshon zin lieu jieu , de uae yi tseu , fi liq pin liu son .\n\nkeq shin di ciu gheq mau iq ciu tian keu zin gheq maon loq , tsy sau ze 4 sy ci tshu zeu zin shin tseq . mau iq con zaq jiq gheq veq tsy , nyin yoen kau waon , ta le ven hua , ven min gheq sian hu in shian . weq ji zy zeu tau ton ia da loq tsin jiu in shian sian te ken zaq gheq nyiq pun , shin lau , paq tsi , yi tseu , liu son , taeq wu yoq gheq kuae shi ken we cin miq .\n\nzon 4 sy ci gheu poe iq tau 10 sy ci meq , zy yeu iq thau tsin zy , cin tsi thi shi sian te doq liq gheq ion tsoq , pin tshia tsoq ion tau yi zaon koq faon . 11 sy ci tau 14 sy ci , in we son di koq , nyoe di koq shian gheu te yoen ian ghaon he mau iq gheq tsy yoen , keq tson kuae shi teq tau cia jian , shian yeu nan son zy ji gheq son nyiq mau iq , gheu yeu nyoe di koq gheq sy ka mau iq , tu zy gue ton he ven min ciu gheq tin fon zy ji . tsy gheu yeu zin tsoe se , tsin tau min di koq zian ji tsin ghu tshiq gho shi ian gheu , zy iq keq zan daq jin 600 nyie gheq man zan gheq he cin ji , gue ton he ven min jiq zen r zy , sau lian ven min kau lieu gheq se phian , pe wu yoq vu tsaon sy mau saon , min tsin fu ciun , shi phu ghu saon thon ku ion ciun , nyiq pun nan pu tsu vae sian hu kan gheq koq liq su ku siaq , tsin zan gheq da vae we gheq kau lieu pe min di koq gheq tsin tshaq koe zau , zeq tsy tshin di koq zy ji jian mian con tsy .",
    ),
    5: (
        "non na nen khoe de ghaon tseu gho gheq iq shin kuoe gho doq tsin ?",
        "keq keq ven di theq khon vae tseq , hen nae we teq . zy men ngu ghaon tseu gho gheq shin zin maq loq niq ? ghaq zy men ngu te ghaon tseu gho ta yeu kuoe gho doq tsin gheq the du ? zy ku zy gheu tse , ngu tsy shian kaon , ji zeq wu yoq lau fu zin gheq kheu ngiu tu kuoe , zy zeq su baq zy leq wu ngiu chian diau , pun sin zeu zy kuoe gho ngiu faq , veq pi ghaon tseu gho gheq kuoe gho doq tsin iau sau tau sa di faon chi .",
    ),
    6: (
        "kaon we kuoe gho zy veq zy kuoe gho hua gheq wu ngiu ?",
        "keq keq ngu veq koe ha chin tian . kaon we kuoe gho ne pu tsha yi du leq he . iau fen phian thau len , taeq wu ngiu tse tsiq jin gheq zy we ton ngiu thon the phian , kon shian he lian zy we ziq , taeq pu ven poq wu ngiu faq piau ci .",
    ),
    7: (
        "non shiau teq yeu sa nyin shi thon di sia ku wu yoq koq sy zy veq zy ? zy ku m meq , ngu ta son ze jian ne shian nyi din iq ven tshu kau . in we ze su ghoq tshian , ji kan nyiu tau ven di , we ci zoq ze tshy chu shian non faq men .",
        "wu ngiu kon tson ghau yeu nyin ze ken shin . zy ku ze jian ne , cian nyi min koe ne ion , ghaq zy veq iau kon pu gheq hau .\n\nsia sy shian iau chiq liq liq sy kuoe , keu keu wu yoq sy tshe ion gheq liq sy kuoe , cian nyi tshan khau UK gheq liq sy keu keu kuoe . in we wu yoq taeq UK fi zan le zy , don ian tu zy yeu sau su nyoe zy min , liq sy zaon peq ton di yi vu liq , poe vu liq faon syq tshian zeq gheq yi min , zen zen ciau tshoq diaq gheq zin gheq ven min thi ; don ian ze chiq shian ven din gheq ven hua , ven min doq tsy gheu , wu yoq zy nan son yi gheu , UK zy nau man tsin foq tse tsin zeq yi gheu , tu m meq cin liq ku fu ti tsheu shin gheq da ghau ciq , tsoe tsen , ven ioq in ji gheq nyin kheu miq ziq , nyin kheu tsy woe , ji ne pu pi kau hau di ion gheq chiq iq thau doq jiu zy sin doq tian , peq don iu tseu pian di ciu gheq ngiu yin , ven hua , fon zoq , ciq kon saon tshae nyiq keu zeu .",
    ),
    8: (
        "zaon he zy ciu gho yi cin vu faq chian cieu , khu yi zon son kaon , ka din , phu ton , zon min ten di yeu zae lieu nyoe sen zy we ngiu faq gheq di faon , zon shin keu keu chiq iq thau zy veq zy ? keq shin ciau yoe , sa di faon gheq ngiu faq piau ci zy we pau zen tse woe zin ?",
        "zaon he zy ciu gho pun sin ze shin zin ku zin con zeu zy iq tson lae chin kuoe gho . in we pun sin zeu m meq piau tsen , ngiu faq thi shi yeu tu zy kuoe gho iq maq , cin pun zaon m meq paq faq cin cieu , faon tau ngu tsy nyie zian a cieu veq le . zaon he ciau yoe ngiu faq piau ci pau lieu gheq tu ghaq khu yi , doq biq zy son kaon , yeu hen tu nyiq shin gheq don pau ze tsin li taeq ci loq ngiu faq , zy we , pau lieu tseq da lian gheq ven shian ci tse .",
    ),
    9: (
        "ngu shiau teq wu ngiu siau zy taeq non laq keu keu gheq wu ngiu su mian ngiu zy lian we zy , su mian ngiu taeq ngiu yin gheq sy we , yoen yoen pi piau in zy in zon iau . dan zy , ze non laq doe wu keu keu gheq wu ngiu zy dian taeq sia tsoq tsy nae zaon veq chiq lu tsy zian , da pu ven gheq nyin tu zy wu ngiu tshu ghoq tse meq ? ken ghu , yi ze lian wu ngiu gheq faq in chian diau tu tsin ze pe kuoe gho tsy woe . ven di le tseq : na shin pe non nyin we kuoe gho zin ven jiq kau gheq wu ngiu faon yin , ia zeu zy zin li deu gheq , keq shin wu ngiu faon yin gheq tsoq phin , phi zy ku chiq ghaq in phian , zeq teq pe piau zaon wu ngiu siau zy gheq zy moq zy veq zy ?",
        "sy ion wu siau zy zin zoq ku nyin zy yeu , tsy iau non khe shin , khu yi ion le piau tsy zen ghu ngiu yin gheq faq in . nyin faq iPhone ngan thi gheq nyin , tson veq nen kue din sy ion tse kaon piq shiu zeq ke ion , veq nen zeq ke ion meq ?",
    ),
    10: (
        "tshin men yi ghin zon sy yoen son thi ke gheq siau zy , tsy tsoq tse zon lin tau woe zin , zon kon hua ci ho zy kan ? lin nga , tsau tsoe nyiq gheq zy in kon sy zau zy , da ke siau iau hua ci ho dian nyiq pi ...... ka yeu , tsoq tsau nyiq woe zin !!",
        "sy yoen son thi ke gheq wu siau zy , zon lin khe sy tau di iq pae chiq le , zy in taeq zy yoen ka ze iq ji , hua tseq 7 keq nyoq . tsy gheu yeu tseq cin nyian ze khua tseq , tse shin pae tsy hua tseq 1 keq nyoq . di iq pae taeq tse shin pae tsha yi fi zan du . men nyiq pun gheq zy in kon sy zau zy , siau iau shian tsu hau zy yoen ghaon gheq tsen pe , siau iau ciu thi shin ka . yi ze ze sy tsu heq thi .",
    ),
    11: (
        "tshin men ...... yi ze non laq ze zy tsy heq thi gheq ku zin con , ciu thi we ion tau sa nyoe cian ? tshe cian ion sa nyoe cian te shin seu pi kau hau tshau tsoq ? non shiau teq gheq .",
        "tsu ku zy yoen taeq zy in gheq ban yeu shiau teq , se zen yeu tsoe nyiq nyoe cian phaq tsin fu zu , zy yoen zy in iau tsu teq hau khoe , na zy iq men yoen ghoq . zy zeq yi ze zeu ngu iq keq nyin , pau zaq bae seu gheq shin the , ze tsu wu siau zy gheq ken sa heq thi . nyoe cian ion gheq zy FontCreator .",
    ),
    12: (
        "a veq soe ven di meq . ngu tsy ze maon zaon ghoq ku koq tsi in piau taeq iq tian ci tshu ngiu in ghoq , r non gheq taeq ji tha nyin gheq wu ngiu phin in ciau zin , m meq piau tsy khuae syq koq tsi in piau , r ngu pun di zy tse shi pu gheq the wu phian di ciu , taeq the wu phian she shin di ciu hen tu ciu thi zy in veq iq ian , su yi nyiu tau iq shin ghoq ziq khuen nae . lin nga , ngu koq teq non in ke tshe kuaon , ghaq zy ghin sy ci , ken thiq jin in ngiu phin doq kue liq gheq wu ngiu phin in , pi zy zh.wikipedia.org/wiki/Shanghaihua zaon gheq kaon la , wu iq , zian iq .",
        "non di chiq gheq zy iq keq hen tu veq tsiq tshoq ku wu ngiu phin in gheq ban yeu we men gheq tian shin ven di .\n\nseu shian wu ngiu phin in veq zy in zeq phin in , r zy in we phin in , su we in we , tsy gheq zy iq keq in we te in tu keq in zeq , pi zy don iq keq in we ion mu eu , ze wu ngiu ciu koq di gheq in zeq zy peq don gheq , zeq ke faon bian koq di nyin oe zy ji gheq ziq kuae doq in , veq siau iau nyin we di kue din sa piau tsen in , din piau tsen in yeu zy iq keq sa a veq foq sa gheq kheu se tsan .\n\nzy ku oe koq tsi in piau le , na meq zeq tsi jin khuaon gho , wu ngiu ciu iq keq tsen iq keq tshen zeu zy iq keq phin faq , tsin thau shi thon gho le , ku ci we zy thian ven su zy meq ! r tshia koq tsi in piau ghoq ziq zin pun jiq kau . zy zeq in ngiu zeu zy in we phin in ngiu yin , don iq keq phin sia , in ngiu ciu koq di zeq tsi doq in tu veq tha iq ian .\n\nwu ngiu phin in zy yi ze ngu ku nyin koq teq tse khu ghoq , a zy tse bian iu ghoq ziq gheq iq thau phin in faon oe . shi maon ngu gheq we teq nen nyian non moe yi .",
    ),
    13: (
        "tshin men , liq sy zaon zen cin yeu zon zaon ku ghaq con ku hoe ngiu fen hua chiq gheq zi ngiu , tshu ngiu taeq zoq ngiu zy veq zy ?",
        "keq keq ngu veq tshin tshu , peq ku ngu shiau teq yi gho 3 keq kuae iu sy tshoe di ciu ngiu yin pian hua maq loq gheq tsy syq tian :\n\n1 . ze poq son con iq , yeu zy da fu gheq ven shian con ci tse , zoq ngiu lian iq faon yin le min . ia zeu zy kaon , taon zy gheq zoq ngiu taeq taon zy min di gheq ngiu yin , yeu hen tu cin zy gheq di faon . dan poq son zy gheq zoq ngiu taeq yi ze gheq sy tshoe gho tsha yi hen du , tsin keq mian mau woe jian peq don . keq zaq jiq tau son de tau tshin tshu sy tshoe di ciu gheq su tshy nyin kheu tsy woe .\n\n2 . yi ze gheq sy tshoe gho , shian zen zy tshin con ji nyin kheu tsoe ziq te yeu sy gheq lian wu nyin , koe nyin dian sy tshoe zy , ke ve ku chi gheq shi nan kuoe gho , taeq sau su se phian hua tseq gheq lau sian ngiu , koe ngiu . yi laq taeq tsy zian zoe zeq sy tshoe gheq kaon we ciun gho , zae iu gheq lau zoq ngiu , iq ji ghuen gheq ven din gheu , shian chiq yi ze shi nan kuoe gho sy tshoe ciu phian gheq zaon the .\n\n3 . ze tshin yi zian gheq min de , tsin keq shi nan di ciu gheq koq zy min tian da zin , zeu yi cin pe tsoq we min tshu ciun zy tsin foq tse gheq tsu yoen tsan gheq kaon we pu de ciun gho , kaon we kuoe gho , taeq hue tseu yi min kaon gheq hue ngiu , kau di wu ngiu gheq iq tson , ke ve ku iq tshy tseq .\n\n2 , 3 gheq jin khuaon tau tsy da gheq shi nan kuoe gho ciu gheq shin zin , yi ze sy tshoe , kue tseu , ion nan , wu poq , wu nan gheq ngiu yin hu thon liq hen kau . r tshia yoq zy vae ji pe hoe di fon zoq su don hua gheq sau su min zoq di ciu , shi nan kuoe gho sy ion liq fae r yoq kau . pi zy sian jian ciau ka gheq din ciu miau zoq , veq sy ion lau sian ngiu , fae r sy ion shi nan kuoe gho . ion nan , kue tseu hen tu thu sy di ciu gheq jin khuaon a le zy , yoq vae pe don hua gheq di ciu , kaon gheq kuoe gho fae r yoq di dau .",
    ),
    14: (
        "tshin men , non na nen khoe de nyiq pun gheq hoe zy cian hua ?",
        "ngu ku nyin gheq i cian zy m meq i cian .\n\nnyin ka oe zaq zy ji gheq cin nyian tsu nyi tsin ghin cian hua , na zy nyin ka gheq zy thi . keq fu gheq nyin ka zeq tsi gheq siau iau .",
    ),
    15: (
        "wu ngiu kon tson ghau zaon kuaon kau iq pun cin nyie chiq pae gheq su , su min ciau tsu wu ngiu faon yin ghoq , keq pun zeq teq ma zy veq zy ?",
        "khau iq pun su zeu we ghoq ton , peq tha zeq tsi . a veq iau shin su pun zaon gheq me keq zy . dan zy zy ku shian iau liau ka wu ngiu , siau iau tu khoe koq le kuae iu wu ngiu gheq len ven . wu ngiu nyin cieu yi ze gheq ven di , zy iq jiun veq we wu ngiu gheq kuoe gho ghoq tse , tsaon oq tseq wu ngiu nyin cieu gheq gho ngiu jiu , r lin nga iq shin yi wu ngiu we mu ngiu gheq nyin cieu tse , liq zan pin m meq po wu ngiu taon tsu iq men doq liq iu hoe ngiu phu thon gho gheq ngiu yin . keq keq liq zan ciq din tseq yi laq tu veq we we keu keu wu ngiu gheq su mian hua r chiq liq , zy zeq yi laq tsu gheq wu ngiu nyin cieu , tsy nen sy keq men ngiu yin zoq bu shin ghe zin hua , hua zaq hua . wu ngiu zy ku veq nen pe sia chiq le , na meq keq men ngiu yin ze hen toe gheq zy kan ne zeu we shiau maon .",
    ),
    16: (
        "yeu nyin koq teq su shiq zan taeq woe nan wu ngiu ciu gheq sae sa hua , taeq te mu ngiu gheq peq zoq shiq , pi tseq kaon nyin hen tu , weq ji zy ze tshin sau nyie iq de con , non zan don keq keq kuoe tian zy veq zy ?",
        "ngu veq zan don zeq ke gheq kaon faq . in we keq shin tu vu faq lian hua , pin pe thon ci chiq le . vu len zy su nan , hue tseu , ghaq zy tseq kaon , tu mian lin phu thon gho gheq jian liq in shian , taeq sy de tsy woe . r tshia ze a laq keq de nyin khu cian gheq vi le , wu ngiu thiq ti maon maon . thau len sa pi sa te mu ngiu ken peq zoq shiq , ken thau len ion ci tson faon faq saq sy tsian iau pe phon nyin gheq tsaon ngu , tu iq ian , te iu zeu thi r yin , i nyi veq da . ngu tau zy te na nen nyian wu ngiu ian zoq gho chi , tsaon ngu na nen dau theq zy sy gheq mu tsau , we tau da he , keq le gheq nyi di , ken yeu shin ciu .",
    ),
    17: (
        "mu ngiu zy we khu yi zon biq gheq ngiu yin tsia ion , keq ciau tsu nga le ngiu , keq zy hen zan cian gheq shian zian . na meq keu zy faq taeq ven faq , a khu yi zon biq gheq ngiu yin tsia ku le , pin tsaq ken iu mu ngiu con zy veq zy ?",
        "tse ven tho gheq faon syq , zy oe zaq cin nyian tsu nyi gheq faon syq le keu keu , ia zeu zy kaon , nga le ngiu gheq ven faq , keu zy faq , seu shian iau nen pe wu ngiu ciu gheq nyin , ze sy ion zy phu pian tsiq zeu , dan don zy yeu veq nen taeq wu ngiu pun yeu gheq ven faq , keu zy faq , tshae sen lu ziq mau den . pi zy wu ngiu fi zan kaon cieu ciu biq zy shin , r hoe ngiu zeu hen nae ciu fen zy shin . cin pun zaon zy con ku hoe ngiu , jin ku hoe ngiu , vae ngiu , con ku pu sy ngiu , chiq tae ngiu gheq iq shin zy we , tsoq we zy ken , ion zeq tau wu ngiu con . zeq tsiq zon nga le ngiu nau le keu zy faq taeq ven faq , ngu shin veq hen nae yeu nyin nyin khu , a veq shiau teq na nen le sy ion yi . yi ze tsy iau gheq ven di , zy wu ngiu ciu gheq nyin tsaon oq gheq wu ngiu , ci pun a tu zy pe kuoe gho , phu thon gho nyin zon shin theu tsheq , chiq wu ngiu ngiu faq doq tian gheq lae chin kuoe gho . oe ngu gheq piau tsen , keq shin tu soe veq zaon wu ngiu , zy iq tson ta zaq wu ngiu kheu in , ngeu r yeu wu ngiu zy we gheq phu thon gho . keq shin nyin te iu wu ngiu ngiu faq gheq liau ka , keu zy faq gheq liau ka , cin pun zaon zy iq chiau peq thon . keu keu gheq zian di zy liau ka zy sin . iu ji iq khe sy khau liu tsia cian biq nyin , peq zy shian hau hau liau ka zy ji . ton teq zy sin , ze nen shiau teq nga ka sa zy siau iau gheq , sa zy veq siau iau gheq .",
    ),
    18: (
        "wu yoq nyin ze nyiq ghon , yeu tsu tsyq du pi kau kau gheq don shian we zeq ke gheq tsu tsyq zy veq zy ?",
        "zeu yi ze keq keq zy kan tian le kaon , cin pun zaon peq zen ze .",
    ),
    19: (
        "non lau yeu ci waq tsu nyoe sen wu ngiu gheq pi kau shi thon gheq faq in , ven faq ciau ghoq in phian zy veq zy ?",
        "ven faq iq zaq yeu chiq , lin nga wu ngiu m meq su we piau tsen in , su yi wu ngiu phin in , keq tson iq keq in we te in tu keq in zeq gheq phin in faon oe , zy tse cia shian . nyin we din piau tsen in , na zy da iq thon di koq sy we , tu 2019 nyie tseq , kuoe nyian zy veq zy iau tsoe pian iq gho ? cin nyian tsu nyi gheq sy lu , zy sy ion meu tson ngiu yin gheq yeu ciau ian gheq nyin jiun , we zy zen shin zin iq tson ngiu in chian diau faon syq , keq tson chian diau zeu we zin we keq ngiu yin gheq piau tsen in . wu ngiu gheq kau ke hua lu , ghaq hen man zan .",
    ),
    20: (
        "phu thon gho khu yi tsin li chiq ven faq zy veq zy ? phu thon gho taon zen yeu ven faq ia ! dan zy ze keq nyie deu , tsy nen ze tsin cin gheq ven tsan , ze nen khoe cian tsin zan gheq ven zy . maon loq zaon gheq ion zy keu ciu hen sae mae , shin ven me thi tseq zy tsin thon ngiu yin , chiaq ku i non lon ven zy , r ngu cin ziq kuae keq shin ghuen loen gheq ion faq , r veq zy tsy . kua ngu zy ji veq e doq su ion nau li ...... peq tsy non zeq ke phi bin ku con ven phu thon gho gheq shian zian , ngu thin ku tsy sau r zeq keq liq zan sian zu , pe cin peq don gheq nyin , tu te tshy pau zaq sian don gheq khoe faq : yi ze gheq con ven a hau , phu thon gho a ba , zy hen ghuen loen gheq .",
        "phu thon gho se zen ngiu faq ghuen loen , keq a nen khoe chiq hoe ngiu sy ion tse con , ji zeq zy m meq sa zen ven ghoq tsin in gheq , tu jin paq nyie tseq , ngiu faq su li ghaq zy zeq ke ghuen loen peq khae , a m meq nyin ze tsin cin nyin cieu , dan in we sy ion nyin kheu gheq ziq te ciu da , hen tu sy ion faon faq zen tsy in shian tau in ngiu , da di koq gheq ngiu yin tu yeu zau fen shiq ngiu faq tsoe gheq ciu sy , su yi yi ze sy ka zaon tu zy iq men tshau jian sy ngiu yin . dan ngiu yin gheq jian sy taeq ngiu yin gheq me , ci tsin chiq yeu cin tsi , veq nen ghaq ten ghau .",
    ),
    21: (
        "khu yi tshin non cian tae kaon iq gho , zin kon zen ghoq zy sa zy veq zy ?",
        "keq keq non khu yi chi Google , tsu sen seu taon , peq zy zy liq ken sen .",
    ),
    22: (
        "ngu zy tsy zian men non lau yeu m meq shin ciu taeq tsin liq tsu in phian gheq na we , ji zeq ngu tsy gheq pi kau shi thon gheq ven faq taeq faq in in phian , zy in we iq poe wu ngiu mu ngiu tse , m meq tsoe nyiq nyin cieu pe cin , tse tu tsy zoq shiq zy ji gheq phian ciu . dan shin wu yoq tsy syq fen tsy , in ke liau ka biq gheq phian ciu , r ngu pun nyin chiq zeq a te tshy yeu hen non gheu shin ciu . su yi non lau zy ku khu yi chiq keq tson in phian shi liq , tse hau peq ku , taon zen chiq zeq kon zin lian ciau da , tsy zy iq keq mau me gheq shin men .",
        "in phian zin tse gheq tsy shin lian , peq zy iq phian diau li tshin shi gheq len ven . ghoq ziq zen ghu ton shi , tu siau iau tsy fu zin pun . te iq men ghaq veq zin zin kue vae taeq piau tsen gheq ngiu yin , tsu in phian ciau ghoq , kon zin lian da , shiau ku tsha , zy be kon poe . ngu khu yi ciq chiq gheq len ven , din ji we ze ngu gheq Medium zaon ken shin . ghoq veq ghoq , ze iu wu ngiu ciu nyin zy zy ji gheq shian tseq . faq in keq tson ton shi , ghaq veq yeu shin zin piau tsen , wu ngiu phin in keq tson in we phin in , zeu zy iq keq in we te in tu keq in zeq , zeq ke ci loq zy , ion don ian gheq phin sia faon syq , wu ngiu ciu koq di gheq nyin , oe zy ji gheq ziq kuae , faq zy ji di faon gheq in , tsiq khu . kon ciu maon zae khu yi tshan khau http://wu-chinese.com/bbs/portal.php\n\nlin nga , ciu ngu yi ze su tsaon oq gheq tsy shin , wu ngiu ciu ne , zen tsy zy te wu ngiu yeu shin ciu gheq wu ngiu sy ion tse , tu su a ghaq zy lae chin wu ngiu sy ion tse . yi laq cin pun zaon tu tson tseq hoe zy con shin sy we , taeq hoe ngiu phu thon gho sy we , hen sen gheq doq , tu su nyin ziq kuae ion hoe ngiu phu thon gho sy we , le li ka wu ngiu keu keu , keq keq doq veq ba koe zin , ghoq ziq yi nyoe sen wu ngiu keu keu gheq wu ngiu pu in thi , we zau zin ghoq ziq tsan nge . ghoq wu ngiu pu in thi zian , tse hau po kuae iu hoe ngiu ngiu cin gho gheq ngiu yin ghoq ke nyian , taeq ghoq ziq ziq kuae , tu jiu jiu diau . seu shian zeu zon tsin zy , in ion , keq lian tian jiu jiu . wu ngiu gheq hoe zy , ken ciu peq don zy de shin zin gheq zy we , yeu tu tson doq in , r tu keq doq in gheq zy , waon waon ion tau gheq zy don iq keq hoe zy , veq siau iau non chiq iq shin ngu tsha paq men gheq san biq hoe zy . lin nga iau ciu fen zeq zy taeq shiu zy , shiu zy veq iau ion hoe zy piau zoq .",
    ),
    23: (
        "khu yi kaon , iq poe nyin koq teq con ven gheq me , le zy iu veq tha liau ka hen tu zy we gheq keq tson zin pi tsu nyi zy veq zy ?",
        "ngu veq zy tsiq ghoq ka taeq sy nyin . sa ciau con ven gheq me ? zy ku zy hoe ngiu ven yin ven thi shi , ngu koq teq chiq zeq yeu ku tian me , in we yi syq gheq sy ku . dan zy te iu shian de hoe ngiu gheq me , pau jian , ngu thi we veq tau .",
    ),
    24: (
        "khu yi theu lu non lau cian min wu hoe zy dian taeq ven faq , yi ze gheq kon tsoq tsin du , taeq iu ku woe zin gheq tsin du zy veq zy ?",
        "keq keq khoe ngu kau veq kau shin zy zoq gho chi . zy ku meu iq thian ngu koq teq wu ngiu ciu gheq nyin , phu pian gheq teq shin , zeq ze peq phe ion yeu zy ji gheq ngiu yin , keq keq kon tsoq tsin ghin tau iq din zy gheu , su yeu tsy liau we fon zen chi le , lieu peq vi le yeu teq shin gheq nyin , zin tsiq gho chi . yi ze zy kan tsiq tian ghaq veq tau , kon tsoq i zen siau iau ci zoq . te iu ngu pun nyin , a zy khau nyian teq shin gheq iq jian zy thi . iq tshiq khoe thian min .",
    ),
    25: (
        "wu ngiu ngiu faq we pi in ngiu ghaq khuen nae zy veq zy ?",
        "wu ngiu zy iq tson gho di shin fi zan jian gheq ngiu yin , iq ciu gho gheq tsiau tian , waon waon faon ze ciu tsy gheq tse gheu . keq men ngiu yin tse kuae tsu gheq , zy zy veq zaon the gheq pian hua , zon keq keq faon mian le kaon , meu shin jin khuaon gho , piau zoq we pi in ngiu ken we tsin chiq . dan wu ngiu veq zian in ngiu zeq ke gheq di koq ngiu yin , yeu da lian le zy zy min di , nyoe ngiu faq thi shi nga gheq peq kue tseq pian hua , r tshia zian hoe ngiu zoq ji tha ngiu yin iq ian , wu ngiu m meq ngiu the , m meq don zy pian shin , dan ghu hoe ngiu zoq da tu su ngiu yin iq ian , don zy yeu da lian gheq thi the taeq don ciq syq , dan tsaon oq ji le veq nae . tsy nga , wu ngiu yeu ciu fen tae foq su , dan tsy thi shian ze lin zoq gheq pian hua zaon , hen ion yi tsaon oq . zy ku ba zy shian de hoe ngiu we de piau gheq kuoe gho ngiu faq gheq koe zau , tsy iau tsy gheq zy wu ngiu ciu da zin zy nyin ion gheq lae chin gho , m meq na meq tu peq kue tseq , kue vae ngiu faq yi nga gheq ion faq . tsy yeu lian doq pian diau keq keq ngiu faq , te iu fi mu ngiu ghoq ziq tse le kaon , we pi kau khuen ghoq . su yi ku nyin koq teq , wu ngiu ngiu faq pin veq nae iu in ngiu .",
    ),
    26: (
        "shian de hoe ngiu yeu ci ho zy we taeq ion faq , zy zeq tsiq tsia ion wu ngiu zy we , ghaq cian tsiq zeu wu ngiu in shian ? khu yi cian tae ciu iq lian keq li tsy zy veq zy ?",
        "ngu koq teq zy na shin con ku hoe ngiu con , pe kuoe gho ngiu faq thi shi tsiq zeu , r tshia yeu zoq iu zon con ku hoe ngiu ian hua r le gheq wu ngiu zy we , ghaq zy kon ciu shin zy we , ze pe shian de hoe ngiu phu thon gho su sy ion . zeq tsiq tsia ion gheq , pi zy yeu kae ka , keq le piau daq shi ni jin jin gheq zy ngiu , taeq we tshau , ten cin ion zoq ngiu . cian tsiq zeu wu ngiu in shian gheq zy we , zeu veq tha kaon teq tshin tshu , keq keq koq nyin yeu koq nyin gheq khoe faq .",
    ),
    27: (
        "hue tseu tse nyin kheu tu tian , yeu khu nen great again zy veq zy ? hen ji de zaon he ta lin ton wu , uen tseu ta lin nan wu , hue tseu ta lin shi wu gheq jiu mian .",
        "zy de peq don tseq . peq ku hue tseu iq zaq yeu vu teq , lin nga wu yoq gheq koq di , zy koq zy faq tsoe zy ji gheq doq seq , veq siau iau sa le ta sa .",
    ),
    28: (
        "zy ku ngiu faq pin veq nen ciu biq iu kuoe gho , zeu soe zian shian kaon , nan yoq iq ian , hen tu zy veq ion tsin chiq hoe zy , ion zoq zy , yeu yoq ngiu tsoq we kuoe faon ngiu yin gheq shian kaon , dan tsy iau shian kaon gheq me thi taeq ciau ioq a the phu , pe zy min don hua we fi zan khua . r pi zy ton nan ia paq yoq i , nen zoq lian tsaon oq tu tson ngiu yin , zeu zy in we keq shin ngiu yin ngiu faq peq don , de piau gheq sy we , zan cin peq don . su yi , zy ku wu ngiu veq nen kau ke hua , veq nen ngiu faq zaon ken kuoe gho kaq ziq , tse tson ghaq zy we pe don hua . ngu gheq li ka te zy veq zy ?",
        "zy ku veq nen nyian zy ji gheq mu ngiu , yin ven iq tsy , veq nen ion su mian ngiu , piau daq zy ji mu ngiu gheq ngiu yin sy we , na meq zeu veq we yeu piau tsen chiq le . in we piau tsen zeu zy siau iau khu yi pe lian hua , ci loq , zoe pu gheq . zen ghu iq tson m meq piau tsen , kue vae hua gheq ngiu faq taeq keu zy faq gheq kheu ngiu , zy vu faq ze jian sy ngiu yin gheq shin theu gho zen ghoq . dae zen theu ku jin we , ze we hu iu , taeq ka din cian seu , le pau wu wu ngiu , zy tshaon baq taeq vu liq gheq .",
    ),
    29: (
        "tsy zian jiun li faq ku gheq in phian , li shian uen tseu zoe oe nyiu tsy kaon gheq , shin ion woe me gheq Lou thei , da ke zy sa hoe zy niq ?",
        "keq ngu zeu veq shiau teq , te uen tseu zy we ghaq veq zy hen liau ka , sian kuae gheq su , khoe gheq ghaq veq tu .",
    ),
    30: (
        "tshin men yi ze cian min hoe wu zy dian gheq tsin du ? vi le we yeu wu wu zy dian zy veq zy ? pu in thi tsy iau gheq ngiu faq , iu ci ci ho zy kan woe zin niq ? poe nyie ? sae nyie ?",
        "cian min hoe wu zy dian siau iau syq ci iq keq cian soq zin syq , keq khue ghaq veq yeu ji zoq tsy zy , siau iau zin syq sy ci sy gheq ghaq zu . yeu i tse khu yi zeq tsiq DM ngu gheq the the @narihatoohfu .\n\npu in thi ngiu faq yi cin woe zin teq tsho veq tu tseq , dan zy ghaq veq yeu ta son woe jian kon khe , yi ze siau iau mu ziq ghoq ziq tse .",
    ),
    31: (
        "wu ngiu gheq nyin tshin de zy , yeu shin biq gheq ciu fen zy veq zy ? non nyiu yi tha ?",
        "wu ngiu ciu gheq nyin tshin de zy , koq di jin khuaon peq don , tsha yi hen da . tson gheq le kaon , nyoe sen wu ngiu veq ciu fen shin biq , dan keu keu con gheq su mian ngiu wu ngiu pu in thi con , ze di sae nyin tshin tae su , tsoq we tsu ngiu chiq shian zy , yeu khau liu ion peq don hoe zy , le piau zy shin biq . zy ion zy ghe , de piau nan shin , zy i , de piau nyiu shin .",
    ),
    32: (
        "non lau kaon ku , zaon he zy ciu gheq lae chin wu ngiu zin du hen nyin zon . na meq , tshin men zaon he zy ciu ten di gheq nyoe sen wu ngiu keu keu , in ke na nen tsu ?",
        "zy ku veq shian 20 nyie ne , thiq ti pe hoe ngiu phu thon gho then tseq , na meq lau lau zeq zeq ghoq pu in thi . lae chin gho zy fi zan peq ven din gheq , pun sin zeu zy kuoe gho ti tsy , ze lae chin gho ci tshu zaon the phu , ghau vu tsu liq .",
    ),
    33: (
        "zin cieu jiisan , yeu m meq khau liu ku , ion wu ngiu taeq wu yoq liq sy nyin seq , taq phe nyi tshy yoen me tsy , hau hau the kuaon wu ngiu iq pu zy veq zy ? tshau",
        "non laq keq shin tsin bu tsu nyi siau tsian , veq iau ciau ngu jiisan . ngiu faq , zy we , thon ion ghin ven gheq kaq syq , ten tu veq keu keu hau , na nen the kuaon wu ngiu ? non laq yeu ci keq , khen lau lau zeq zeq , shian po ngiu faq kau ton ? kaon ci ciu lae chin wu ngiu , zau ka nyin khu nen ghaq veq kuoe , dan zy non laq zy ku the tsin wu ngiu , zy veq zy ten zaq ze jian ne pe zau dae ?",
    ),
    34: (
        "yeu shian ku ze jian nga pe ven wu ngiu gheq tsy liau zy veq zy ? pho pe zau dae ......",
        "non shian piau daq sa i sy ?",
    ),
    35: (
        "koq gho tsin li chiq wu ngiu pu in thi , ioq yi we wu ngiu su mian ngiu , na meq koq gho na nen khoe de , na shin pin m meq na meq tu zy the ten gheq wu ngiu faon yin niq ?",
        "ci hu su yeu gheq wu ngiu ia faon yin , tu ghoq tu sau yeu ziq te zy the piau ci , zy the , taeq sian te zy the piau ci , zy the . dan wu ngiu ciu gheq fu zin , pe kuoe gho taeq phu thon gho shin theu , phiau pian ku sen , hen tu faon mian yi cin lae chin hua taeq phu hua , zy zen zeu khoe veq tau zy the gheq zen tsiq tseq . su yi ven di ze iu , wu ngiu keu keu oe kuoe gho , phu thon gho gheq ngiu faq le , syq ghaq zy we kue nyoe sen wu ngiu pun nyoe syq ? tseu zian tse gheq lu shian , toe ji vu shiu tsy fu da gheq zin pun , dan tse tson we sy wu ngiu thiq ti shiau maon ; tseu gheu tse gheq lu shian , zin pun da , tshia cian shin , dan khu yi nyian wu ngiu tsoq we iq tson doq liq ngiu yin , ian zoq gho chi , tse zon iau gheq zy , khu yi tsian wu ngiu ngiu yin sy we , keq tson doq doq gheq sy we faon syq , ian zoq gho chi .",
    ),
    36: (
        "yi ze hen sau cian tau non zaq moq iu keu zy faq , zau zy gheq nyoe tseq ? koq gho gheq ven tsan , ci hu tu zy yi su li ngiu faq we tsu . se zen ngiu faq zon iau shin hen da , dan zy keu zy faq , pian biq nyoe sen wu ngiu zy , pau lieu fi lae chin gheq zy we ghaq ciu shin , zon iau zin du , pin veq sen iu ngiu faq niq ?",
        "zy we siau iau pian tsoe hoe wu zy dian , keq jian zy thi , zen tsy yeu ciq ku , ze taon gho gheq kue koq , a zy vu faq kon khe zoe pu gheq .",
    ),
    37: (
        "non ze su mian ngiu na phian ven con di tau : teq ngiu 250 nyie ...... nga ka maon ci lu gheq zoe pu , khu yi nyian shin wu ngiu ze 20 nyie zu yeu phu jiq ...... wu ngiu zy ku m meq shin gheq faq tsoe , zeu dae veq zaon we zy taeq pau wu . vi le , vu faq tsu tau yin ven iq tsy gheq ngiu yin , tsian hen khua ze AI zy de shiau maon . koq gho nae con , zy veq zy ze shin zy de taeq AI taon tson , khoe tau foq shin wu ngiu , keu keu su mian wu ngiu , shin gheq khu nen shin ?",
        "wu ngiu veq faq tsoe , veq tsin ghin ngiu faq tsin li taeq zy we su li , keu keu , veq theu ku su mian ngiu din shin , peq chiq 30 nyie , zeu we thiq ti ziq miq . su we gheq 8000 tu vae wu ngiu sy ion tse , tsy zy iq keq 30 nyie zian thon ci gheq shiu su . shian gho , zy jiu yi cin zy chi gheq kau lin wu ngiu sy ion tse , taeq yi ze ziq da tu su con lau nyie lae chin gho sy ion tse nga , tsin tsin ghaq we nyoe sen wu ngiu , tsaon oq iq din lian wu ngiu zy we gheq nyin , ku ci 100 vae tu veq we yeu . AI zy de , tsy zy ze tsin li taeq keu keu wu ngiu zy , khu yi ion tau gheq ken we kau shiau , bian ziq gheq kon ciu , ngiu yin keu keu keq jian zy thi , pun sin zy ku m meq nyin tsu , tau 2030 nyie de keq keq zy gheu , ciu biq iu hoe ngiu kuoe gho gheq nyoe sen wu ngiu sy ion tse , khu nen zeu yi cin peq zen ze tseq .",
    ),
    38: (
        "tshin men siau zy taeq wu ngiu phin in , ciq meu wu ngiu faon yin in shi gheq kuae shi , zy zeq tsi in shi tau wu ngiu phin in tau siau zy , ghaq zy wu ngiu phin in le zeq tsi in shi tau siau zy ? zin kuoe kaon wu phin zy in we phin in , dan in we peq don di ciu in shi tsha yi , wu phin faon oe tson we yeu ciu biq , weq ji zy taeq ne pu iq tsy shin kau gheq poq wu , su peq don gheq nan wu .",
        "hoe zy yi in we phin in we tsu , koq di khu yi shian oe zy ji gheq faq in ziq kuae le , zeq ke 7 zin yi zaon , zeu zy iq keq thi shi gheq , in zeq peq don , m meq kuae shi . ten yeu tseq iq din su mian ngiu tshaon tsoq gheq lian , zeu khoe sa di faon gheq tshaon tsoq tse tu . lu chiq du kau gheq di ciu , faq in in zeq ziq kuae , zeu yeu cin tsen liq . keq keq teq khoe zy zen ian hua . zy ku su mian ngiu tu chiq veq le , wu ngiu woe jieu , zy vu faq pi mian gheq .",
    ),
    39: (
        "koq gho nyin we , ze koq ne jian ne kon khe , ghaq poe kon khe , tsu wu ngiu sian kuae gheq sa kon tsoq , tau sa zin du , ze we pe zau dae tan ciq ?",
        "non sy iq sy , veq zeu shiau teq tseq ?",
    ),
    40: (
        "tshin men , shian sen Medium gheq ven tsan ken shin , ghaq we ci zoq zy veq zy ?",
        "we ci zoq . tsy iau khoe yeu m meq zy kan . sia ku gheq ton shi , siau iau shi thon gheq ciau te tsin li gheu , faq zaon chi .",
    ),
    41: (
        "non laq pian tsoe gheq wu ngiu zy dian , zy veq zy tsy siau iau shian seu ziq 1000 tau 3000 sen ghoq zan ion zy , zeu keu sy ion ? dan pian tsu zy dian khuen nae gheq tian , veq ze iu zy we su lian , r zy we leq tsen zon wu ngiu ti gho koq faon yin , bi mian jian wu ngiu ciu , tsy tsiq zeu meu nyin jiun , meu di ioq gheq ion faq , in tshy iau zin khu nen seu ziq , tsin li chiq su keq wu ngiu ti gho faon yin gheq zy we , faq in taeq ion faq . we nyin cin ji cian , ghaq iau khau ciu zy we gheq liq sy pian hua , m meq paq faq tsy khau dae zen seu ziq yi ze gheq zy we , faq in , zeu pian zin iq bu zy dian . keq i vi zaq , za khoe tsy gho , pian tsoe zan ion 3000 keq zy we , zeq tsyq zaon , iau li tshin 30000 keq m meq su mian ci loq , sae loq ze dian ia gheq zy we zy veq zy ?",
        "siau iau iq tse fae foq jian diau : wu ngiu veq zy zy con shin sy we , zy zy con shin sy we . su yi pin veq zy zaq chiq zan ion wu ngiu hoe zy , keq me cian tae gheq zy thi . pian ziq tse ci pun gheq hoe wu zy dian , zy we leq nyian wu ngiu ciu gheq nyin , ze ghoq ziq wu ngiu thon ion ngiu , wu ngiu pu in thi ngiu faq , ngiu faq gheu , khu yi ion wu ngiu su sia ven tsan . su yi zan ion zy we , khu din peq tsy 3000 keq . zon ngiu faq ghu ghe zin gheq koq du kaon , yeu shin wu ngiu nyoe pun m meq gheq shian de ke nyian gheq zy we , veq nen zeq tsiq sy ion hoe ngiu phu thon gho zy we , in tshy ghaq siau iau oe wu ngiu ngiu faq keu zy , ghaq poe keu zy . ci yeu zy we , tsy iau zy seu ziq taeq tsen shian , jian wu yoq di ciu , pau kuaq hue ngiu ciu , zy we . yi ze se zen yeu peq sau su we gheq wu ngiu zy dian , dan tu zy wu hoe zy dian , zeq tsi zaon te iu sy ion tse r yin , zy vu faq taon tsu kon ciu su , za shin wu ngiu zy we , pin ion le su sia wu ngiu ven tsan gheq . su yi pian ziq wu hoe zy dian gheq i nyi hen da .",
    ),
    42: (
        "tshin men na nen di chiq sen tshin , yi bian shi thon ghoq ziq wu ngiu pu in thi ?",
        "tsu tshaq the the , taeq @narihatoohfu lian loq .",
    ),
    43: (
        "yeu shian ku tu ze lin nga iq keq maon loq bin de faon ven tsan zy veq zy ? zian zy faon kaq tsy , sa di faon mau zy mian fi .",
        "veq ta son faon ze jian ne , ghaq zen ghu hoe ngiu we ci tshu ngiu yin gheq bin de .",
    ),
    44: (
        "2020 gho nyie zian yi zian , we faq pu zy dian zy veq zy ?",
        "veq we . keq zy keq man zan gheq ku zin .",
    ),
    45: (
        "tsian le wu ngiu gheq hoe zy , we ian ion tsin thi zy , cian thi zy , ghaq zy nyiq pun gheq cian hua hoe zy ? wu siau zy ghuen ion hoe zy zy , hoe zy piq waq veq sau .",
        "ghaq zy shian tae shin , wu ngiu ze vi le gheq 30 nyie ne , we veq we ziq miq . khoe yi ze gheq zaon he , yi cin ci pun shi theu tseq . ngiu faq thiq ti Mandarin hua .",
    ),
    46: (
        "zy ku wu ngiu tsu din maon maon , zaq koe nyie gheu , ze nyoe wu ngiu ciu gheq nyin , ghoq ziq foq shin wu ngiu , veq zeu ghu ghoq ziq lin nga iq mian shin gheq nga ngiu , m meq tsha biq zy veq zy ? woe yin tsy , foq shin wu ngiu , a veq iq din tsy nen pe wu ngiu ciu i nyin zy ghoq ziq . dan foq shin wu ngiu , veq zy zen nyin kon gheq ngiu yin , biq cin non laq su li gheq ngiu faq taeq zy dian , ciu zy iu shian zeq con , ci zen gheq ngiu faq taeq zy we , ciq sy we . jieu gheq nyoe sen wu ngiu zen zen ze ku , tsy zy jieu gheq wu ngiu tsu din maon maon .",
        "jieu gheq in we phu thon gho gheq shi diq , shiau maon tseq , su yi yi gheu ghaq zy ion phu thon gho . iau tsen ka tian i ioq jin diau , khu yi ion wu ngiu chian diau , kaon phu thon gho . woe me ......",
    ),
    47: (
        "shian peq len wu ngiu vi le na nen , tshin men non na nen khoe , zeu tau kuoe gho sy we in shian gheq tsu ngiu yin , vi le we na nen faq tsoe ? kuoe gho pun sin vi le yeu we na nen ? sy ion keq shin ngiu yin gheq nyin , ze khu iu ji gheq vi le , tsian in kuoe gho sy we , sen zeu ji ghe , r veq zy tsy zy veq zy ?",
        "seu shian kuoe gho taeq phu thon gho , veq zy don iq keq ke nyian , zin kuoe in ngiu te iu lian tse gheq ka syq , tu zy Mandarin , yi pau ghan kuoe gho taeq phu thon gho . phu thon gho zy kuoe gho gheq 2.0 pae , ion zeq ken tu in ngiu ngiu faq gheq keu keu zin fen , zin kuoe keq tson sheu seu taeq keu keu , fi zan syq ba . Mandarin vi le nen faq tsoe tau na nen , ngu vu faq iu yin , dan ngu shin , veq yi keq tson ngiu yin we mu ngiu gheq nyin jiun , ze sy we lu ziq zaon , ciq sy pian nen liq , khu din zy peq zy chiq zeq ngiu , taeq nyian zaq ngiu mu ngiu gheq nyin jiun . non veq khu nen nyian iq keq te zy the , ngiu the zy the , kaq , zoq shin , ghau vu ke nyian gheq nyin , nen ze ken pun gheq sy we zin mian zaon , min baq taeq ion ion keq shin , r keq shin yeu ghu lu ziq sy we , sy pian liq , shiq shiq sian kuae . cian tae le kaon , Mandarin tau yi ze ji tsy , tu veq yeu hen hau di tsin li chiq iq thau , khu yi zy yoen ji kaon gheq ngiu faq . su yi yi Mandarin we mu ngiu gheq ven min con , chiq shian sy we tsin zin fen liq gheq fon gheq kua , fi zan gheq sy khon cian kuae . veq tsia zu ji tha lu ziq sy pian ken jian gheq ngiu yin , tsoq we sy we kon ciu , tae bin Mandarin , zen tsy lian ghoq ziq kau ten su ghoq , tu we zeq fen chiq liq , zin ze liq a ken ti . zon keq keq faon mian le kaon , da tson tsen len peq shieu gheq , zy veq zy fi zy hoe zy gheq thau len , ji zeq tau zy hen tshy iau gheq ven di . ton ia tsu koq su mian ngiu , li khe hoe zy , zy fi zan peq shian zeq gheq , dan ion jian hoe zy tsoq we su mian ngiu piau zoq kon ciu , we tsu nge ngiu faq keu keu , taeq sy we faq tsoe .",
    ),
    48: (
        "hoe zy we sa we tau tsy li shin sy pian pen hue niq ? taon tson gheq ion tsoq ci li , taeq zian in gheu ku , zy sa ?",
        "hoe zy veq we tau tsy lu ziq sy pian chiq shian tsan nge , dan ven zy ion zen hoe zy piau zoq , we tau tsy lu ziq sy pian gheq ghuen loen . li yeu zy gho :\n\n1 . hoe zy ci pun tu yeu zeq i , taon hoe zy tsoq we shiu zy zin fen chiq shian zy , yi gheq ci pun zeq i , we koe zau ka doq tse , li ka yi tsoq we ngiu faq piau ci zy gheq tsoq ion taeq i sy . jian hoe zy ven zy , nyian shiu zy , zeq zy gheq ciu fen taeq syq biq , pian teq khuen nae ;\n\n2 . shiu zy , zeq zy nae yi ciu biq taeq bian syq , zeu we tau tsy ngiu faq keu keu chiq shian ven di , nae yi shin zin zy gheq ngiu faq thi shi , zen tsy nyian hen tu hoe ngiu mu ngiu tse , yi we hoe ngiu m meq ngiu faq ;\n\n3 . hoe zy gheq ian zin shin , tau tsy da lian gheq maon ven sen i , doq biq zy zin ngiu , ziq kuae ngiu gheq zy mian i sy mu ghu , fi zan ion yi tau tsy peq don zy de pe cin gheq ka doq tse , zau zaq sian fae gheq faon shian li ka , tsu min gheq li tsy yeu tshiq nyoq lieu hu , khon shioq le fon , peq shiau yeu sae , vu gheu we da .\n\nyi zaon keq ci keq ven di , sian hu ciau tsyq diaq ka , nyian hoe ngiu gheq ngiu yin sy we , ken zy pian teq ghuen loen peq khae , zeq tsiq tau tsy hoe ngiu mu ngiu tse , tu su we ze lu ziq sy pian zin mian zaon , chiq shian tsan nge .",
    ),
    49: (
        "zian yoq nan ghaq ghon koq , na nen tshe ion jian phin in ven zy , yeu sa chiq tian ? we sa ji tha ngiu yin , woe jian tshe ion phin in , zy m meq ven di gheq , zian hoe zy ciu tsu ngiu yin , chiaq veq shin ?",
        "hoe zy ciu ven hua gheq ngiu yin , tu zeu tau con ku hoe ngiu , jin ku hoe ngiu , jian liq gheq in shian taeq shin theu . hoe zy zy we da lian di tsy woe keq shin di ciu gheq nyoe sen zy we , hoe zy yi cin tsoq we zy ken gheq shin syq , sen du tsaq ken iu keq shin ngiu yin gheq zy we con . r hoe zy zy ken pi kau gheq cian lian , tau tsy zon in liq kau , jian phin in hua gheq ciq ku , we zau zin don in i nyi zy pian tu , weq ji zy zau shian ngiu , phau khe hoe zy gheu , doq doq tu we zau zin iq din gheq tsan nge . tse ka zaon , ton ia ngiu yin zy we gheq shiu zy zy ken , pu ven doq tsin veq min shian , jian hoe zy tau tsy shiu zeq zy nae yi ciu fen , jian phin don ian we zau zin shiu zeq zy nae yi ciu fen . keq iq tian , tshe ciu zeq zy ion hoe zy , shiu zy ion ka min gheq nyiq ngiu keu keu , zy tse hau gheq . zy tshy tsy nga , hoe zy ciu ven hua con , zy shin piau ci tsin li gheq sian te hau gheq , zy nyiq ngiu taeq zau shian ngiu , zian tse se zen yeu da lian gheq shin doq , dan ven di zy in su theq sau , gheu tse tseq zy jian ven doq shi thon , keq tu tau tsy jian phin jin khuaon gho , ci zy we we pian teq khuen nae . dan keq shin ji zeq tu veq zy tse nyin zon gheq ven di , tsin tsin gheq ven di ze iu , jian phin gheu tau tsy ven hua gheq keq liq , cin nyin vu faq hen hau di ci zin tsu shian gheq ven min zoe zin . da lian ven min tsy shin , in veq ton hoe zy , r zau zin ken nyoe zaon gheq diu seq . keq iq tian , zau shian poe tau nyin taeq yoq nan nyin , sen yeu thi we , keq lian di ven zy ke kaq gheu , iq zaq m meq chiq shian tsu min gheq ven ghoq tsoq phin , a zon tseq mian , fae in keq iq tian .",
    ),
    50: (
        "zeq ke li ka khu yi zy veq zy ? ven doq zeu zian zy nyoe iu keq zy de kuoe gho gheq nga le ngiu , baq doq zeu zy keq zy de ci yeu gheq zy ngiu . baq doq veq ten iu ku yeu zy . r ze ton ia da loq zaon , koq ngiu yin liu tshy zau zeu koq zau de kuoe gho shin theu , zian iq keq zau de gheq ven doq , we zin we gheu iq keq zy de gheq baq doq . khu shian r tsy , iq keq hoe zy gheq doq in , we zeu koq zau de in shian , zen zen le ka . keq zeu zy su li keu zy gheq khuen nae tian zy veq zy ?",
        "cin pun zaon zeu zy zeq ke iq we zy .",
    ),
    51: (
        "the tsu non hau . zy ku tshin non shian nyin men , tshe cian sae we te non in shian da gheq ngiu yin ghoq ka , non we tshe cian sa we niq ? koe zia .",
        "tsy yeu Avram Noam Chomsky . ton ia kuoe faon nyin khu gheq tsy min gheq ngiu yin ghoq ka , jian bu zy tsa , peq tsy min gheq yeu iq we , we leq pau wu yi , ngu veq nen theu lu yi gheq shin min .",
    ),
    52: (
        "non na nen khoe de ka na da gheq shin li ghoq ka Jordan B Peterson ?",
        "veq liau ka yi , su yi veq koe heq phi .",
    ),
    53: (
        "wu ngiu ia oe na nen kaon ? min tsau cian gheq i sy , vu faq taeq ia oe te in .",
        "koq di m meq thon iq gheq kaon faq . dan koq di nyoe sen wu ngiu , ci pun veq ion zy kan ka men gheu ngiu , zeq ke gheq shin syq . fu zin zeu hoe ngiu kuoe gho taeq phu thon gho in shian , yeu ion zy kan ka men gheu ngiu gheq shin syq , dan keq veq zy wu ngiu pun yeu gheq piau shian . pi zy poq pu wu ngiu ciu gheq fu zin , yeu nyiq oe , ia oe gheq kaon faq , zoq iu min tshin kuoe gho thi shi gheq ion faq . yi ze a zoq bu pe tsau zaon hau , ia tau hau , zeq ke gheq phian phu thon gho ngiu faq gheq ciu syq ion faq , su ciu de .\n\nlin nga , min tsau cian zy kuoe gho ka phu thon gho gheq ghuen gheq ion faq , fu zin iq poe ion min tsau we , cian we , tu zy doq nyoe diau , taeq min tsau pin veq zy nyian fu kuae shi , m meq pian diau , i sy zy tse we .",
    ),
    54: (
        "tshin ciau iq gho , zy ku zaon he gho shian iq din zin du , bae theq lae chin gho gheq in shian , ion in ngiu ghaq nyiq ngiu tsoq we the de , zy veq zy khu yi toe ji ne , ghu ka we ci , tsen ciu iq tian zy kan niq ?",
        "ion in ngiu taeq nyiq ngiu the de , taeq kuoe gho phu thon gho peq wu ngiu ta le gheq lae chin gho , pun tsyq zaon tu we tau tsy wu ngiu , zin we phi chin gho . in we yi laq gheq ngiu faq , tu taeq wu ngiu ngiu faq thi shi , peq sian ion . ka ciq we ci gheq bae faq , zon le tu zy ze zeq mian ven di gheq the du gho , te tsin gho iaq , r veq zy khau in zeq zy ji vu faq khon tsy gheq liq lian taeq in su , le zaon da ion . cin pun zaon keq tson ion ji , ion yoen le veq le .",
    ),
    55: (
        "we sa ku de wu ngiu , pe shian pe nyin gheq ngiu yin cian tsiq in shian , veq zy wa zy thi ? ngiu yin pian teq ken fon fu , r m meq pian teq zian lae chin gho , ian cin pin , ghaq wu phu , keq tson phi chin ngiu , kheq li au ngiu ?",
        "ven di zon shin men iq pian , zy in thon iq ion tsin thi zy . veq zen vu faq jian bu shian zy .",
    ),
    56: (
        "tsoq we wu yoq pun we tsu nyi tse , non na nen khoe de nyiq con tsoe tsen ?",
        "ngu zy veq zy wu yoq pun we tsu nyi tse , taeq ngu te jin shian de gheq con nyiq tsoe tsen gheq khoe faq , m meq sa meq kuae shi .\n\ncon nyiq tsoe tsen gheq pun tsyq , zeu zy lian faon tsen doq yoen ton de ian nyin di we , lian faon tu shian zon shin we ton ia , poq ia , in du tsy na , ton nan ia gheq tsyq ziu , din gho iq keq , zy ji khu yi yeu ziq te gho ngiu jiu gheq ci diau . tsoe tsen ji kan , tsaon oq taeq khon tsy con koq vu tsaon liq lian gheq , zy KMT yi tsian ka zaq we seu gheq iq paon kaon tseq ziq koe bu , taon zen yi laq gheq sen ven nyin don , zy con gha hoe nyin , r veq zy wu yoq nyin .",
    ),
    57: (
        "we sa kaon nyoe de gheq hoe r ngiu yin , pin veq nen cin khoe tsoq zy dae sen iu cin nyoe zy de gheq vae jin ngiu yin , r zy yeu zaq ken cieu yoen gheq zaon yeu liq sy ? khu veq khu tsian nyoe de hoe r ngiu yin , li ka we con ku hoe ngiu , zoe daon , ngu tshy de , shi poq faon in kheu ngiu gheq zeq shi gheu de ?",
        "seu shian hoe r ngiu yin , zy con ku hoe ngiu faq tsoe tau meq ji , zen zen pau lieu da lian con ku hoe ngiu kheu ngiu ngiu faq doq tsin gheq ngiu yin . r con ku hoe ngiu kheu ngiu , zy shi tsin maon maon tau min tshu , iae waon sau poq kan , tsin tsin 800 tu nyie , ton ia da loq sy ion gheq kheu ngiu . yi zy shian pe ngiu , shian pe ngiu fen hua chiq le gheq poq faon tsu yeu moq min zoq ngiu yin , taeq zaon ku hoe ngiu , peq ton ion gheq diaq ka , ze ion gheq tshae veq . con gha sy kuoe gheq nyin , po poq ia , ton poq ia min zoq , oe zy de keq liq zin iq keq keq , doq liq gheq , ghau vu sian koe gheq min zoq , dan zy zeq zaon , zy shion nu ji , poq ia , ton poq ia gheq yeu moq min zoq , sy tson zy don iq pu nyin , ciq yi laq pi tshy ion gheq tsy sen . shian pe taon tson , yeu hen tu bu loq , le zy tsau zian gheq shion nu bu loq , iau yeu iq shin ne ia zaq wu bu loq , yi laq a veq zy kaon thon iq gheq ngiu yin , taeq le zy shion nu shi shian pe , don nyoe gheq zeu zen , zy mon ku gheq tsu shian , su yi yeu li yeu shin , yi laq taeq ze ton ia gheq con nyoe di ciu , cian liq poq ngue , poq tseu tsin jiu , gheq ken tsau le zy shion nu bu loq gheq thoq baq zy , iu ven zy , su sy ion gheq shian pe ngiu , zy don nyoe iq maq gheq . khu yi li ka we , tsau iq pha kaon shion nu shian pe ghuen gheq ngiu gheq shian pe nyin , ze hoe hua con , zau zin ngiu yin gheq ion gheq , mae mae di zin we iq tson , ze ton ia kheu deu thon ion gheq kheq li au r ngiu . r tsy gheu mon nyoe , yeu ze keq keq ci tshu zaon , nyi tshy ion zeq , nyian ton ia poq pu gheq kheu ngiu , ken ka phian jin shion nu shian pe iq shi gheq ngiu yin . zeq teq tsy chiq gheq zy , ze min de cian liq , tsu yoen tsan pae pu ghon vu tsin ion gheu , min tsin fu shi thon gheq cin tsy hoe r ngiu yin gheq sy ion , doq biq zy tsu di doq jiu sau poq gheu , zau zin yi ze gheq kuoe gho ciu gheq kheu ngiu mian mau , woe jian khoe veq tau hoe r ngiu yin lieu gho gheq zen tsiq , tau zy loq nan gheq nyoe sen ngiu , pi zy wu ngiu , koe ngiu , zen tsy nyoe sen yoq ngiu , zon ngiu faq , zy we , ken phian jin con ku hoe ngiu kheu ngiu , shiu tu faon mian , nen tsau tau hoe r ngiu yin gheq in tsy .",
    ),
    58: (
        "na meq ghon vu tsin ion , min zau gheq kuoe gho , yeu zy nyoe iu iu sa di faon ? yeu iq tson mieu len zy : yi ze gheq phu thon gho , poq cin kuoe gho , zy zeu moe tseu nyin in shian gheq faon yin . dan ji zeq shian de phu thon gho , zy nyoe iu iu min zau kuoe gho , min zau kuoe gho taeq shian pe nyin , ghaq wu yoq nyin , m meq theq da gheq kuae shi zy veq zy ?",
        "keq teq men tsu zon paq , we sa iau tsian we shi lieu min ciu gheq kheu ngiu , taeq son nyoe nan cin gho gheq in ion thi shi , taon tsu tsin thon . zy zeq zaon , oe kuaon ion , ziq ion gheq maq loq le khoe , ghon vu tsin ion a zy veq oe kue ciu le gheq ghau nau . lieu min ciun cian liq gheq zau de , ven hua zaon shian thian gheq ji shin . min zau kuoe gho kheu ngiu gheq ngiu faq , taeq con ku hoe ngiu kheu ngiu , chiq shian doe zin , in ion zaon ian hua zy con ku hoe ngiu in ion , zy we ghaq zy pau lieu hen tu con ku hoe ngiu zy we , sheu seu koq di fi kuoe gho ciu , taeq ghaon nyiq ghaon we gheq zy we . wu ngiu ciu in we ze nan son , zin zy hua daq tau tin fon , ze we tu ian shin kau , zy min sen ghoq fon fu tshe tshe , ion shian da lian gheq shi chioq , siau soq , ten zy min ven ghoq tsoq phin , tshaon zau da lian gheq zy we . yi laq con gheq hen tu , pe min tshin kuoe gho sheu seu .",
    ),
    59: (
        "tshin men wu ngiu gheq fu zy , fu don zy gheq shi thon , koq gho yeu ku tshan zoq zy veq zy ? pi zy u li su li sy li deu li , ten ten keq shin .",
        "keq shin tu zy fu zy , fu don zy zy ken , iq poe yeu yi gho ci tson zy kan fu zy zy ken : ka ciq , ka tsy , deu deu . fi zy kan fu zy zy ken : ka ka , nen ka , li li , u li , deu li , sy li , sy u li su li , tshaon sy li , kon sy li , san san , kuae kuae . fu don zy zy ken : tsy tsy .",
    ),
    60: (
        "shin kuoe fi ian ioq jin gheq tshon ciq , jian ne he nga vu iq cin mian , keq te wu ngiu foq shin , yeu hen nyin zon gheq in shian tseq meq ? zy kan shian ken ka cin peq tseq . tsoq tsau nyiq zen li keu keu hau , ka doe zin woe zin pu ven zy dian , tsoq shian yeu gheq ngiu yin ci i , taeq ven veq pau zen lian hau .",
        "wu ngiu pu in thi pe sy nyin nyin soq gheq te de , pin pe the kuaon ghoq ziq , jiq da khu nen , zy ze wu ngiu ciu shian yeu wu ngiu , pau kuaq wu in lae chin gho , shiau maon yi gheu gheq zy . tsy yeu ion yeu ven zy ci loq gheq ngiu yin , ze yeu khu nen tsoq we piau pun , lieu zen gho chi , r ze vi le , wu ngiu pu in thi khu nen zy we iq khu shin , tsin min wu ngiu zen cin zen ze ku , pin ciu biq iu Mandarin gheq tsin ciu . r vi le , ze wu ngiu nyiq yi shiau maon gheq hen zan zy kan tsy gheu , zy ku ghaq nen foq ghoq , hen yeu khu nen khau gheq , zy yi ze keu keu con , ci iu su li nyoe sen wu ngiu gheu gheq wu ngiu pu in thi gheq thi shi . a laq su iau tsu gheq , zeu zy we vi le , pau lieu keq tson khu nen shin .",
    ),
    61: (
        "taon de wu yoq min zoq , zy veq zy iau mian te ngu tshy de , son , kaon we , le zy gheq min ion ? tsoq we ton ia da loq , ze we sian te cian jian gheq di ciu , tsiq tsian mian te cin tsi ven hua , peq khu nyiq gheq zon saon zy veq zy ? kaon we zin se ji : nan zau poq saon , zoe daon jiq zin , ngu tshy de se , son tse se , min da ghon se , min yi gheu tau tshin meq , zy zen taeq ze we sen the , pe cin ghaon ion ghu nyin zon pho wa , tshin meq ion ghu seq shiau . wu yoq zin se ji : zoe daon siau zin , ngu tshy de jiq zin , son nyoe siau zin , min tshu siau ghon se , vae min tshin tshu siau zin , the bin thian koq siau ghon se , vae tshin min tshu siau zin , khaon tsoe se , CCP tshu siau ghon se , ke kaq khe faon tau 2018 nyie , cin tsi da zin , ven hua se , con koq se the , de he tsoe tsen zian shian , jian ze cin tsi ven hua da se the gheq khu nen zy veq zy ?",
        "zy ku pau wu veq leq zy ji gheq zin li ku zeq , na meq zian gheu gheq vae zin ion tshaon , tu zy shiu ka gheq .",
    ),
    62: (
        "tshin ciu thi kaon , ghu we ven faq chi kuoe gho hua ? kuoe gho sy we zy sa i sy ?",
        "ngiu faq , ven faq , zeu zy iq tson ngiu yin gheq sy we faon syq , taeq sy we lu ziq , min baq keq iq tian , zeu min baq ngu kaon gheq gho .",
    ),
    63: (
        "the tsu khu yi ion wu ngiu pu in thi , fae iq pian ton ia ngiu yin te pi ze liau con gheq min phian poq fon taeq the ian zy veq zy ? keq phian siau ku zy , ke ve hen tu ngiu yin shian zian . fu nyoe ven : yeu iq we , poq fon taeq the ian ze tsen , sa nyin pun zy da . tsen le tsen chi , fen veq chiq kau ti . keq zen kuaon , lu zaon le tseq iq keq ku lu nyin , sen zaon tshoe zaq jian gheu da i . yi laq lian we zeu kaon hau tseq , sa nyin yeu pun zy , khu yi shian ciau keq keq ku lu nyin , po yi gheq da i theq gho le , zeu soe sa nyin pun zy da . poq fon zeu phin min di tshe chi le , peq ku yi yoq zy tshe teq li ghe , na keq ku lu nyin zeu po da i pau teq yoq cin . gheu le poq fon m meq paq faq , tsy hau la tau . ku tseq iq we r , the ian chiq le tseq . yi nyiq hon hon di iq so , na keq ku lu nyin , ma zaon zeu po na jian da i theq gho le tseq . keq gho , poq fon tsy hau zin nyin , yi laq lian we taon tson , ghaq zy the ian gheq pun zy da .",
        "khu yi sy iq sy .",
    ),
    64: (
        "non na nen khoe de nyoq ziq su piau tsen wu ngiu gheq keu keu ?",
        "veq tsu bin ka . ku nyin nyin we , wu ngiu su mian ngiu gheq keu keu , iq tshiq teq ci iu nyoe sen wu ngiu gheq ngiu yin sy we , tsin ghin keu keu . theq li keq iq zian di gheq keu keu , ghaq zy bian zin Mandarin ngiu faq , r tshau ziq phin tsheu r le gheq wu in lae chin gho , tsy zy shian de hoe ngiu phu thon gho , ken we fen shiq hua , ngiu yin sy we lu ziq ken we ghuen loen gheq tsoq liq faon tsy phin , ze shian de hoe ngiu phu thon gho gheq tshon ciq gho , ci pun veq khu nen we yeu zen ze koe , zy ghau vu i nyi taeq ka zeq gheq ghin we .",
    ),
    65: (
        "wu ngiu pu in thi yeu li shin , koe shin , keq keq zy zy veq zy ? lin nga , jin shian de zon shi faon , zeq tsiq ghaq cian tsiq in tsin gheq zy we , ken tsen chiq di kaon , shin ke nyian , zy veq zy iau zon shin zau wu ngiu zy we ?",
        "veq zy wu ngiu pu in thi yeu li shin taeq koe shin te in gheq zy we , r zy wu ngiu pun sin zeu yeu , te in tau li shin taeq koe shin gheq te piau zy we . tsy iau fu gheq wu ngiu keu zy faq gheq kue tseq , ci yeu gheq , yi pe shian de hoe ngiu phin in gho seu loq gheq nga le shin ke nyian zy we , tu khu yi pe wu ngiu pu in thi tsiq naq . shin keu zy ngiu , tsy yeu ze wu ngiu ci yeu zy khu con , pian zin veq zaq gheq zian di gho , ze we khau liu zeq tsiq zon nga le ngiu sheu seu , ghaq zy oe zaq wu ngiu keu zy faq , shin keu zy we .",
    ),
    66: (
        "ji zeq , tsau zeu yeu de ngiu , min nan ngiu , ghaq ji tha koq ton ia da loq ngiu yin gheq sy ion tse , lin shin di tsin li yi laq mu ngiu gheq ngiu faq . dan zy , ngu in ion the yeu pin min su kaon gheq : ion hoe ngiu ngiu faq gheq thi shi le tsin li ngiu faq , r veq zy nyoe sen ngiu faq tsin li ngiu faq . ji zeq zy tan zaq tsin li ji ghau , tsu lae chin hua gheq kon tsin meq . tsin li ngiu faq i , bi khe kuoe gho sy we tsin li ngiu faq nae , keq zy iq keq hen da gheq shin cin zy veq zy ?",
        "tsin li ngiu faq veq i , shian de hoe ngiu phu thon gho ngiu faq , taeq ton ia da loq tu su di ciu gheq nyoe sen ngiu yin , pau kuaq kuoe gho ciu ne gheq koq ia faon yin , pun sin zeu zen ze tsha yi , tsy zy shian de hoe ngiu phu thon gho , taeq keq shin faon yin , ngiu yin tsy kan , yeu shin cin cin zy lian gheq tsha yi , yeu shin tseq zy tsyq gheq peq don . yi wu ngiu we li , yi zy iq tson , taeq hoe ngiu zoq Mandarin ngiu tsy gho gheq koq ngiu yin , ngiu yin sy we , ngiu faq , tsha yi fi zan da gheq doq liq ngiu yin . yi se zen zeu tau hoe ngiu zoq Mandarin ngiu tsy gheq jian liq in shian , yi gheq iq shin faon yin , zy zaon he gho , yi cin zin shian , taeq Mandarin ngiu faq yoq le yoq ciu don gheq shian zian , dan yi tse she shin gheq ngiu yin sy we , ghaq zy phu pian zen ze iu wu ngiu ciu , tu su di ciu gheq con kau lin sy ion tse , nau he con .",
    ),
    67: (
        "non sa zen kuaon khu yi po woe zin gheq ngiu faq sia chiq le , ngu yi cin pheq peq ji de tseq .",
        "shian po yi cin chiq gheq , ghoq hau .",
    ),
    68: (
        "siau zy gheq ven en , taeq nen eon , yeu sa fen biq ?",
        "khoe veq min keq keq ven di .",
    ),
}


def main() -> int:
    sidecar = json.loads(SIDECAR.read_text(encoding="utf-8"))
    if len(sidecar) != 68 or set(WU) != set(range(1, 69)):
        raise SystemExit("Expected 68 rewritten pairs")
    for item in sidecar:
        n = item["n"]
        wu_q, wu_a = WU[n]
        item["wu_q"] = wu_q
        item["wu_a"] = wu_a
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {SIDECAR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
