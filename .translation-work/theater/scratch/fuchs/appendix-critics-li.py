def who(a,b,ja,original,evidence):
    att(a,b,dict(voice='quoted_person',name_ja=ja,name_original=original,evidence_ja=evidence))
who(63,85,'ヨーゼフ・ポップ','Dr. Jos. Popp','『ケルン民衆新聞』1908年6月14日の末尾署名。ミュンヘンの美術史家ヨーゼフ・ポップ（1867–1932）に対応すると考えられる。https://mthz.ub.uni-muenchen.de/MThZ/article/download/1993H3S161-185/4531/')
who(86,91,'ハンス・ローゼンハーゲン','Hans Rosenhagen','『デア・ターク』末尾署名。1943年3月25日付の訃報が同紙の美術批評家としての経歴と死去を記す。https://digital.blb-karlsruhe.de/blbz/periodical/pagetext/6430129?entity=7155906')
who(92,94,'フリッツ・シュタール','Fritz Stahl','『ベルリン日報』5月19日の末尾署名。1928年没、ドイツ人名典拠 https://www.deutsche-biographie.de/gnd117203300.html')
who(95,96,'M・G・コンラート','M. G. Conrad','『日刊展望』5月20日の末尾署名。ミヒャエル・ゲオルク・コンラート（1927年没）に対応。https://www.deutsche-biographie.de/sfz27618.html')
who(97,98,'アルフレート・マイヤー','Alfred Mayer','『フォス新聞』5月20日の末尾署名。バイエルン州立図書館の原書簡目録 eadDE-611-HS-869748 が Alfred Mayer と同紙編集部を結び付ける。')
who(99,101,'カール・フリース','Karl Friess','『ベルリン最新報』5月20日の末尾署名。1903/04年の同時代資料には同じ綴りのカールスルーエの劇評者が実在するが、没年は未確認。https://sbc.org.pl/Content/719167/PDF/iii29342-1903_1904-09-0001.pdf')
who(106,107,'エド・ヴァール','Dr. Ed. Wahl','『Signale』6月3日の末尾署名。1917年の遺品売立目録に同名のミュンヘンの音楽文筆家として見える。https://digi.ub.uni-heidelberg.de/diglit/helbing1917_10_16x')
who(108,108,'エルンスト・ベーエ','Ernst Böhe','『一般音楽新聞』5月29日第21号の末尾署名。音楽家 Ernst Adolf Boehe と同一の綴りと見られる。')
who(113,113,'ハンス・グルーベ','Hans Grube','『ハンブルク通信』5月19日、原刊258頁末尾署名。生没年の確認とは区別する。')
who(114,114,'エトガー・シュタイガー','Edgar Steiger','『ハンブルク外国報』5月21日の末尾署名。1919年没、ミュンヘン市文芸資料館の遺稿。https://www.literaturportal-bayern.de/nachlaesse?id=68&task=lpbestate.default')
who(118,120,'カール・フリース','Karl Friess','同紙5月24日の末尾署名は、原刊255頁の記事と同じ署名。')
who(123,124,'ハインリヒ・キルシュナー','Heinrich Kirschner','『ポーゼン最新報』8月9日の末尾署名。1907/08年の同紙寄稿書誌と1914年の同名の演劇記事を照合。後年の同名法曹の死亡記録と記事署名の同一性は未確定。https://dlibra.bibliotekaelblaska.pl/Content/52043/07-08.pdf')
who(143,148,'パウル・ツィッフェラー','Paul Zifferer','ウィーン『新自由新聞』1908年6月26日の末尾署名。1929年没、オーストリア科学アカデミーの典拠。https://schnitzler-kultur.acdh.oeaw.ac.at/pmb5156.html')
for a,b in [(149,157),(181,194)]:
    who(a,b,'ヴィルヘルム・ミヒェル','Wilhelm Michel','当該記事末尾に署名。作家・劇評家、1942年没。ドイツ国立図書館GND 117019275。')
who(158,160,'カール・コンテ・スカピネッリ','Carl Conte Scapinelli','ブダペスト『ペスター・ロイド』5月30日の末尾署名。墓碑銘は1876–1959年と記す。')
who(177,180,'アルフレート・フォン・メンジ男爵','Alfred Freiherr von Mensi','ミュンヘン『一般新聞』5月23日の末尾署名。Alfred Mensi von Klarbach（1854–1933）、同紙編集長。https://www.bavarikon.de/object/bav%3ABSB-CMS-0000000000005528?lang=en')
for a,b in [(195,196),(200,202),(214,218)]:
    who(a,b,'ハンス・フォン・グンペンベルク','Hanns von Gumppenberg','ミュンヘン紙の各記事末に実名・略名で署名。1928年没。https://www.deutsche-biographie.de/gnd118719491.html')
for a,b in [(197,198),(203,204),(208,213),(220,223)]:
    who(a,b,'フリッツ・フォン・オスティーニ','Fritz von Ostini','ミュンヘン紙の記事署名。p223の略号 F. v. O. は同紙の実名・GNDの異名と一致。1927年没。https://www.deutsche-biographie.de/gnd117159271.html')
who(205,207,'ルードルフ・マイヤー＝リーフシュタール','Rudolf Meyer-Riefstahl','10月1日第459号（パリ通信）の末尾署名。フィラデルフィア美術館の資料典拠、1936年没。https://pmalibrary.libraryhost.com/repositories/3/archival_objects/118815')
for a,b,name,e in [(121,121,'k. a.','フランクフルト紙の略署名'),(125,127,'R. B.','チューリヒ紙の略署名'),(174,176,'R. B.','ミュンヘン紙の略署名')]:
    att(a,b,dict(voice='unknown',name_original=name,evidence_ja=e+'。同じ略署名が他紙にあっても同一人と断定しない。'))
for a,b in [(1,18)]:
    att(a,b,dict(voice='author',contributor_id='georg-fuchs',evidence_ja='引用選集を導入するフックスの本文。入れ子の引用は発言者と区別する。'))

