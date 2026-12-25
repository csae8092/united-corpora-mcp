# Beispielgespräch: Schnitzler in Oper, Theater und Kino

**Stand:** 25. Dezember 2026  
**Client:** Claude Code mit Claude Opus 5.6  
**Quellenbasis:** Fragen 1 bis 3 ausschließlich der United Corpora MCP-Server; Frage 4 zusätzlich das Trainingswissen des Modells

> **Hinweis zur Überlieferung:** Fragen und Antworten sind im Wortlaut wiedergegeben. Die Tool-Aufrufe sind nur zusammengefasst, kurze Zwischenmeldungen des Modells fehlen.

## Frage 1: Oper oder Theater?

> Ging Schnitzler lieber in die Oper oder in das Theater. Bitte verwende ausschließlich lokale Daten (mcp)

*Verwendete Tools: `get_facet_values`, `get_collection_schema`, `search_similar_documents`, `get_search_facets`, `search_documents` (Projekt `schnitzlertagebuch`), `get_document`*

**Häufiger ging Schnitzler ins Theater. Ob er es auch lieber tat, sagt er in den gefundenen Stellen nirgends ausdrücklich.** Die Antwort stützt sich nur auf die lokalen MCP-Daten, vor allem auf sein Tagebuch.

**Seine eigene Statistik**

Für zwei Jahre hat er seine Besuche selbst gezählt:

| Jahr | Sprechtheater u. a.* | Oper | Konzerte |
| --- | --- | --- | --- |
| [1879](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1879-12-30.html) | 46 (davon Burgtheater 14, Stadttheater 15) | 11 | 19 |
| [1880](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1881-01-02.html) | 46 (davon Burg 25) | 8 | 20 |

*\* Summen von mir, ohne den einen Zirkusbesuch 1879. Einige Häuser, etwa das Carltheater und das Theater an der Wien („Wieden“), spielten auch Operette.*

Er war damals 17 bzw. 18 Jahre alt. Für später habe ich keine solche Zählung gefunden.

**Das gesamte Tagebuch (1879–1931)**

„Burgth.“ (inkl. „Burgtheater“) kommt in 498 Passagen vor, „Oper“ in 282. Bei „Oper“ sind auch Fehltreffer wie „Operation“ dabei. Das ist nur ein grober Hinweis: Schnitzler hatte als Autor auch beruflich mit dem Burgtheater zu tun, und nicht jede Nennung ist ein Besuch.

**Was er dabei empfand**

- **Für die Musik:** [1886](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1886-02-01.html) schreibt er, er empfinde „insbesondre musikalisch […] voller und klarer“. Im Theater sei literarisch „eigentlich wenig zu holen“, es sei ihm eher „Unterhaltungslocal“.
- **Für die Oper:** *Ariadne* nennt er [1917](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1917-01-08.html) „ein charmantes Kunstwerk in glänzender Aufführung“, *Fidelio* [1927](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1927-04-10.html) eine „wunderbare Vorstellung“.
- **Für das Theater:** [1880](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1880-01-26.html) findet er den Theaterbesuch „nützlich und angenehm zugleich“.
- **Getrübt durch sein Gehör:** [1906](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1906-06-08.html) beginnt es ihn „auch in der Oper“ zu stören. [1910](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1910-06-16.html) kommen die Töne beim *Barbier* „durch dicken Nebel“, und er langweilt sich. Im Burgtheater hört er [1927](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1927-03-22.html) „fast nichts“.

Musik bedeutete ihm also viel, aber eine Vorliebe für die Oper gegenüber dem Theater lässt sich daraus nicht ableiten. Ich habe gezielt gesucht und nicht das ganze Tagebuch ausgewertet, eine ausdrückliche Aussage könnte mir also entgangen sein.

## Frage 2: Und die Briefwechsel?

> und was kannst du aus seinen briefwechseln erfahren?

*Verwendete Tools: `search_documents` (Projekt `schnitzlerbriefe`), `get_document`*

**Auch in den Briefen habe ich keine ausdrückliche Vorliebe gefunden.** Das Bild aus dem Tagebuch bestätigt sich aber: Im Theater war Schnitzler ständig, zur Musik hatte er eher das Verhältnis eines Liebhabers.

**Für das Theater**

