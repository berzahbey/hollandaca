import json,sys
H=json.load(open(sys.argv[1])); assert len(H)==135
K="Bu uygulama için yazıldı."
KN="Bu uygulama için yazıldı (haber dili alıştırması, gerçek bir haber değil)."
def h(no,b,bt,sev,bol,pairs,k=K):
    return {"no":no,"baslik":b,"baslik_tr":bt,"seviye":sev,"bolumler":bol,"kaynak":k,
            "cumleler":[{"nl":a,"tr":t} for a,t in pairs]}
H.append(h(136,"Opruimen!","Toplama vakti!",1,[220],[
("Can zijn kamer is een rommel.","Can'ın odası darmadağın."),
("Overal ligt speelgoed.","Her yerde oyuncak var."),
("\"Ruim je kamer op,\" zegt mama.","\"Odanı topla,\" diyor annesi."),
("\"Dat is te veel!\" zegt Can.","\"Bu çok fazla!\" diyor Can."),
("\"Zullen we het samen doen?\"","\"Birlikte yapalım mı?\""),
("Mama zet een liedje op.","Annesi bir şarkı açıyor."),
("Can legt de blokken in de doos.","Can blokları kutuya koyuyor."),
("Mama zet de boeken in de kast.","Annesi kitapları rafa diziyor."),
("Onder het bed vindt Can zijn rode auto.","Can yatağın altında kırmızı arabasını buluyor."),
("\"Die was ik kwijt!\"","\"Onu kaybetmiştim!\""),
("Het liedje is afgelopen.","Şarkı bitiyor."),
("De kamer is netjes.","Oda derli toplu."),
("\"Knap gedaan!\" zegt mama.","\"Aferin!\" diyor annesi."),
]))
H.append(h(137,"Een paar of veel?","Birkaç mı çok mu?",1,[221],[
("Oma heeft een zak met snoepjes.","Anneannenin bir poşet şekeri var."),
("Can krijgt er een paar.","Can birkaç tane alıyor."),
("Deniz krijgt er ook een paar.","Deniz de birkaç tane alıyor."),
("Can telt: een, twee, drie.","Can sayıyor: bir, iki, üç."),
("Deniz telt: een, twee, drie, vier.","Deniz sayıyor: bir, iki, üç, dört."),
("\"Zij heeft meer!\" roept Can.","\"Onda daha çok var!\" diye bağırıyor Can."),
("Oma geeft Can er nog een.","Anneanne Can'a bir tane daha veriyor."),
("Nu hebben ze allebei vier.","Şimdi ikisinin de dört tane var."),
("\"Is het nu genoeg?\" vraagt oma.","\"Şimdi yeterli mi?\" diye soruyor anneanne."),
("\"Nee, meer!\" lacht Can.","\"Hayır, daha çok!\" diye gülüyor Can."),
("\"Nee, de zak is leeg,\" zegt oma.","\"Hayır, poşet boş,\" diyor anneanne."),
("\"Er is niks meer.\"","\"Hiçbir şey kalmadı.\""),
]))
H.append(h(138,"Mijn beurt!","Sıra bende!",1,[222],[
("Can en Sanne zijn in de speeltuin.","Can ve Sanne oyun parkında."),
("Er is maar één schommel.","Sadece bir salıncak var."),
("Can zit erop.","Can üstünde oturuyor."),
("\"Nu is het mijn beurt!\" zegt Sanne.","\"Şimdi sıra bende!\" diyor Sanne."),
("\"Nee, nog even!\" zegt Can.","\"Hayır, biraz daha!\" diyor Can."),
("Sanne trekt aan de schommel.","Sanne salıncağı çekiyor."),
("Can valt in het zand.","Can kumun içine düşüyor."),
("Hij huilt.","Ağlıyor."),
("\"Sorry,\" zegt Sanne zacht.","\"Özür dilerim,\" diyor Sanne yavaşça."),
("\"Het geeft niet,\" zegt Can.","\"Önemli değil,\" diyor Can."),
("Juf komt erbij.","Öğretmen yanlarına geliyor."),
("\"We doen het om de beurt,\" zegt juf.","\"Sırayla yapıyoruz,\" diyor öğretmen."),
("Eerst Sanne, dan Can.","Önce Sanne, sonra Can."),
("Ze lachen weer.","Yine gülüyorlar."),
]))
H.append(h(139,"Zijn we er al?","Geldik mi?",2,[223],[
("Het gezin gaat met de auto naar oma en opa.","Aile arabayla anneanne ve dedeye gidiyor."),
("Ze rijden nog maar vijf minuten.","Daha sadece beş dakikadır yoldalar."),
("\"Zijn we er al?\" vraagt Can.","\"Geldik mi?\" diye soruyor Can."),
("\"Nee, nog niet,\" zegt papa.","\"Hayır, henüz değil,\" diyor babası."),
("Na een tijdje vraagt Can het weer.","Bir süre sonra Can yine soruyor."),
("\"Zijn we er al?\"","\"Geldik mi?\""),
("\"Nog even,\" zegt mama.","\"Biraz daha,\" diyor annesi."),
("\"Hoe lang nog?\"","\"Daha ne kadar?\""),
("\"Nog een half uur.\"","\"Yarım saat daha.\""),
("Can zucht.","Can iç çekiyor."),
("Dan valt hij in slaap.","Sonra uyuyakalıyor."),
("Papa stopt bij een huis.","Babası bir evin önünde duruyor."),
("\"Can, we zijn er!\"","\"Can, geldik!\""),
("Can doet zijn ogen open. \"Nu al?\"","Can gözlerini açıyor. \"Şimdiden mi?\""),
]))
H.append(h(140,"Bij het stoplicht","Trafik lambasında",2,[224],[
("Deniz en papa lopen naar de bakker.","Deniz ve babası fırına yürüyorlar."),
("Ze komen bij een drukke straat.","Kalabalık bir caddeye geliyorlar."),
("\"Geef me je hand,\" zegt papa.","\"Elini ver,\" diyor babası."),
("Het stoplicht is rood.","Trafik lambası kırmızı."),
("Een jongen loopt toch over straat.","Bir çocuk yine de karşıya geçiyor."),
("\"Mag dat?\" vraagt Deniz.","\"Buna izin var mı?\" diye soruyor Deniz."),
("\"Nee, dat mag niet. Dat is gevaarlijk.\"","\"Hayır, izin yok. Bu tehlikeli.\""),
("Dan wordt het licht groen.","Sonra ışık yeşil oluyor."),
("\"Kijk eerst links en rechts,\" zegt papa.","\"Önce sola ve sağa bak,\" diyor babası."),
("Deniz kijkt goed.","Deniz iyice bakıyor."),
("Er komt een fiets aan.","Bir bisiklet geliyor."),
("\"Pas op!\" zegt Deniz.","\"Dikkat!\" diyor Deniz."),
("Ze wachten even.","Biraz bekliyorlar."),
("Dan steken ze samen over.","Sonra birlikte karşıya geçiyorlar."),
("\"Goed opgelet!\" zegt papa.","\"İyi dikkat ettin!\" diyor babası."),
]))
json.dump(H,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(H), max(len(x['cumleler']) for x in H))
