## Zasady tworzenia treści D&D

- Twórz treści po polsku, chyba że użytkownik wyraźnie poprosi o inny język. Zachowuj istniejące nazwy własne, nazwy plików, ścieżki, klucze właściwości, tagi i cytaty, chyba że użytkownik zleci ich tłumaczenie lub zmianę.
- Wyjątek: statblocki zawsze twórz po angielsku, włącznie z opisami cech, akcji, czarowania oraz mechaniką umieszczoną poza blokiem kodu. Pozostała treść notatki podlega zwykłym zasadom językowym.
- Wszystkie tworzone i edytowane pliki Markdown zapisuj w składni Obsidian Flavored Markdown. Przed pracą z Markdown użyj zainstalowanego skilla `obsidian-markdown`; sięgaj do jego lokalnych materiałów referencyjnych, gdy potrzebujesz szczegółów danej funkcji. Jeśli skill jest niedostępny, zgłoś potrzebę jego instalacji. Korzystaj z lokalnej instalacji bez pobierania źródła z internetu przy każdym zadaniu.
- Notatki w tym samym sejfie łącz wikilinkami ze ścieżką od katalogu głównego sejfu, np. `[[Światy/Aster/REFERENCE|Mapa świata Aster]]`. Każdy świat i kampania ma własny `REFERENCE.md`, więc link musi jednoznacznie wskazywać plik. Alias wyświetlany po `|` nie zmienia celu linku.
- W tabelach zapisuj separator aliasu jako `\|`, np. `[[Światy/Aster/REFERENCE\|Mapa świata Aster]]`. Osadzanie treści ma składnię `![[ścieżka/do/notatki]]`, a wyróżnione bloki — `> [!note]`. Stosuj te elementy, gdy pomagają przedstawić treść; zachowuj istniejący schemat właściwości YAML.
- Adresy zewnętrzne i pliki poza sejfem łącz standardowymi linkami Markdown. Ścieżki względne w takich linkach licz od pliku zawierającego link; ścieżki w wikilinkach licz od katalogu głównego sejfu. Lokalizacje folderów zapisuj jako jawne ścieżki, zamiast tworzyć wikilinki do nieistniejących notatek.

## Nawigacja po materiałach D&D

Przed tworzeniem lub rozwijaniem treści przeczytaj {{MAIN_REFERENCE_LINK}}. Ustal świat i kampanię na podstawie prośby użytkownika lub katalogu roboczego; w razie niejednoznaczności zapytaj. Następnie przeczytaj ich mapy `REFERENCE.md`, aby znaleźć właściwe źródła. Stosuj zapisane w mapach zasady uzupełniania lub zastępowania zasobów wspólnych.

Przy zakładaniu świata użyj skilla `setup-world`, przy zakładaniu kampanii — `setup-campaign`, a przy zamykaniu i rozliczaniu sesji — `wrap-up-session`. Zawsze zachowuj hierarchię świat → kampania → sesja. Przy tworzeniu lub przenoszeniu notatek o świecie i kampanii, zapisywaniu sesji lub aktualizowaniu osi czasu przeczytaj `references/vault-structure.md` ze skilla `setup-dnd-os`.