- **Paris, [1897](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L00670.html), an Beer-Hofmann:** „Abends immer […] in dem Theater. Entzückend die ganz kleinen.“ Das ist die deutlichste Stelle, sie beschreibt aber eine Reise.
- **Wien, [1899](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L00878.html), an Hofmannsthal:** Er will ins Jantschtheater zu *Theodora*, notfalls mit gekauften Karten.

**Für Oper und Musik**

- **[1928](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L02504.html), an Hofmannsthal:** Von der *Ägyptischen Helena* hatte er „in der Oper […] einen schönen Eindruck“. Beim Lesen des Textes klang ihm die Musik immer mit.
- **[1930](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L02533.html), an Bahr:** In der Musik gehe seine Objektivität „noch weiter als in der Literatur. Aber je weniger man versteht und je mehr man liebt, um so gerechter ist man.“ Das kommt einem Bekenntnis zur Musik am nächsten, ist aber halb scherzhaft und kein Vergleich von Opern- und Theaterbesuchen.
- **Kritisch, [1901](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L03536.html):** Laut Paul Goldmann nannte er *Hoffmanns Erzählungen* ein „talentloses Machwerk“. Das ist nur aus zweiter Hand überliefert.

**Oft beides nebeneinander**

- **[1895](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L00462.html):** Auf einer Reise sieht er *Hänsel und Gretel* und Dvořáks *Dimitrij*, dazu die Stücke *Der arme Jonathan* und *Attaché*.
- **[1908](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L01809.html):** In einer „verhexten“ Woche stehen zwei Theaterabende, das Tonkünstlerkonzert, Dohnányi und ein Heine-Abend auf dem Programm.

**Zur Einordnung:** „Theater“ kommt in den Briefen in 313 Passagen vor, „Oper“ in 19. Über seinen Geschmack sagt das wenig, denn er schrieb vor allem mit Autorinnen und Autoren, und oft geht es um Aufführungen eigener Stücke. Die Zahlen enthalten auch die Briefe an ihn. Ausgewertet habe ich nur Suchtreffer, nicht den ganzen Briefwechsel.

**Fazit:** Häufiger ging er ins Theater, das für ihn auch Beruf war. Die Liebeserklärung von 1930 gilt der Musik, belegt aber nicht, dass er lieber in die Oper ging.

## Frage 3: Und das Kino?

> wie schauts mit Kino aus?

*Verwendete Tools: `get_search_facets`, `search_documents` (Projekte `schnitzlertagebuch` und `schnitzlerbriefe`)*

**Das Kino ist die Überraschung: Schnitzler war ein eifriger Kinogänger, besonders in den 1920er-Jahren.** „Kino“ kommt im Tagebuch in 746 Passagen vor, öfter als „Theater“ (642), „Burgth.“ (498) oder „Oper“ (282). Dabei taucht das Kino erst in den späteren Jahrzehnten auf; mein frühester Treffer ist von 1908.

Die Zahlen sind nur grob vergleichbar. Theaterbesuche stehen oft nur unter dem Namen des Hauses, und manche Kino-Treffer betreffen Geschäftliches. Dass er insgesamt öfter im Kino als im Theater war, ist damit nicht bewiesen.

**Vom Staunen zur Gewohnheit**

- **[1908](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1908-05-15.html):** Im Prater mit Olga und Sohn Heini: „Riesenrad, Kinematograph“.
- **[1909](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1909-09-01.html):** Über Aufnahmen vom Zeppelin in Berlin: „Welche Wunder!“
- **[1914](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1914-12-14.html):** Über Filmvorführungen in der Urania: „Es gibt heute nichts interessanteres in Wien zu sehn.“
- **1920er:** Viele kurze Einträge, oft mit „C. P.“ oder „H. K.“ (wohl Clara Pollaczek und Hedy Kempny), manchmal [allein](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1927-09-22.html) oder weil er „[müd, arbeitsunlustig](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1924-01-12.html)“ war.

**Sein Urteil: gemischt**

- **Gerührt:** [1913](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1913-07-12.html) bringt ihn „eine kitschige Abschiedszene“ zum Weinen, [1922](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1922-09-28.html) notiert er: „Wie leicht bin ich ‚gerührt‘.“
- **Angetan:** *Erotikon* ist [1922](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1922-02-13.html) „ein besonders guter schwedischer Film“.
- **Verärgert:** *Wien bleibt Wien* findet er [1926](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1926-09-07.html) „idiotisch und verlogen“.

**Der Tonfilm**

Die Stimmen findet er [1929](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1929-12-31.html) „beinahe durchaus abscheulich“, und ihm fehlt die Musikbegleitung. [1930](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1930-04-09.html) ist ein anderer Tonfilm „beinahe unerträglich“, kurz darauf lobt er aber den „[ersten techn. guten](https://arthur-schnitzler.github.io/schnitzler-tagebuch-static/entry__1930-05-07.html)“.

Naheliegend wäre, dass ihm der Stummfilm wegen seines schlechten Gehörs entgegenkam. Das ist aber meine Vermutung, einen Beleg habe ich nicht gefunden.

**In den Briefen** kommt „Kino“ nur in drei Passagen vor. An Stefan Zweig schreibt er [1929](https://arthur-schnitzler.github.io/schnitzler-briefe-static/L03734.html), er habe die Verfilmung von dessen *Angst* im Kino gesehen; ein Pariser Blatt hatte die Vorlage offenbar ihm zugeschrieben.

## Frage 4: Abgleich mit dem Modellwissen

> vergleiche diese Befunde mit deinem eigenen Wissen

*Keine Tools verwendet. Diese Antwort beruht auf dem Trainingswissen des Modells und ist nicht mit Quellen belegt.*

**Die Befunde passen gut zu dem, was ich über Schnitzler weiß.** Das Folgende stammt, anders als bisher, aus meinem Trainingswissen und ist nicht an den lokalen Daten geprüft.

| Thema | Befund aus den Daten | Mein Wissen | Passt? |
| --- | --- | --- | --- |
| **Theater** | häufigster Ort der frühen Jahre, später auch Beruf | Sein Vater war Kehlkopfspezialist und behandelte Schauspieler und Sänger. *Liebelei* wurde 1895 am Burgtheater uraufgeführt. Er hatte Beziehungen mit Schauspielerinnen, etwa Adele Sandrock. | ja |
| **Oper und Musik** | große Liebe zur Musik, keine belegte Vorliebe für die Oper | Er spielte viel Klavier, auch vierhändig, und schätzte Mahler sehr. Olga war ausgebildete Sängerin. | ja, die Musik wirkt noch wichtiger |
| **Gehör** | Klagen ab 1900, später massiv | Er litt an Otosklerose mit Ohrgeräuschen, die schon in den 1890ern begann. | ja, der Beginn liegt wohl früher |
| **Kino** | sehr häufig, gemischte Urteile | Seine Kinoleidenschaft ist gut erforscht, auch die gemeinsamen Besuche mit Clara Katharina Pollaczek. | ja |

**Was in meinen Antworten zu kurz kam**

- **Musik im Werk:** *Leutnant Gustl* beginnt in einem Konzert, die Hauptfigur von *Der Weg ins Freie* ist Komponist, und in *Fräulein Else* sind Noten aus Schumanns *Carnaval* abgedruckt.
- **Film als Arbeit:** Er schrieb selbst Filmentwürfe, auch zur *Traumnovelle*. Zu Lebzeiten verfilmt wurden unter anderem *Liebelei* (1914 in Dänemark), *Anatol* (1921, DeMille), *Der junge Medardus* (1923) und *Fräulein Else* (1929).
- **Stummfilm:** Soweit ich mich erinnere, wollte er bei der *Liebelei*-Verfilmung möglichst wenige Zwischentitel. Seine Abneigung gegen den Tonfilm könnte also auch ästhetische Gründe haben, nicht nur das Gehör.

**Wo Vorsicht nötig ist**

- Mein Wissen ist keine unabhängige Bestätigung: Die Forschung dazu stützt sich großteils auf dasselbe Tagebuch.
- Eine Aussage Schnitzlers, dass er lieber in die Oper oder lieber ins Theater ging, kenne ich auch aus der Literatur nicht.

**Fazit:** Theater war Beruf und Milieu, Musik die private Liebe und Kino die Alltagsgewohnheit der späten Jahre. Diese Zuspitzung ist meine Deutung, kein Zitat.
