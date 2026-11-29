import flet as ft, random, asyncio, json, urllib.request, gc

if not hasattr(ft, "Button"):
    ft.Button = ft.ElevatedButton

FIREBASE_URL = "https://" + "hizli-matematik-10492-default-rtdb" + ".europe-west1.firebasedatabase.app"

T = {
    "tr": {
        "ad": "Turkce", "baslik": "HIZLI MATEMATIK", "alt": "UNO Kartli Ders & Canli 1v1 Yarisi",
        "oyna": "OYNA", "magaza": "MAGAZA", "skor": "SKOR TABLOSU", "diller": "DILLER",
        "rekor": "EN YUKSEK SKORUN", "profDegis": "Profili Degistir", "profBas": "Oyuncu Profili",
        "adYer": "Adin (Max 20)", "kaydet": "KAYDET", "iptal": "Iptal", "kapat": "Kapat", "tamam": "Tamam",
        "tekrar": "TEKRAR OYNA", "can": "Can", "altin": "Altin", "dondur": "Dondur", "atla": "Atla",
        "durak": "DURAKLATILDI", "bitti": "OYUN BITTI", "puan": "PUAN", "dogru": "Dogru",
        "yanlis": "Yanlis", "bos": "Bos", "seviye": "Seviye", "kazandin": "KAZANDIN!",
        "kaybettin": "KAYBETTIN BIR DAHAKI SEFERE", "berabere": "BERABERE!", "sureDoldu": "SURE DOLDU!",
        "dogrusu": "Dogrusu", "harika": "Dogru!", "tek": "Tek Kisilik", "vs": "Canli 1v1 VS",
        "odaKur": "Oda Kur", "odaKatil": "Odaya Katil", "odaKodu": "Oda Kodu", "kodGir": "4 Haneli Kod Gir",
        "tiklaHazir": "TIKLA HAZIR", "hazir": "HAZIR", "rakipHazir": "Rakip Hazir!",
        "vsBaslat": "VS'YI BASLAT", "rakipBekleniyor": "Rakip bekleniyor...",
        "kaydetSor": "Skor kaydedilsin mi?", "kaydetBtn": "Skoru Kaydet", "kaydetmeBtn": "Kaydetme",
        "yetersiz": "Yetersiz altin!", "sureAkar": "Dikkat: Sure akmaya devam ediyor!",
        "kad": ("Ilkokul", "Ortaokul", "Lise", "Universite"), "sinif": ". Sinif",
        "modlar": ("Kolay", "Orta", "Zor", "Cok Zor"),
        "dersAd": {"mat": "Matematik", "tur": "Turkce", "edb": "Edebiyat", "fen": "Fen Bilimleri", "sos": "Sosyal Bilgiler", "ink": "Inkilap Tarihi", "tar": "Tarih", "cog": "Cografya", "ing": "Ingilizce", "din": "Din Kulturu", "fel": "Felsefe"},
        "magItem": ("Zaman Dondur (5s)", "50/50 Sik Eleme", "Ekstra Sure (+10s)", "Kalici +1 Can", "Soru Atla (1x)", "3 Soru 2X Puan"),
        "soruEk": "isleminin sonucu kactir?", "xBul": "ise x kactir?"
    },
    "en": {
        "ad": "English", "baslik": "FAST MATH", "alt": "UNO Card Subject & Live 1v1 Race",
        "oyna": "PLAY", "magaza": "SHOP", "skor": "LEADERBOARD", "diller": "LANGUAGES",
        "rekor": "HIGH SCORE", "profDegis": "Change Profile", "profBas": "Player Profile",
        "adYer": "Name (Max 20)", "kaydet": "SAVE", "iptal": "Cancel", "kapat": "Close", "tamam": "OK",
        "tekrar": "PLAY AGAIN", "can": "HP", "altin": "Gold", "dondur": "Freeze", "atla": "Skip",
        "durak": "PAUSED", "bitti": "GAME OVER", "puan": "PTS", "dogru": "Correct",
        "yanlis": "Wrong", "bos": "Empty", "seviye": "Level", "kazandin": "YOU WON!",
        "kaybettin": "YOU LOST BETTER LUCK NEXT TIME", "berabere": "DRAW!", "sureDoldu": "TIME IS UP!",
        "dogrusu": "Correct answer", "harika": "Correct!", "tek": "Single Player", "vs": "Live 1v1 VS",
        "odaKur": "Create Room", "odaKatil": "Join Room", "odaKodu": "Room Code", "kodGir": "Enter 4-Digit Code",
        "tiklaHazir": "CLICK READY", "hazir": "READY", "rakipHazir": "Opponent Ready!",
        "vsBaslat": "START VS", "rakipBekleniyor": "Waiting for opponent...",
        "kaydetSor": "Save your score?", "kaydetBtn": "Save Score", "kaydetmeBtn": "Don't Save",
        "yetersiz": "Not enough gold!", "sureAkar": "Warning: Timer keeps running!",
        "kad": ("Primary", "Middle School", "High School", "University"), "sinif": " Grade",
        "modlar": ("Easy", "Medium", "Hard", "Extreme"),
        "dersAd": {"mat": "Mathematics", "tur": "Language Arts", "edb": "Literature", "fen": "Science", "sos": "Social Studies", "ink": "History of Reform", "tar": "History", "cog": "Geography", "ing": "English", "din": "Religious Culture", "fel": "Philosophy"},
        "magItem": ("Freeze Time (5s)", "50/50 Eliminate", "Extra Time (+10s)", "Permanent +1 HP", "Skip Question (1x)", "2X Score (3 Qs)"),
        "soruEk": "what is the result?", "xBul": "find x:"
    }
}
T.update({
    "ru": {
        "ad": "Русский", "baslik": "БЫСТРАЯ МАТЕМАТИКА", "alt": "UNO Карты и Живая Дуэль 1на1",
        "oyna": "ИГРАТЬ", "magaza": "МАГАЗИН", "skor": "РЕЙТИНГ", "diller": "ЯЗЫКИ",
        "rekor": "РЕКОРД", "profDegis": "Изменить профиль", "profBas": "Профиль игрока",
        "adYer": "Имя (Макс 20)", "kaydet": "СОХРАНИТЬ", "iptal": "Отмена", "kapat": "Закрыть", "tamam": "ОК",
        "tekrar": "ЗАНОВО", "can": "Жизни", "altin": "Золото", "dondur": "Заморозка", "atla": "Пропуск",
        "durak": "ПАУЗА", "bitti": "ИГРА ОКОНЧЕНА", "puan": "ОЧКОВ", "dogru": "Верно",
        "yanlis": "Неверно", "bos": "Пропущено", "seviye": "Уровень", "kazandin": "ПОБЕДА!",
        "kaybettin": "ВЫ ПРОИГРАЛИ", "berabere": "НИЧЬЯ!", "sureDoldu": "ВРЕМЯ ВЫШЛО!",
        "dogrusu": "Правильный ответ", "harika": "Верно!", "tek": "Одиночная", "vs": "Живая Дуэль 1на1",
        "odaKur": "Создать комнату", "odaKatil": "Войти в комнату", "odaKodu": "Код комнаты", "kodGir": "Введите 4-значный код",
        "tiklaHazir": "НАЖМИ ГОТОВ", "hazir": "ГОТОВ", "rakipHazir": "Соперник готов!",
        "vsBaslat": "НАЧАТЬ ДУЭЛЬ", "rakipBekleniyor": "Ожидание соперника...",
        "kaydetSor": "Сохранить счет?", "kaydetBtn": "Сохранить", "kaydetmeBtn": "Не сохранять",
        "yetersiz": "Недостаточно золота!", "sureAkar": "Внимание: время идет!",
        "kad": ("Начальная", "Средняя школа", "Старшая школа", "Университет"), "sinif": " класс",
        "modlar": ("Легко", "Средне", "Сложно", "Эксперт"),
        "dersAd": {"mat": "Математика", "tur": "Родной язык", "edb": "Литература", "fen": "Наука", "sos": "Обществознание", "ink": "История реформ", "tar": "История", "cog": "География", "ing": "Английский язык", "din": "Культура религий", "fel": "Философия"},
        "magItem": ("Заморозка (5с)", "50/50 Убрать 2", "Время (+10с)", "+1 Жизнь навсегда", "Пропустить (1x)", "2X Очки (3 вопр.)"),
        "soruEk": "чему равно?", "xBul": "найдите x:"
    },
    "ko": {
        "ad": "한국어", "baslik": "빠른 수학", "alt": "UNO 카드 교과 & 실시간 1대1 대전",
        "oyna": "게임 시작", "magaza": "상점", "skor": "순위표", "diller": "언어",
        "rekor": "최고 점수", "profDegis": "프로필 변경", "profBas": "플레이어 프로필",
        "adYer": "이름 (최대 20자)", "kaydet": "저장", "iptal": "취소", "kapat": "닫기", "tamam": "확인",
        "tekrar": "다시 하기", "can": "생명", "altin": "골드", "dondur": "얼리기", "atla": "건너뛰기",
        "durak": "일시정지", "bitti": "게임 종료", "puan": "점", "dogru": "정답",
        "yanlis": "오답", "bos": "패스", "seviye": "레벨", "kazandin": "승리했습니다!",
        "kaybettin": "패배했습니다 다음 기회에", "berabere": "무승부!", "sureDoldu": "시간 초과!",
        "dogrusu": "정답", "harika": "정답!", "tek": "싱글 플레이", "vs": "실시간 1대1 대전",
        "odaKur": "방 만들기", "odaKatil": "방 참가하기", "odaKodu": "방 코드", "kodGir": "4자리 코드 입력",
        "tiklaHazir": "준비 클릭", "hazir": "준비 완료", "rakipHazir": "상대방 준비 완료!",
        "vsBaslat": "대전 시작", "rakipBekleniyor": "상대방을 기다리는 중...",
        "kaydetSor": "점수를 저장할까요?", "kaydetBtn": "점수 저장", "kaydetmeBtn": "저장 안 함",
        "yetersiz": "골드가 부족합니다!", "sureAkar": "주의: 시간이 계속 흐릅니다!",
        "kad": ("초등학교", "중학교", "고등학교", "대학교"), "sinif": "학년",
        "modlar": ("쉬움", "보통", "어려움", "매우 어려움"),
        "dersAd": {"mat": "수학", "tur": "국어", "edb": "문학", "fen": "과학", "sos": "사회", "ink": "근현대사", "tar": "역사", "cog": "지리", "ing": "영어", "din": "종교 문화", "fel": "철학"},
        "magItem": ("시간 정지 (5초)", "50/50 보기 제거", "시간 추가 (+10초)", "영구 생명 +1", "문제 건너뛰기", "3문제 2배 점수"),
        "soruEk": "계산 결과는?", "xBul": "x의 값은?"
    },
    "ja": {
        "ad": "日本語", "baslik": "高速数学", "alt": "UNOカード教科＆リアルタイム1対1対戦",
        "oyna": "プレイ", "magaza": "ショップ", "skor": "ランキング", "diller": "言語",
        "rekor": "ハイスコア", "profDegis": "プロフィール変更", "profBas": "プレイヤー設定",
        "adYer": "名前 (最大20文字)", "kaydet": "保存", "iptal": "キャンセル", "kapat": "閉じる", "tamam": "OK",
        "tekrar": "もう一度", "can": "ライフ", "altin": "ゴールド", "dondur": "フリーズ", "atla": "スキップ",
        "durak": "一時停止", "bitti": "ゲームオーバー", "puan": "点", "dogru": "正解",
        "yanlis": "不正解", "bos": "スキップ", "seviye": "レベル", "kazandin": "勝利！",
        "kaybettin": "敗北！次は頑張ろう", "berabere": "引き分け！", "sureDoldu": "時間切れ！",
        "dogrusu": "正解", "harika": "正解！", "tek": "シングル", "vs": "リアルタイム1対1対戦",
        "odaKur": "ルーム作成", "odaKatil": "ルーム参加", "odaKodu": "ルーム番号", "kodGir": "4桁の番号を入力",
        "tiklaHazir": "準備完了を押す", "hazir": "準備完了", "rakipHazir": "対戦相手の準備完了！",
        "vsBaslat": "対戦開始", "rakipBekleniyor": "対戦相手を待っています...",
        "kaydetSor": "スコアを保存しますか？", "kaydetBtn": "保存する", "kaydetmeBtn": "保存しない",
        "yetersiz": "ゴールド不足！", "sureAkar": "注意：時間は進んでいます！",
        "kad": ("小学校", "中学校", "高校", "大学"), "sinif": "年生",
        "modlar": ("簡単", "普通", "難しい", "激ムズ"),
        "dersAd": {"mat": "数学", "tur": "国語", "edb": "文学", "fen": "理科", "sos": "社会", "ink": "近代史", "tar": "歴史", "cog": "地理", "ing": "英語", "din": "宗教文化", "fel": "哲学"},
        "magItem": ("時間停止 (5秒)", "50/50 二択化", "時間延長 (+10秒)", "ライフ +1", "スキップ (1回)", "3問スコア2倍"),
        "soruEk": "計算結果は？", "xBul": "xの値は？"
    },
    "zh": {
        "ad": "中文", "baslik": "快速数学", "alt": "UNO卡牌学科与实时1v1对战",
        "oyna": "开始游戏", "magaza": "商店", "skor": "排行榜", "diller": "语言",
        "rekor": "最高分", "profDegis": "修改资料", "profBas": "玩家资料",
        "adYer": "名字 (最多20字)", "kaydet": "保存", "iptal": "取消", "kapat": "关闭", "tamam": "确定",
        "tekrar": "再玩一次", "can": "生命", "altin": "金币", "dondur": "冻结", "atla": "跳过",
        "durak": "已暂停", "bitti": "游戏结束", "puan": "分", "dogru": "正确",
        "yanlis": "错误", "bos": "跳过", "seviye": "等级", "kazandin": "你赢了！",
        "kaybettin": "你输了 下次加油", "berabere": "平局！", "sureDoldu": "时间到！",
        "dogrusu": "正确答案", "harika": "正确！", "tek": "单人模式", "vs": "实时1v1对战",
        "odaKur": "创建房间", "odaKatil": "加入房间", "odaKodu": "房间号", "kodGir": "输入4位房间号",
        "tiklaHazir": "点击准备", "hazir": "已准备", "rakipHazir": "对手已准备！",
        "vsBaslat": "开始对战", "rakipBekleniyor": "等待对手加入...",
        "kaydetSor": "是否保存分数？", "kaydetBtn": "保存分数", "kaydetmeBtn": "不保存",
        "yetersiz": "金币不足！", "sureAkar": "注意：时间仍在流逝！",
        "kad": ("小学", "初中", "高中", "大学"), "sinif": "年级",
        "modlar": ("简单", "中等", "困难", "地狱"),
        "dersAd": {"mat": "数学", "tur": "语文", "edb": "文学", "fen": "科学", "sos": "社会", "ink": "近现代史", "tar": "历史", "cog": "地理", "ing": "英语", "din": "宗教文化", "fel": "哲学"},
        "magItem": ("冻结时间 (5秒)", "50/50 排除两项", "加时 (+10秒)", "永久生命 +1", "跳过题目 (1次)", "3题双倍积分"),
        "soruEk": "结果是多少？", "xBul": "求x的值："
    }
})
T.update({
    "de": {
        "ad": "Deutsch", "baslik": "SCHNELLMATHE", "alt": "UNO-Karten Quiz & Live 1vs1 Duell",
        "oyna": "SPIELEN", "magaza": "SHOP", "skor": "RANGLISTE", "diller": "SPRACHEN",
        "rekor": "BESTLEISTUNG", "profDegis": "Profil andern", "profBas": "Spielerprofil",
        "adYer": "Name (Max 20)", "kaydet": "SPEICHERN", "iptal": "Abbrechen", "kapat": "Schliessen", "tamam": "OK",
        "tekrar": "NOCHMAL", "can": "Leben", "altin": "Gold", "dondur": "Einfrieren", "atla": "Uberspr.",
        "durak": "PAUSIERT", "bitti": "SPIEL VORBEI", "puan": "PKT", "dogru": "Richtig",
        "yanlis": "Falsch", "bos": "Leer", "seviye": "Stufe", "kazandin": "GEWONNEN!",
        "kaybettin": "VERLOREN VIEL GLUCK NACHSTES MAL", "berabere": "UNENTSCHIEDEN!", "sureDoldu": "ZEIT ABGELAUFEN!",
        "dogrusu": "Richtige Antwort", "harika": "Richtig!", "tek": "Einzelspieler", "vs": "Live 1vs1 Duell",
        "odaKur": "Raum erstellen", "odaKatil": "Raum beitreten", "odaKodu": "Raumcode", "kodGir": "4-stelligen Code eingeben",
        "tiklaHazir": "BEREIT KLICKEN", "hazir": "BEREIT", "rakipHazir": "Gegner ist bereit!",
        "vsBaslat": "DUELL STARTEN", "rakipBekleniyor": "Warte auf Gegner...",
        "kaydetSor": "Punkte speichern?", "kaydetBtn": "Speichern", "kaydetmeBtn": "Nicht speichern",
        "yetersiz": "Nicht genug Gold!", "sureAkar": "Achtung: Zeit lauft weiter!",
        "kad": ("Grundschule", "Mittelstufe", "Gymnasium", "Universitat"), "sinif": ". Klasse",
        "modlar": ("Leicht", "Mittel", "Schwer", "Extrem"),
        "dersAd": {"mat": "Mathematik", "tur": "Sprache", "edb": "Literatur", "fen": "Wissenschaft", "sos": "Sozialkunde", "ink": "Reformgeschichte", "tar": "Geschichte", "cog": "Geografie", "ing": "Englisch", "din": "Religionskultur", "fel": "Philosophie"},
        "magItem": ("Zeit einfrieren (5s)", "50/50 Joker", "Extra Zeit (+10s)", "Dauerhaft +1 Leben", "Frage uberspringen", "3 Fragen 2X Punkte"),
        "soruEk": "was ist das Ergebnis?", "xBul": "berechne x:"
    },
    "fr": {
        "ad": "Francais", "baslik": "MATHS RAPIDES", "alt": "Quiz UNO & Duel 1v1 en Direct",
        "oyna": "JOUER", "magaza": "BOUTIQUE", "skor": "CLASSEMENT", "diller": "LANGUES",
        "rekor": "MEILLEUR SCORE", "profDegis": "Changer profil", "profBas": "Profil Joueur",
        "adYer": "Nom (Max 20)", "kaydet": "ENREGISTRER", "iptal": "Annuler", "kapat": "Fermer", "tamam": "OK",
        "tekrar": "REJOUER", "can": "Vie", "altin": "Or", "dondur": "Geler", "atla": "Passer",
        "durak": "PAUSE", "bitti": "FIN DE PARTIE", "puan": "PTS", "dogru": "Juste",
        "yanlis": "Faux", "bos": "Passe", "seviye": "Niveau", "kazandin": "GAGNE !",
        "kaybettin": "PERDU A LA PROCHAINE FOIS", "berabere": "EGALITE !", "sureDoldu": "TEMPS ECOULE !",
        "dogrusu": "Bonne reponse", "harika": "Bravo !", "tek": "Solo", "vs": "Duel 1v1 en Direct",
        "odaKur": "Creer un salon", "odaKatil": "Rejoindre un salon", "odaKodu": "Code du salon", "kodGir": "Entrez le code a 4 chiffres",
        "tiklaHazir": "CLIQUER PRET", "hazir": "PRET", "rakipHazir": "Adversaire pret !",
        "vsBaslat": "LANCER LE DUEL", "rakipBekleniyor": "En attente d'un adversaire...",
        "kaydetSor": "Sauvegarder le score ?", "kaydetBtn": "Sauvegarder", "kaydetmeBtn": "Ne pas sauver",
        "yetersiz": "Or insuffisant !", "sureAkar": "Attention : le temps continue !",
        "kad": ("Primaire", "College", "Lycee", "Universite"), "sinif": "e Annee",
        "modlar": ("Facile", "Moyen", "Difficile", "Extreme"),
        "dersAd": {"mat": "Mathematiques", "tur": "Langue", "edb": "Litterature", "fen": "Sciences", "sos": "Etudes Sociales", "ink": "Histoire des Reformes", "tar": "Histoire", "cog": "Geographie", "ing": "Anglais", "din": "Culture Religieuse", "fel": "Philosophie"},
        "magItem": ("Geler le temps (5s)", "50/50 Eliminer 2", "Temps (+10s)", "+1 Vie permanente", "Passer (1x)", "Score 2X (3 Qs)"),
        "soruEk": "quel est le resultat ?", "xBul": "trouve x :"
    },
    "it": {
        "ad": "Italiano", "baslik": "MATEMATICA VELOCE", "alt": "Quiz Carte UNO & Sfida 1v1 Live",
        "oyna": "GIOCA", "magaza": "NEGOZIO", "skor": "CLASSIFICA", "diller": "LINGUE",
        "rekor": "RECORD", "profDegis": "Cambia Profilo", "profBas": "Profilo Giocatore",
        "adYer": "Nome (Max 20)", "kaydet": "SALVA", "iptal": "Annulla", "kapat": "Chiudi", "tamam": "OK",
        "tekrar": "RIGIOCA", "can": "Vite", "altin": "Oro", "dondur": "Congela", "atla": "Salta",
        "durak": "IN PAUSA", "bitti": "GAME OVER", "puan": "PTI", "dogru": "Esatte",
        "yanlis": "Errate", "bos": "Saltate", "seviye": "Livello", "kazandin": "HAI VINTO!",
        "kaybettin": "HAI PERSO RITENTA", "berabere": "PAREGGIO!", "sureDoldu": "TEMPO SCADUTO!",
        "dogrusu": "Risposta esatta", "harika": "Esatto!", "tek": "Giocatore Singolo", "vs": "Sfida 1v1 Live",
        "odaKur": "Crea Stanza", "odaKatil": "Unisciti alla Stanza", "odaKodu": "Codice Stanza", "kodGir": "Inserisci codice a 4 cifre",
        "tiklaHazir": "CLICCA PRONTO", "hazir": "PRONTO", "rakipHazir": "Avversario Pronto!",
        "vsBaslat": "AVVIA SFIDA", "rakipBekleniyor": "In attesa dell'avversario...",
        "kaydetSor": "Salvare il punteggio?", "kaydetBtn": "Salva", "kaydetmeBtn": "Non salvare",
        "yetersiz": "Oro insufficiente!", "sureAkar": "Attenzione: il tempo scorre!",
        "kad": ("Elementari", "Medie", "Superiori", "Universita"), "sinif": " Anno",
        "modlar": ("Facile", "Medio", "Difficile", "Estremo"),
        "dersAd": {"mat": "Matematica", "tur": "Lingua", "edb": "Letteratura", "fen": "Scienze", "sos": "Studi Sociali", "ink": "Storia delle Riforme", "tar": "Storia", "cog": "Geografia", "ing": "Inglese", "din": "Cultura Religiosa", "fel": "Filosofia"},
        "magItem": ("Congela Tempo (5s)", "50/50 Elimina 2", "Tempo Extra (+10s)", "+1 Vita permanente", "Salta Domanda (1x)", "Punti 2X (3 Dom.)"),
        "soruEk": "qual e il risultato?", "xBul": "trova x:"
    },
    "es": {
        "ad": "Espanol", "baslik": "MATE RAPIDA", "alt": "Quiz Cartas UNO y Duelo 1v1 en Vivo",
        "oyna": "JUGAR", "magaza": "TIENDA", "skor": "CLASIFICACION", "diller": "IDIOMAS",
        "rekor": "RECORD", "profDegis": "Cambiar Perfil", "profBas": "Perfil de Jugador",
        "adYer": "Nombre (Max 20)", "kaydet": "GUARDAR", "iptal": "Cancelar", "kapat": "Cerrar", "tamam": "OK",
        "tekrar": "JUGAR DE NUEVO", "can": "Vida", "altin": "Oro", "dondur": "Congelar", "atla": "Saltar",
        "durak": "PAUSADO", "bitti": "FIN DEL JUEGO", "puan": "PTS", "dogru": "Correctas",
        "yanlis": "Incorrectas", "bos": "Saltadas", "seviye": "Nivel", "kazandin": "GANASTE!",
        "kaybettin": "PERDISTE SUERTE LA PROXIMA", "berabere": "EMPATE!", "sureDoldu": "TIEMPO AGOTADO!",
        "dogrusu": "Respuesta correcta", "harika": "Correcto!", "tek": "Un Jugador", "vs": "Duelo 1v1 en Vivo",
        "odaKur": "Crear Sala", "odaKatil": "Unirse a Sala", "odaKodu": "Codigo de Sala", "kodGir": "Ingresa codigo de 4 digitos",
        "tiklaHazir": "CLIC LISTO", "hazir": "LISTO", "rakipHazir": "Rival Listo!",
        "vsBaslat": "INICIAR DUELO", "rakipBekleniyor": "Esperando al rival...",
        "kaydetSor": "Guardar puntuacion?", "kaydetBtn": "Guardar", "kaydetmeBtn": "No guardar",
        "yetersiz": "Oro insuficiente!", "sureAkar": "Atencion: el tiempo sigue!",
        "kad": ("Primaria", "Secundaria", "Bachillerato", "Universidad"), "sinif": " Grado",
        "modlar": ("Facil", "Medio", "Dificil", "Extremo"),
        "dersAd": {"mat": "Matematicas", "tur": "Lengua", "edb": "Literatura", "fen": "Ciencias", "sos": "Estudios Sociales", "ink": "Historia de Reformas", "tar": "Historia", "cog": "Geografia", "ing": "Ingles", "din": "Cultura Religiosa", "fel": "Filosofia"},
        "magItem": ("Congelar Tiempo (5s)", "50/50 Eliminar 2", "Tiempo Extra (+10s)", "+1 Vida permanente", "Saltar Pregunta (1x)", "Puntos 2X (3 Preg.)"),
        "soruEk": "cual es el resultado?", "xBul": "halla x:"
    }
})
SORULAR = {
    "sos": [
        {"tr": ("Yon bulmak icin hangi alet kullanilir?", "Pusula", ("Termometre", "Barometre", "Kronometre")),
         "en": ("Which tool is used to find directions?", "Compass", ("Thermometer", "Barometer", "Stopwatch")),
         "ru": ("Какой прибор используют для определения сторон света?", "Компас", ("Термометр", "Барометр", "Секундомер")),
         "ko": ("방향을 찾을 때 사용하는 도구는?", "나침반", ("온도계", "기압계", "초시계")),
         "ja": ("方角を知るために使う道具は？", "羅針盤", ("温度計", "気圧計", "時計")),
         "zh": ("用来辨别方向的工具是什么？", "指南针", ("温度计", "气压计", "秒表")),
         "de": ("Welches Werkzeug zeigt die Himmelsrichtung?", "Kompass", ("Thermometer", "Barometer", "Stoppuhr")),
         "fr": ("Quel outil indique la direction ?", "Boussole", ("Thermometre", "Barometre", "Chronometre")),
         "it": ("Quale strumento indica la direzione?", "Bussola", ("Termometro", "Barometro", "Cronometro")),
         "es": ("¿Que instrumento indica la direccion?", "Brujula", ("Termometro", "Barometro", "Cronometro"))},
        {"tr": ("Dunya uzerinde kac kita vardir?", "7", ("5", "6", "8")),
         "en": ("How many continents are there on Earth?", "7", ("5", "6", "8")),
         "ru": ("Сколько континентов на Земле?", "7", ("5", "6", "8")),
         "ko": ("지구에는 몇 개의 대륙이 있나요?", "7", ("5", "6", "8")),
         "ja": ("地球にはいくつの大陸がありますか？", "7", ("5", "6", "8")),
         "zh": ("地球上有多少个大洲？", "7", ("5", "6", "8")),
         "de": ("Wie viele Kontinente gibt es auf der Erde?", "7", ("5", "6", "8")),
         "fr": ("Combien y a-t-il de continents sur Terre ?", "7", ("5", "6", "8")),
         "it": ("Quanti continenti ci sono sulla Terra?", "7", ("5", "6", "8")),
         "es": ("¿Cuantos continentes hay en la Tierra?", "7", ("5", "6", "8"))}
    ],
    "ink": [
        {"tr": ("Turkiye Cumhuriyeti hangi yil ilan edildi?", "1923", ("1919", "1920", "1922")),
         "en": ("In what year was the Republic of Turkiye proclaimed?", "1923", ("1919", "1920", "1922")),
         "ru": ("В каком году была провозглашена Турецкая Республика?", "1923", ("1919", "1920", "1922")),
         "ko": ("튀르키예 공화국은 몇 년에 선포되었나요?", "1923", ("1919", "1920", "1922")),
         "ja": ("トルコ共和国は何年に宣言されましたか？", "1923", ("1919", "1920", "1922")),
         "zh": ("土耳其共和国于哪一年成立？", "1923", ("1919", "1920", "1922")),
         "de": ("In welchem Jahr wurde die Republik Turkei ausgerufen?", "1923", ("1919", "1920", "1922")),
         "fr": ("En quelle annee la Republique de Turquie fut-elle proclamee ?", "1923", ("1919", "1920", "1922")),
         "it": ("In che anno fu proclamata la Repubblica di Turchia?", "1923", ("1919", "1920", "1922")),
         "es": ("¿En que ano se proclamo la Republica de Turquia?", "1923", ("1919", "1920", "1922"))},
        {"tr": ("TBMM hangi tarihte acilmistir?", "23 Nisan 1920", ("19 Mayis 1919", "29 Ekim 1923", "30 Agustos 1922")),
         "en": ("When was the Grand National Assembly (TBMM) opened?", "23 April 1920", ("19 May 1919", "29 October 1923", "30 August 1922")),
         "ru": ("Когда открылось Великое национальное собрание (ВНСТ)?", "23 апреля 1920", ("19 мая 1919", "29 октября 1923", "30 августа 1922")),
         "ko": ("튀르키예 대국민의회(TBMM)는 언제 개원했나요?", "1920년 4월 23일", ("1919년 5월 19일", "1923년 10월 29일", "1922년 8월 30일")),
         "ja": ("トルコ大国民議会はいつ開かれましたか？", "1920年4月23日", ("1919年5月19日", "1923年10月29日", "1922年8月30日")),
         "zh": ("土耳其大国民议会于何时开幕？", "1920年4月23日", ("1919年5月19日", "1923年10月29日", "1922年8月30日")),
         "de": ("Wann wurde die Grosse Nationalversammlung eroffnet?", "23. April 1920", ("19. Mai 1919", "29. Oktober 1923", "30. August 1922")),
         "fr": ("Quand la Grande Assemblee nationale fut-elle ouverte ?", "23 avril 1920", ("19 mai 1919", "29 octobre 1923", "30 aout 1922")),
         "it": ("Quando fu aperta la Grande Assemblea Nazionale?", "23 aprile 1920", ("19 maggio 1919", "29 ottobre 1923", "30 agosto 1922")),
         "es": ("¿Cuando se inauguro la Gran Asamblea Nacional?", "23 de abril de 1920", ("19 de mayo de 1919", "29 de octubre de 1923", "30 de agosto de 1922"))}
    ],
    "tar": [
        {"tr": ("Istanbul kac yilinda fethedildi?", "1453", ("1071", "1299", "1923")),
         "en": ("In what year was Istanbul conquered?", "1453", ("1071", "1299", "1923")),
         "ru": ("В каком году был завоеван Стамбул?", "1453", ("1071", "1299", "1923")),
         "ko": ("이스탄불은 몇 년에 정복되었나요?", "1453", ("1071", "1299", "1923")),
         "ja": ("イスタンブールは何年に征服されましたか？", "1453", ("1071", "1299", "1923")),
         "zh": ("伊斯坦布尔于哪一年被攻克？", "1453", ("1071", "1299", "1923")),
         "de": ("In welchem Jahr wurde Istanbul erobert?", "1453", ("1071", "1299", "1923")),
         "fr": ("En quelle annee Istanbul fut-elle conquise ?", "1453", ("1071", "1299", "1923")),
         "it": ("In che anno fu conquistata Istanbul?", "1453", ("1071", "1299", "1923")),
         "es": ("¿En que ano fue conquistada Estambul?", "1453", ("1071", "1299", "1923"))},
        {"tr": ("Yaziyi tarihte ilk icat eden uygarlik hangisidir?", "Sumerler", ("Hititler", "Misirlilar", "Lidyalilar")),
         "en": ("Which civilization first invented writing?", "Sumerians", ("Hittites", "Egyptians", "Lydians")),
         "ru": ("Какая цивилизация первой изобрела письменность?", "Шумеры", ("Хетты", "Египтяне", "Лидийцы")),
         "ko": ("역사상 최초로 문자를 발명한 문명은?", "수메르 문명", ("히타이트", "이집트", "리디아")),
         "ja": ("歴史上最初に文字を発明した文明は？", "シュメール文明", ("ヒッタイト", "エジプト", "リディア")),
         "zh": ("历史上最早发明文字的文明是？", "苏美尔文明", ("赫梯文明", "古埃及", "吕底亚")),
         "de": ("Welche Zivilisation erfand zuerst die Schrift?", "Sumerer", ("Hethiter", "Agypter", "Lyder")),
         "fr": ("Quelle civilisation a invente l'ecriture en premier ?", "Sumeriens", ("Hittites", "Egyptiens", "Lydiens")),
         "it": ("Quale civilta invento per prima la scrittura?", "Sumeri", ("Ittiti", "Egizi", "Lidi")),
         "es": ("¿Que civilizacion invento primero la escritura?", "Sumerios", ("Hititas", "Egipcios", "Lidios"))}
    ],
    "cog": [
        {"tr": ("Dunyanin en uzun nehri hangisidir?", "Nil Nehri", ("Amazon", "Firat", "Tuna")),
         "en": ("What is the longest river in the world?", "Nile River", ("Amazon", "Euphrates", "Danube")),
         "ru": ("Какая самая длинная река в мире?", "Нил", ("Амазонка", "Евфрат", "Дунай")),
         "ko": ("세계에서 가장 긴 강은 무엇인가요?", "나일강", ("아마존강", "유프라테스강", "다뉴브강")),
         "ja": ("世界で最も長い川は何ですか？", "ナイル川", ("アマゾン川", "ユーフラテス川", "ドナウ川")),
         "zh": ("世界上最长的河流是什么？", "尼罗河", ("亚马逊河", "幼发拉底河", "多瑙河")),
         "de": ("Welcher ist der langste Fluss der Welt?", "Nil", ("Amazonas", "Euphrat", "Donau")),
         "fr": ("Quel est le plus long fleuve du monde ?", "Le Nil", ("Amazone", "Euphrate", "Danube")),
         "it": ("Qual e il fiume piu lungo del mondo?", "Nilo", ("Rio delle Amazzoni", "Eufrate", "Danubio")),
         "es": ("¿Cual es el rio mas largo del mundo?", "Rio Nilo", ("Amazonas", "Eufrates", "Danubio"))},
        {"tr": ("Dunyanin en yuksek dagi hangisidir?", "Everest", ("Agri Dagi", "K2", "Alpler")),
         "en": ("What is the highest mountain on Earth?", "Mount Everest", ("Mount Ararat", "K2", "Alps")),
         "ru": ("Какая самая высокая гора на Земле?", "Эверест", ("Арарат", "Чогори", "Альпы")),
         "ko": ("지구에서 가장 높은 산은 무엇인가요?", "에베레스트산", ("아라라트산", "K2", "알프스산")),
         "ja": ("地球で最も高い山は何ですか？", "エベレスト", ("アララト山", "K2", "アルプス")),
         "zh": ("地球上最高的山峰是什么？", "珠穆朗玛峰", ("亚拉腊山", "乔戈里峰", "阿尔卑斯山")),
         "de": ("Welcher ist der hochste Berg der Erde?", "Mount Everest", ("Ararat", "K2", "Alpen")),
         "fr": ("Quelle est la plus haute montagne du monde ?", "Mont Everest", ("Mont Ararat", "K2", "Alpes")),
         "it": ("Qual e la montagna piu alta della Terra?", "Monte Everest", ("Ararat", "K2", "Alpi")),
         "es": ("¿Cual es la montana mas alta de la Tierra?", "Monte Everest", ("Ararat", "K2", "Alpes"))}
    ]
}
SORULAR.update({
    "tur": [
        {"tr": ("'Hizli' kelimesinin zit anlamlisi nedir?", "Yavas", ("Cabuk", "Seri", "Atik")),
         "en": ("What is the opposite of 'Fast'?", "Slow", ("Quick", "Rapid", "Swift")),
         "ru": ("Антоним слова 'Быстрый'?", "Медленный", ("Скорый", "Шустрый", "Резвый")),
         "ko": ("'빠르다'의 반대말은 무엇인가요?", "느리다", ("재빠르다", "신속하다", "민첩하다")),
         "ja": ("「速い」の反対語は何ですか？", "遅い", ("素早い", "迅速", "機敏")),
         "zh": ("“快”的反义词是什么？", "慢", ("迅速", "敏捷", "飞快")),
         "de": ("Was ist das Gegenteil von 'Schnell'?", "Langsam", ("Rasch", "Flink", "Hurtig")),
         "fr": ("Quel est le contraire de 'Rapide' ?", "Lent", ("Vite", "Agile", "Prompt")),
         "it": ("Qual e il contrario di 'Veloce'?", "Lento", ("Rapido", "Svelto", "Lesto")),
         "es": ("¿Cual es el antonimo de 'Rapido'?", "Lento", ("Veloz", "Agil", "Pronto"))}
    ],
    "edb": [
        {"tr": ("'Suc ve Ceza' romaninin yazari kimdir?", "Dostoyevski", ("Tolstoy", "Cehov", "Gogol")),
         "en": ("Who wrote the novel 'Crime and Punishment'?", "Dostoevsky", ("Tolstoy", "Chekhov", "Gogol")),
         "ru": ("Кто написал роман 'Преступление и наказание'?", "Достоевский", ("Толстой", "Чехов", "Гоголь")),
         "ko": ("소설 '죄와 벌'의 작가는 누구인가요?", "도스토옙스키", ("톨스토이", "체호프", "고골")),
         "ja": ("小説『罪と罰』の作者は誰ですか？", "ドストエフスキー", ("トルストイ", "チェーホフ", "ゴーゴリ")),
         "zh": ("小说《罪与罚》的作者是谁？", "陀思妥耶夫斯基", ("托尔斯泰", "契诃夫", "果戈理")),
         "de": ("Wer schrieb den Roman 'Schuld und Suhne'?", "Dostojewski", ("Tolstoi", "Tschechow", "Gogol")),
         "fr": ("Qui a ecrit le roman 'Crime et Chatiment' ?", "Dostoievski", ("Tolstoi", "Tchekhov", "Gogol")),
         "it": ("Chi ha scritto il romanzo 'Delitto e castigo'?", "Dostoevskij", ("Tolstoj", "Cechov", "Gogol")),
         "es": ("¿Quien escribio la novela 'Crimen y castigo'?", "Dostoievski", ("Tolstoi", "Chejov", "Gogol"))}
    ],
    "fen": [
        {"tr": ("Suyun kimyasal formulu nedir?", "H2O", ("CO2", "NaCl", "O2")),
         "en": ("What is the chemical formula of water?", "H2O", ("CO2", "NaCl", "O2")),
         "ru": ("Какова химическая формула воды?", "H2O", ("CO2", "NaCl", "O2")),
         "ko": ("물의 화학식은 무엇인가요?", "H2O", ("CO2", "NaCl", "O2")),
         "ja": ("水の化学式は何ですか？", "H2O", ("CO2", "NaCl", "O2")),
         "zh": ("水的化学式是什么？", "H2O", ("CO2", "NaCl", "O2")),
         "de": ("Was ist die chemische Formel von Wasser?", "H2O", ("CO2", "NaCl", "O2")),
         "fr": ("Quelle est la formule chimique de l'eau ?", "H2O", ("CO2", "NaCl", "O2")),
         "it": ("Qual e la formula chimica dell'acqua?", "H2O", ("CO2", "NaCl", "O2")),
         "es": ("¿Cual es la formula quimica del agua?", "H2O", ("CO2", "NaCl", "O2"))},
        {"tr": ("Gunes sistemindeki en buyuk gezegen hangisidir?", "Jupiter", ("Mars", "Venus", "Saturn")),
         "en": ("What is the largest planet in the Solar System?", "Jupiter", ("Mars", "Venus", "Saturn")),
         "ru": ("Какая самая большая планета в Солнечной системе?", "Юпитер", ("Марс", "Венера", "Сатурн")),
         "ko": ("태양계에서 가장 큰 행성은 무엇인가요?", "목성", ("화성", "금성", "토성")),
         "ja": ("太陽系で最も大きい惑星は何ですか？", "木星", ("火星", "金星", "土星")),
         "zh": ("太阳系中最大的行星是什么？", "木星", ("火星", "金星", "土星")),
         "de": ("Welcher ist der grosste Planet im Sonnensystem?", "Jupiter", ("Mars", "Venus", "Saturn")),
         "fr": ("Quelle est la plus grande planete du systeme solaire ?", "Jupiter", ("Mars", "Venus", "Saturne")),
         "it": ("Qual e il pianeta piu grande del sistema solare?", "Giove", ("Marte", "Venere", "Saturno")),
         "es": ("¿Cual es el planeta mas grande del sistema solar?", "Jupiter", ("Marte", "Venus", "Saturno"))}
    ],
    "ing": [
        {"tr": ("Ingilizce 'Apple' kelimesinin anlami nedir?", "Elma", ("Armut", "Muz", "Portakal")),
         "en": ("Which word is a fruit?", "Apple", ("Chair", "Table", "Book")),
         "ru": ("Перевод английского слова 'Apple'?", "Яблоко", ("Груша", "Банан", "Апельсин")),
         "ko": ("영어 단어 'Apple'의 뜻은 무엇인가요?", "사과", ("배", "바나나", "오렌지")),
         "ja": ("英単語「Apple」の意味は何ですか？", "りんご", ("梨", "バナナ", "オレンジ")),
         "zh": ("英文单词“Apple”的意思是什么？", "苹果", ("梨", "香蕉", "橙子")),
         "de": ("Was bedeutet das englische Wort 'Apple'?", "Apfel", ("Birne", "Banane", "Orange")),
         "fr": ("Que signifie le mot anglais 'Apple' ?", "Pomme", ("Poire", "Banane", "Orange")),
         "it": ("Cosa significa la parola inglese 'Apple'?", "Mela", ("Pera", "Banana", "Arancia")),
         "es": ("¿Que significa la palabra en ingles 'Apple'?", "Manzana", ("Pera", "Platano", "Naranja"))}
    ],
    "din": [
        {"tr": ("Islam dininin kutsal kitabi hangisidir?", "Kur'an-i Kerim", ("Tevrat", "Zebur", "Incil")),
         "en": ("What is the holy book of Islam?", "The Holy Quran", ("Torah", "Psalms", "Bible")),
         "ru": ("Как называется священная книга ислама?", "Священный Коран", ("Тора", "Псалтирь", "Библия")),
         "ko": ("이슬람교의 경전은 무엇인가요?", "쿠란", ("토라", "시편", "성경")),
         "ja": ("イスラム教の聖典は何ですか？", "クルアーン", ("トーラー", "詩篇", "聖書")),
         "zh": ("伊斯兰教的经典是什么？", "古兰经", ("妥拉", "诗篇", "圣经")),
         "de": ("Wie heisst das heilige Buch des Islam?", "Der Heilige Koran", ("Tora", "Psalter", "Bibel")),
         "fr": ("Quel est le livre sacre de l'Islam ?", "Le Saint Coran", ("Torah", "Psaumes", "Bible")),
         "it": ("Qual e il libro sacro dell'Islam?", "Il Sacro Corano", ("Torah", "Salmi", "Bibbia")),
         "es": ("¿Cual es el libro sagrado del Islam?", "El Sagrado Coran", ("Tora", "Salmos", "Biblia"))}
    ],
    "fel": [
        {"tr": ("'Dusunuyorum, oyleyse varim' sozu kime aittir?", "Descartes", ("Sokrates", "Platon", "Aristoteles")),
         "en": ("Who said 'I think, therefore I am'?", "Descartes", ("Socrates", "Plato", "Aristotle")),
         "ru": ("Кому принадлежит фраза 'Я мыслю, следовательно, я существую'?", "Декарт", ("Сократ", "Платон", "Аристотель")),
         "ko": ("'나는 생각한다, 고로 존재한다'라는 말을 남긴 철학자는?", "데카르트", ("소크라테스", "플라톤", "아리스토텔레스")),
         "ja": ("「我思う、ゆえに我あり」と言った哲学者は誰ですか？", "デカルト", ("ソクラテス", "プラトン", "アリストテレス")),
         "zh": ("“我思故我在”是哪位哲学家的名言？", "笛卡尔", ("苏格拉底", "柏拉图", "亚里士多德")),
         "de": ("Wer sagte 'Ich denke, also bin ich'?", "Descartes", ("Sokrates", "Platon", "Aristoteles")),
         "fr": ("Qui a dit 'Je pense, donc je suis' ?", "Descartes", ("Socrate", "Platon", "Aristote")),
         "it": ("Chi disse 'Penso, dunque sono'?", "Cartesio", ("Socrate", "Platone", "Aristotele")),
         "es": ("¿Quien dijo 'Pienso, luego existo'?", "Descartes", ("Socrates", "Platon", "Aristoteles"))}
    ]
})
def sinif_dersleri(kad_idx, sin_idx):
    # kad_idx: 0=Ilkokul(1-4), 1=Ortaokul(5-8), 2=Lise(9-12), 3=Universite(1-4)
    if kad_idx == 0:
        return ["mat", "tur", "fen", "sos", "ing", "din"]
    if kad_idx == 1:
        return ["mat", "tur", "fen", "ink" if sin_idx == 3 else "sos", "ing", "din"]
    if kad_idx == 2:
        if sin_idx == 0:
            return ["mat", "edb", "fen", "tar", "cog", "ing", "din"]
        return ["mat", "edb", "fen", "tar", "cog", "ing", "din", "fel"]
    return ["mat", "edb", "fen", "tar", "cog", "ing", "din", "fel"]

async def main(page: ft.Page):
    page.title = "Fast Math & Global Quiz"
    page.bgcolor = "#121225"
    page.padding = 0
        page.show_dialog = page.open
    page.pop_dialog = lambda: page.close(page.dialog) if page.dialog else None

    uno = ("#e74c3c", "#2980b9", "#27ae60", "#f39c12")
    sik_renk = ("#c0392b", "#1f618d", "#1e8449", "#d68910")
    harfler = ("A", "B", "C", "D")

    prof = {"isim": "", "kadIdx": 1, "sinIdx": 1, "kayitli": False, "dil": "tr"}
    try:
        kp = await page.client_storage.get_async("hm_prof")
        if isinstance(kp, dict) and kp.get("kayitli"):
            prof.update(kp)
    except Exception:
        pass

    def L():
        return T.get(prof["dil"], T["tr"])

    d = {
        "mod": "solo", "zorIdx": 1, "dersKod": "mat", "puan": 0, "can": 3, "svy": 1,
        "dc": "", "kalan": 12.0, "max": 12.0, "donma": 0.0, "aktif": False,
        "dur": False, "altin": 50, "rekor": 0, "kombo": 0, "jd": 1, "js": 0,
        "ja": 1, "je": 1, "jc": 0, "cift_puan": 0, "soru": "12 + 8 = ?",
        "simge": "M", "renk": "#e74c3c", "yerel_skorlar": list(),
        "dogru": 0, "yanlis": 0, "bos": 0, "top_sure": 0.0,
        "oda": "", "rol": "", "rakip_ad": "", "ben_hazir": False,
        "rakip_hazir_bildirim": 0.0, "vs_bitti_gosterildi": False,
        "siklar": list(), "sorulanlar": set()
    }

    konfeti_katman = ft.Stack(width=360, height=640)
    konfeti_renkler = ("#ff4757", "#ffd32a", "#00b894", "#0984e3", "#a29bfe", "#ff6b81", "#00cec9", "#fdcb6e")

    async def konfeti_patlat():
        konfeti_katman.controls.clear()
        parcalar = [{"k": ft.Container(width=random.uniform(6, 12), height=random.uniform(6, 12), bgcolor=random.choice(konfeti_renkler), border_radius=4, left=180 + random.uniform(-60, 60), top=610.0), "x": 180 + random.uniform(-60, 60), "y": 610.0, "vx": random.uniform(-7.5, 7.5), "vy": random.uniform(-19.0, -10.0)} for _ in range(45)]
        for p in parcalar:
            konfeti_katman.controls.append(p["k"])
        page.update()
        for _ in range(38):
            await asyncio.sleep(0.03)
            for p in parcalar:
                p["x"] += p["vx"]
                p["y"] += p["vy"]
                p["vy"] += 0.78
                p["k"].left = p["x"]
                p["k"].top = p["y"]
            page.update()
        konfeti_katman.controls.clear()
        gc.collect()
        page.update()

    def fb_get(yol):
        try:
            res = urllib.request.urlopen(f"{FIREBASE_URL}/{yol}.json", timeout=5).read().decode("utf-8")
            return json.loads(res)
        except Exception:
            return None

    def fb_put(yol, veri):
        try:
            req = urllib.request.Request(f"{FIREBASE_URL}/{yol}.json", data=json.dumps(veri).encode("utf-8"), headers={"Content-Type": "application/json"}, method="PUT")
            urllib.request.urlopen(req, timeout=5)
            return True
        except Exception:
            return False

    def fb_patch(yol, veri):
        try:
            req = urllib.request.Request(f"{FIREBASE_URL}/{yol}.json", data=json.dumps(veri).encode("utf-8"), headers={"Content-Type": "application/json"}, method="PATCH")
            urllib.request.urlopen(req, timeout=5)
            return True
        except Exception:
            return False

    def skoru_kaydet_bulut(isim, skor):
        if skor <= 0:
            return
        d["yerel_skorlar"] = sorted(d["yerel_skorlar"] + [{"isim": isim, "skor": skor}], key=lambda x: x["skor"], reverse=True)[:10]
        try:
            req = urllib.request.Request(FIREBASE_URL + "/skorlar.json", data=json.dumps({"isim": isim, "skor": skor}).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
            urllib.request.urlopen(req, timeout=5)
        except Exception:
            pass

    def skorlari_getir():
        liste = list(d["yerel_skorlar"])
        ham = fb_get("skorlar")
        if isinstance(ham, dict):
            en_iyiler = {}
            for v in ham.values():
                if isinstance(v, dict) and "isim" in v and "skor" in v:
                    ad, sk = str(v["isim"]), int(v["skor"])
                    if ad not in en_iyiler or sk > en_iyiler[ad]:
                        en_iyiler[ad] = sk
            liste = [{"isim": k, "skor": v} for k, v in en_iyiler.items()]
        return sorted(liste, key=lambda x: x["skor"], reverse=True)[:10]
    t0 = L()
    menu_rekor_txt = ft.Text(f"{t0['rekor']}: {d['rekor']}", size=15, weight=ft.FontWeight.BOLD, color="#ffd32a")
    m_baslik_txt = ft.Text(t0["baslik"], size=26, weight=ft.FontWeight.BOLD, color="white")
    m_alt_txt = ft.Text(t0["alt"], size=13, color="#a2a8d3")
    btn_oyna = ft.Button(t0["oyna"], bgcolor="#0984e3", color="white", width=240, height=52, on_click=lambda _: oyna_tikla())
    btn_magaza = ft.Button(t0["magaza"], bgcolor="#ffd32a", color="#121225", width=240, height=44, on_click=lambda e: magaza(e))
    btn_skor = ft.Button(t0["skor"], bgcolor="#6c5ce7", color="white", width=240, height=44, on_click=lambda e: skor_tablosu_ac(e))
    btn_dil = ft.Button(f"{t0['diller']} ({t0['ad']})", bgcolor="#00b894", color="white", width=240, height=44, on_click=lambda _: dil_ac())

    def prof_metin_yap():
        t = L()
        bas = 1 if prof["kadIdx"] == 0 else (5 if prof["kadIdx"] == 1 else (9 if prof["kadIdx"] == 2 else 1))
        return f"{prof['isim']} | {t['kad'][prof['kadIdx']]} - {bas + prof['sinIdx']}{t['sinif']}"

    prof_bilgi_txt = ft.Text(prof_metin_yap() if prof["kayitli"] else "", size=12, color="#00cec9", weight=ft.FontWeight.BOLD, visible=prof["kayitli"])
    prof_degis_btn = ft.Button(t0["profDegis"], bgcolor="#636e72", color="white", width=240, visible=prof["kayitli"], on_click=lambda _: profil_ac())

    def dil_uygula():
        t = L()
        menu_rekor_txt.value = f"{t['rekor']}: {d['rekor']}"
        m_baslik_txt.value = t["baslik"]
        m_alt_txt.value = t["alt"]
        btn_oyna.content = t["oyna"]
        btn_magaza.content = t["magaza"]
        btn_skor.content = t["skor"]
        btn_dil.content = f"{t['diller']} ({t['ad']})"
        prof_degis_btn.content = t["profDegis"]
        mag_btn.content = t["magaza"]
        tekrar_btn.content = t["tekrar"]
        if prof["kayitli"]:
            prof_bilgi_txt.value = prof_metin_yap()
        page.update()

    def dil_ac():
        async def dil_sec(kod):
            prof["dil"] = kod
            try:
                await page.client_storage.set_async("hm_prof", prof)
            except Exception:
                pass
            page.pop_dialog()
            dil_uygula()

        kodlar = list(T.keys())
        satirlar_dil = [ft.Row([ft.Button(T[kodlar[i]]["ad"], bgcolor="#00b894" if prof["dil"] == kodlar[i] else "#121225", color="white", width=122, on_click=lambda _, c=kodlar[i]: page.run_task(dil_sec, c)), ft.Button(T[kodlar[i + 1]]["ad"], bgcolor="#00b894" if prof["dil"] == kodlar[i + 1] else "#121225", color="white", width=122, on_click=lambda _, c=kodlar[i + 1]: page.run_task(dil_sec, c))], alignment=ft.MainAxisAlignment.CENTER, spacing=6) for i in range(0, len(kodlar), 2)]
        page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(L()["diller"], color="white"), content=ft.Column(satirlar_dil, tight=True, spacing=5), actions=[ft.TextButton(L()["kapat"], on_click=lambda _: page.pop_dialog())]))

    def oyna_tikla():
        if prof["kayitli"]:
            mod_ve_ders_ac()
        else:
            profil_ac()

    def profil_ac():
        t = L()
        g_kad = [prof["kadIdx"]]
        g_sin = [prof["sinIdx"]]
        sinif_kolon = ft.Column(spacing=4, tight=True)
        ad_input = ft.TextField(label=t["adYer"], max_length=20, value=prof["isim"], autofocus=True, color="white", border_color="#0984e3")

        def sinif_yenile():
            sinif_kolon.controls.clear()
            bas = 1 if g_kad[0] == 0 else (5 if g_kad[0] == 1 else (9 if g_kad[0] == 2 else 1))
            for i in range(4):
                sinif_kolon.controls.append(ft.Button(f"{bas + i}{t['sinif']}", bgcolor="#0984e3" if g_sin[0] == i else "#121225", color="white", width=240, on_click=lambda _, idx=i: (g_sin.__setitem__(0, idx), sinif_yenile(), page.update())))

        def kad_sec(idx):
            g_kad[0] = idx
            sinif_yenile()
            page.update()

        kad_satir1 = ft.Row([ft.Button(t["kad"][0], bgcolor="#00b894", color="white", width=116, on_click=lambda _: kad_sec(0)), ft.Button(t["kad"][1], bgcolor="#0984e3", color="white", width=116, on_click=lambda _: kad_sec(1))], alignment=ft.MainAxisAlignment.CENTER, spacing=6)
        kad_satir2 = ft.Row([ft.Button(t["kad"][2], bgcolor="#e17055", color="white", width=116, on_click=lambda _: kad_sec(2)), ft.Button(t["kad"][3], bgcolor="#6c5ce7", color="white", width=116, on_click=lambda _: kad_sec(3))], alignment=ft.MainAxisAlignment.CENTER, spacing=6)

        async def kaydet_tikla(ev=None):
            ad = (ad_input.value or "").strip()[:20]
            if not ad:
                return
            prof.update({"isim": ad, "kadIdx": g_kad[0], "sinIdx": g_sin[0], "kayitli": True})
            try:
                await page.client_storage.set_async("hm_prof", prof)
            except Exception:
                pass
            prof_bilgi_txt.value = prof_metin_yap()
            prof_bilgi_txt.visible = True
            prof_degis_btn.visible = True
            page.pop_dialog()
            mod_ve_ders_ac()

        sinif_yenile()
        page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(t["profBas"], color="white"), content=ft.Column([ad_input, kad_satir1, kad_satir2, sinif_kolon], tight=True, spacing=6), actions=[ft.TextButton(t["iptal"], on_click=lambda _: page.pop_dialog()), ft.Button(t["kaydet"], bgcolor="#ffd32a", color="#121225", on_click=kaydet_tikla)]))

    def mod_ve_ders_ac():
        t = L()
        ders_kodlari = sinif_dersleri(prof["kadIdx"], prof["sinIdx"])
        if d["dersKod"] not in ders_kodlari:
            d["dersKod"] = ders_kodlari[0]
        durum_txt = ft.Text(f"{t['modlar'][d['zorIdx']]} | {t['dersAd'][d['dersKod']]}", size=11, color="#ffd32a", weight=ft.FontWeight.BOLD)

        def zor_sec(i):
            d["zorIdx"] = i
            durum_txt.value = f"{t['modlar'][d['zorIdx']]} | {t['dersAd'][d['dersKod']]}"
            page.update()

        def ders_sec(kod):
            d["dersKod"] = kod
            durum_txt.value = f"{t['modlar'][d['zorIdx']]} | {t['dersAd'][d['dersKod']]}"
            page.update()

        zor_row1 = ft.Row([ft.Button(t["modlar"][0], bgcolor="#00b894", color="white", width=116, on_click=lambda _: zor_sec(0)), ft.Button(t["modlar"][1], bgcolor="#0984e3", color="white", width=116, on_click=lambda _: zor_sec(1))], alignment=ft.MainAxisAlignment.CENTER, spacing=6)
        zor_row2 = ft.Row([ft.Button(t["modlar"][2], bgcolor="#e17055", color="white", width=116, on_click=lambda _: zor_sec(2)), ft.Button(t["modlar"][3], bgcolor="#d63031", color="white", width=116, on_click=lambda _: zor_sec(3))], alignment=ft.MainAxisAlignment.CENTER, spacing=6)

        ders_renk = ("#e74c3c", "#2980b9", "#27ae60", "#f39c12", "#8e44ad", "#16a085", "#d35400", "#2c3e50")
        ders_satirlar = list()
        for i in range(0, len(ders_kodlari), 2):
            k1 = ders_kodlari[i]
            b1 = ft.Button(t["dersAd"][k1], bgcolor=ders_renk[i % 8], color="white", width=116, height=42, on_click=lambda _, c=k1: ders_sec(c))
            row_list = [b1]
            if i + 1 < len(ders_kodlari):
                k2 = ders_kodlari[i + 1]
                b2 = ft.Button(t["dersAd"][k2], bgcolor=ders_renk[(i + 1) % 8], color="white", width=116, height=42, on_click=lambda _, c=k2: ders_sec(c))
                row_list.append(b2)
            ders_satirlar.append(ft.Row(row_list, alignment=ft.MainAxisAlignment.CENTER, spacing=6))

        page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(prof_metin_yap(), size=13, color="white"), content=ft.Column([durum_txt, zor_row1, zor_row2] + ders_satirlar + [ft.Row([ft.Button(t["tek"], bgcolor="#0984e3", color="white", width=116, on_click=lambda _: (page.pop_dialog(), oyun_basla_mod("solo"))), ft.Button(t["vs"], bgcolor="#e17055", color="white", width=116, on_click=lambda _: (page.pop_dialog(), canlı_vs_lobi_ac()))], alignment=ft.MainAxisAlignment.CENTER, spacing=6)], tight=True, spacing=4), actions=[ft.TextButton(t["iptal"], on_click=lambda _: page.pop_dialog())]))
    rakip_bildirim_banner = ft.Container(
        content=ft.Text("", size=14, weight=ft.FontWeight.BOLD, color="white"),
        bgcolor="#00b894", padding=8, border_radius=10, visible=False
    )
    orta_hazir_txt = ft.Text("", size=36, weight=ft.FontWeight.BOLD, color="#00b894", visible=False)

    def canlı_vs_lobi_ac():
        t = L()
        d["oda"] = ""
        d["rol"] = ""
        d["ben_hazir"] = False
        d["rakip_ad"] = ""
        d["vs_bitti_gosterildi"] = False
        oda_kod_txt = ft.Text("", size=22, weight=ft.FontWeight.BOLD, color="#ffd32a", visible=False)
        durum_lobi_txt = ft.Text(t["rakipBekleniyor"], size=12, color="#dfe6e9", visible=False)
        kod_input = ft.TextField(label=t["kodGir"], max_length=4, color="white", border_color="#0984e3", visible=False)
        lobi_orta_hazir = ft.Text(t["hazir"], size=32, weight=ft.FontWeight.BOLD, color="#00b894", visible=False)
        lobi_rakip_uyari = ft.Container(content=ft.Text(t["rakipHazir"], size=13, weight=ft.FontWeight.BOLD, color="white"), bgcolor="#00b894", padding=6, border_radius=8, visible=False)

        hazir_btn = ft.Button(t["tiklaHazir"], bgcolor="#00b894", color="white", width=220, height=46, visible=False)
        baslat_vs_btn = ft.Button(t["vsBaslat"], bgcolor="#e17055", color="white", width=220, height=46, visible=False)

        def oda_kur_tikla(e=None):
            kod = str(random.randint(1000, 9999))
            d["oda"] = kod
            d["rol"] = "p1"
            d["ben_hazir"] = False
            fb_put(f"odalar/{kod}", {
                "durum": "bekliyor",
                "ders": d["dersKod"],
                "zor": d["zorIdx"],
                "p1": {"ad": prof["isim"] or "P1", "hazir": False, "puan": 0, "bitti": False},
                "p2": {"ad": "", "hazir": False, "puan": 0, "bitti": False}
            })
            oda_kod_txt.value = f"{t['odaKodu']}: {kod}"
            oda_kod_txt.visible = True
            durum_lobi_txt.visible = True
            kod_input.visible = False
            katil_onay_btn.visible = False
            hazir_btn.visible = True
            baslat_vs_btn.visible = True
            page.update()

        def oda_katil_ac(e=None):
            kod_input.visible = True
            katil_onay_btn.visible = True
            page.update()

        def oda_katil_onay(e=None):
            kod = (kod_input.value or "").strip()
            if len(kod) != 4:
                return
            veri = fb_get(f"odalar/{kod}")
            if not isinstance(veri, dict):
                return
            d["oda"] = kod
            d["rol"] = "p2"
            d["ben_hazir"] = False
            d["dersKod"] = veri.get("ders", "mat")
            d["zorIdx"] = int(veri.get("zor", 1))
            fb_patch(f"odalar/{kod}/p2", {"ad": prof["isim"] or "P2", "hazir": False, "puan": 0, "bitti": False})
            oda_kod_txt.value = f"{t['odaKodu']}: {kod}"
            oda_kod_txt.visible = True
            kod_input.visible = False
            katil_onay_btn.visible = False
            hazir_btn.visible = True
            baslat_vs_btn.visible = True
            page.update()

        def hazir_tikla(e=None):
            if not d["oda"]:
                return
            d["ben_hazir"] = True
            lobi_orta_hazir.visible = True
            fb_patch(f"odalar/{d['oda']}/{d['rol']}", {"hazir": True})
            page.update()

        def vs_baslat_tikla(e=None):
            if not d["oda"]:
                return
            fb_patch(f"odalar/{d['oda']}", {"durum": "basladi"})

        katil_onay_btn = ft.Button(t["tamam"], bgcolor="#0984e3", color="white", width=160, visible=False, on_click=oda_katil_onay)
        hazir_btn.on_click = hazir_tikla
        baslat_vs_btn.on_click = vs_baslat_tikla

        async def lobi_dinleyici():
            rakip_bildirildi = False
            while d["oda"] and not d["aktif"]:
                await asyncio.sleep(0.7)
                veri = fb_get(f"odalar/{d['oda']}")
                if not isinstance(veri, dict):
                    continue
                rakip_rol = "p2" if d["rol"] == "p1" else "p1"
                rakip = veri.get(rakip_rol, {})
                if rakip.get("ad"):
                    d["rakip_ad"] = rakip["ad"]
                    durum_lobi_txt.value = f"{prof['isim']} VS {d['rakip_ad']}"
                    durum_lobi_txt.visible = True
                if rakip.get("hazir") and not rakip_bildirildi:
                    rakip_bildirildi = True
                    lobi_rakip_uyari.visible = True
                    rakip_bildirim_banner.content.value = L()["rakipHazir"]
                    rakip_bildirim_banner.visible = True
                    d["rakip_hazir_bildirim"] = 5.0
                if veri.get("durum") == "basladi":
                    try:
                        page.pop_dialog()
                    except Exception:
                        pass
                    d["mod"] = "vs"
                    ekran_degistir("oyun")
                    oyunu_baslat()
                    break
                page.update()

        dlg = ft.AlertDialog(
            bgcolor="#1e1e3f",
            title=ft.Text(t["vs"], color="white"),
            content=ft.Column([
                lobi_rakip_uyari,
                ft.Row([
                    ft.Button(t["odaKur"], bgcolor="#00b894", color="white", width=116, on_click=oda_kur_tikla),
                    ft.Button(t["odaKatil"], bgcolor="#0984e3", color="white", width=116, on_click=oda_katil_ac),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=6),
                kod_input, katil_onay_btn, oda_kod_txt, durum_lobi_txt,
                lobi_orta_hazir, hazir_btn, baslat_vs_btn
            ], tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
            actions=[ft.TextButton(t["iptal"], on_click=lambda _: (d.update({"oda": ""}), page.pop_dialog()))],
        )
        page.show_dialog(dlg)
        page.run_task(lobi_dinleyici)
    def oyun_basla_mod(mod):
        d["mod"] = mod
        ekran_degistir("oyun")
        oyunu_baslat()

    def skor_tablosu_ac(e=None):
        t = L()
        kayitlar = skorlari_getir()
        satir_listesi = [ft.Text("-", color="#a2a8d3")] if not kayitlar else [ft.Row([ft.Text(f"{idx}. {item['isim']}", color="#ffd32a" if idx == 1 else "white", weight=ft.FontWeight.BOLD, size=14), ft.Text(f"{item['skor']} {t['puan']}", color="#00b894", weight=ft.FontWeight.BOLD, size=14)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, width=250) for idx, item in enumerate(kayitlar, 1)]
        page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(f"{t['skor']} (Top 10)", color="#ffd32a"), content=ft.Column(satir_listesi, tight=True, spacing=6), actions=[ft.TextButton(t["kapat"], on_click=lambda _: page.pop_dialog())]))

    vs_banner = ft.Container(content=ft.Text("", size=12, weight=ft.FontWeight.BOLD, color="white"), bgcolor="#e17055", padding=5, border_radius=8, visible=False)
    ust_txt = ft.Text("Can:3 P:0 S:1", size=11, weight=ft.FontWeight.BOLD, color="#ff6b81")
    altin_txt = ft.Text("Altin:50", size=11, weight=ft.FontWeight.BOLD, color="#ffd32a")
    bar = ft.ProgressBar(value=1.0, width=310, height=11, color="#00b894", bgcolor="#1e1e3f")
    kose1 = ft.Text("?", size=14, weight=ft.FontWeight.BOLD, color="white")
    ders_etiket = ft.Text("Matematik", size=10, weight=ft.FontWeight.BOLD, color="white")
    kose2 = ft.Text("?", size=14, weight=ft.FontWeight.BOLD, color="white")
    soru_txt = ft.Text("12 + 8 = ?", size=18, weight=ft.FontWeight.BOLD, color="#121225", text_align=ft.TextAlign.CENTER)

    kart_ic = ft.Container(content=ft.Column([ft.Row([kose1, ders_etiket], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, width=240), ft.Container(content=soru_txt, bgcolor="white", border_radius=0, width=236, height=106, padding=8, alignment=ft.Alignment(0, 0)), ft.Row([kose2], alignment=ft.MainAxisAlignment.END, width=240)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, horizontal_alignment=ft.CrossAxisAlignment.CENTER, width=240, height=160), bgcolor="#e74c3c", border_radius=12, padding=8, width=258, height=176, alignment=ft.Alignment(0, 0))
    kart_dis = ft.Container(content=kart_ic, bgcolor="white", border_radius=16, padding=6)
    msg_txt = ft.Text("", size=12, weight=ft.FontWeight.BOLD, color="#ffd32a", text_align=ft.TextAlign.CENTER)
    karne_txt = ft.Text("", size=11, weight=ft.FontWeight.BOLD, color="white", text_align=ft.TextAlign.CENTER)
    karne_kutu = ft.Container(content=karne_txt, bgcolor="#1e1e3f", padding=8, border_radius=10, visible=False)

    sik_butonlar = [ft.Button(f"{harfler[i]}) ?", bgcolor=sik_renk[i], color="white", width=155, height=52, on_click=lambda _, idx=i: sik_sec(idx)) for i in range(4)]
    sik_kolon = ft.Column([ft.Row([sik_butonlar, sik_butonlar], alignment=ft.MainAxisAlignment.CENTER, spacing=8), ft.Row([sik_butonlar, sik_butonlar], alignment=ft.MainAxisAlignment.CENTER, spacing=8)], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def guncelle():
        t = L()
        ust_txt.value = f"{t['can']}:{d['can']} P:{d['puan']} S:{d['svy']}"
        altin_txt.value = f"{t['altin']}:{d['altin']}"
        menu_rekor_txt.value = f"{t['rekor']}: {d['rekor']}"
        d_btn.content = f"{t['dondur']} ({d['jd']})"
        s_btn.content = f"+10s ({d['js']})"
        e_btn.content = f"50/50 ({d['je']})"
        a_btn.content = f"{t['atla']} ({d['ja']})"
        page.update()

    def duraklat_degis(e=None):
        if not d["aktif"] or d["can"] <= 0 or d["mod"] == "vs":
            return
        d["dur"] = not d["dur"]
        p_btn.content = ">" if d["dur"] else "II"
        p_btn.bgcolor = "#00b894" if d["dur"] else "#636e72"
        kart_ic.bgcolor = "#636e72" if d["dur"] else d["renk"]
        soru_txt.value = L()["durak"] if d["dur"] else d["soru"]
        guncelle()

    def geri_tikla(e=None):
        onceki_dur = d["dur"]
        d["dur"] = True
        t = L()

        def secim(kaydet_mi):
            if kaydet_mi and d["mod"] == "solo":
                if d["puan"] > d["rekor"]:
                    d["rekor"] = d["puan"]
                skoru_kaydet_bulut(prof["isim"] or "Player", d["puan"])
            d["aktif"] = False
            d["dur"] = False
            d["oda"] = ""
            page.pop_dialog()
            gc.collect()
            guncelle()
            ekran_degistir("menu")

        def vazgec(ev=None):
            d["dur"] = onceki_dur
            page.pop_dialog()

        if d["mod"] == "vs":
            page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(t["vs"], color="white"), actions=[ft.Button(t["tamam"], bgcolor="#ff4757", color="white", on_click=lambda _: secim(False)), ft.TextButton(t["iptal"], on_click=vazgec)]))
        else:
            page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(t["kaydetSor"], color="white"), content=ft.Text(f"{prof['isim']}: {d['puan']} {t['puan']}", color="#dfe6e9"), actions=[ft.Button(t["kaydetBtn"], bgcolor="#00b894", color="white", on_click=lambda _: secim(True)), ft.Button(t["kaydetmeBtn"], bgcolor="#ff4757", color="white", on_click=lambda _: secim(False)), ft.TextButton(t["iptal"], on_click=vazgec)]))

    def soru_uret():
        t = L()
        dil = prof["dil"] if prof["dil"] in T else "tr"
        kod = d["dersKod"]
        if kod in SORULAR:
            havuz = SORULAR[kod]
            secilen = random.choice(havuz)
            item = secilen.get(dil, secilen["tr"])
            metin, dogru_cvp, yanlislar = item, item, list(item)
            siklar = [dogru_cvp] + yanlislar
            random.shuffle(siklar)
            return metin, dogru_cvp, t["dersAd"][kod][:1].upper(), siklar

        guc = (d["zorIdx"] + 1) + prof["kadIdx"] + (d["svy"] - 1)
        while True:
            if guc <= 2:
                s1, s2 = random.randint(4, 15), random.randint(3, 14)
                cv, metin, simge = (s1 + s2, f"{s1} + {s2} = ?", "+") if random.random() < 0.5 else (s1 * s2, f"{s1} x {s2} = ?", "x")
            elif guc <= 4:
                a, x, b = random.randint(3, 9), random.randint(4, 15), random.randint(5, 20)
                cv, metin, simge = x, f"{a}x + {b} = {a * x + b} ({t['xBul']})", "X"
            else:
                s1, s2 = random.randint(28, 82), random.randint(24, 88)
                cv, metin, simge = s1 * s2, f"{s1} x {s2} ({t['soruEk']})", "x"
            if metin not in d["sorulanlar"]:
                d["sorulanlar"].add(metin)
                break
        cvp = str(cv)
        sik_set = {cvp}
        while len(sik_set) < 4:
            fark = random.randint(1, 5) * (10 if abs(cv) > 100 else 2)
            aday = cv + (fark if random.random() < 0.5 else -fark)
            if aday != cv and aday >= 0:
                sik_set.add(str(aday))
        siklar = list(sik_set)
        random.shuffle(siklar)
        return metin, cvp, simge, siklar
    def yeni_soru():
        d["aktif"] = True
        t = L()
        ys = 1 if d["puan"] < 40 else (2 if d["puan"] < 90 else (3 if d["puan"] < 150 else 4))
        if ys > d["svy"]:
            d["svy"] = ys
        d["kalan"] = 15.0 if d["mod"] == "vs" else 12.0
        d["max"] = d["kalan"]
        d["donma"] = 0.0
        metin, cvp, simge, siklar = soru_uret()
        d["dc"], d["simge"], d["soru"], d["siklar"] = cvp, simge, metin, siklar
        d["renk"] = random.choice(uno)
        soru_txt.size = 14 if len(metin) > 35 else 19
        kart_ic.bgcolor = d["renk"]
        ders_etiket.value = f"{t['dersAd'][d['dersKod']]} | {t['modlar'][d['zorIdx']]}"
        soru_txt.value = d["soru"]
        kose1.value = simge
        kose2.value = simge
        for i in range(4):
            sik_butonlar[i].content = f"{harfler[i]}) {siklar[i]}"
            sik_butonlar[i].visible = True
        sik_kolon.visible = True
        guncelle()

    def sik_sec(idx):
        if not d["aktif"] or d["dur"] or d["can"] <= 0:
            return
        t = L()
        if d["siklar"][idx] == d["dc"]:
            d["top_sure"] += (d["max"] - d["kalan"])
            d["dogru"] += 1
            d["kombo"] += 1
            carpan = 2 if d["cift_puan"] > 0 else 1
            if d["cift_puan"] > 0:
                d["cift_puan"] -= 1
            kaz = (10 + (d["kombo"] - 1) * 2) * carpan
            d["puan"] += kaz
            if d["mod"] == "solo":
                d["altin"] += 10 * carpan
            elif d["oda"]:
                fb_patch(f"odalar/{d['oda']}/{d['rol']}", {"puan": d["puan"]})
            msg_txt.value = f"{t['harika']} +{kaz} {t['puan']}"
            msg_txt.color = "#00b894"
            yeni_soru()
        else:
            d["yanlis"] += 1
            d["can"] -= 1
            d["kombo"] = 0
            if d["can"] == 0:
                bitti(f"{t['dogrusu']}: {d['dc']}")
            else:
                msg_txt.value = f"{t['yanlis']}! {t['dogrusu']}: {d['dc']}"
                msg_txt.color = "#ff7675"
                yeni_soru()

    def bitti(sebep):
        try:
            page.pop_dialog()
        except Exception:
            pass
        t = L()
        d["aktif"] = False
        d["kombo"] = 0
        sik_kolon.visible = False
        kart_ic.bgcolor = "#e74c3c"
        soru_txt.value = f"{t['bitti']}\n{d['puan']} {t['puan']}"
        if d["mod"] == "vs" and d["oda"]:
            fb_patch(f"odalar/{d['oda']}/{d['rol']}", {"puan": d["puan"], "bitti": True})
            msg_txt.value = t["rakipBekleniyor"]
            msg_txt.color = "#ffd32a"
            page.run_task(canli_vs_sonuc_bekle)
        else:
            final_skor = max(0, d["puan"] - (10 if (d["yanlis"] + d["bos"]) > d["dogru"] else 0))
            if final_skor > d["rekor"]:
                d["rekor"] = final_skor
            skoru_kaydet_bulut(prof["isim"] or "Player", final_skor)
            karne_txt.value = f"{t['seviye']} {d['svy']}: {d['puan']} {t['puan']}\n{t['dogru']}:{d['dogru']} | {t['yanlis']}:{d['yanlis']} | {t['bos']}:{d['bos']}"
            karne_kutu.visible = True
            tekrar_btn.visible = True
        guncelle()

    async def canli_vs_sonuc_bekle():
        rakip_rol = "p2" if d["rol"] == "p1" else "p1"
        while d["oda"] and not d["vs_bitti_gosterildi"]:
            await asyncio.sleep(0.8)
            veri = fb_get(f"odalar/{d['oda']}")
            if not isinstance(veri, dict):
                continue
            rk = veri.get(rakip_rol, {})
            if rk.get("bitti"):
                d["vs_bitti_gosterildi"] = True
                t = L()
                rp = int(rk.get("puan", 0))
                if d["puan"] > rp:
                    page.run_task(konfeti_patlat)
                    d["altin"] += 50
                    baslik_sonuc = t["kazandin"]
                    renk_sonuc = "#ffd32a"
                elif d["puan"] < rp:
                    baslik_sonuc = t["kaybettin"]
                    renk_sonuc = "#ff7675"
                else:
                    baslik_sonuc = t["berabere"]
                    renk_sonuc = "#00cec9"
                page.show_dialog(ft.AlertDialog(
                    bgcolor="#1e1e3f",
                    title=ft.Text(baslik_sonuc, color=renk_sonuc, weight=ft.FontWeight.BOLD),
                    content=ft.Text(f"{prof['isim']}: {d['puan']} {t['puan']}\n{d['rakip_ad']}: {rp} {t['puan']}", color="white"),
                    actions=[ft.Button(t["tamam"], bgcolor="#0984e3", color="white", on_click=lambda _: (d.update({"oda": ""}), page.pop_dialog(), ekran_degistir("menu")))]
                ))
                guncelle()
                break

    def joker(tp):
        if not d["aktif"] or d["dur"] or d["can"] <= 0:
            return
        if tp == "d" and d["jd"] > 0:
            d["jd"] -= 1
            d["donma"] += 5.0
            guncelle()
        elif tp == "s" and d["js"] > 0:
            d["js"] -= 1
            d["kalan"] += 10.0
            d["max"] = max(d["max"], d["kalan"])
            guncelle()
        elif tp == "e" and d["je"] > 0:
            d["je"] -= 1
            silinen = 0
            for i in range(4):
                if d["siklar"][i] != d["dc"] and silinen < 2:
                    sik_butonlar[i].visible = False
                    silinen += 1
            guncelle()
        elif tp == "a" and d["ja"] > 0:
            d["ja"] -= 1
            d["bos"] += 1
            yeni_soru()

    def magaza(e):
        if d["dur"]:
            return
        t = L()
        m_txt = ft.Text(f"{t['altin']}: {d['altin']}", color="#ffd32a", weight=ft.FontWeight.BOLD)

        def al(tp, f):
            if d["altin"] < f:
                m_txt.value = t["yetersiz"]
                page.update()
                return
            d["altin"] -= f
            if tp == "d":
                d["jd"] += 1
            elif tp == "s":
                d["js"] += 1
            elif tp == "e":
                d["je"] += 1
            elif tp == "a":
                d["ja"] += 1
            elif tp == "2x":
                d["cift_puan"] += 3
            elif tp == "c":
                d["jc"] += 1
                if d["can"] > 0:
                    d["can"] += 1
            m_txt.value = f"{t['altin']}: {d['altin']}"
            guncelle()

        page.show_dialog(ft.AlertDialog(bgcolor="#1e1e3f", title=ft.Text(t["magaza"], color="white"), content=ft.Column([m_txt, ft.Button(f"{t['magItem']} - 30", bgcolor="#0984e3", color="white", width=240, on_click=lambda _: al("d", 30)), ft.Button(f"{t['magItem']} - 40", bgcolor="#00b894", color="white", width=240, on_click=lambda _: al("e", 40)), ft.Button(f"{t['magItem']} - 50", bgcolor="#6c5ce7", color="white", width=240, on_click=lambda _: al("s", 50)), ft.Button(f"{t['magItem']} - 60", bgcolor="#e94560", color="white", width=240, on_click=lambda _: al("c", 60)), ft.Button(f"{t['magItem']} - 70", bgcolor="#e17055", color="white", width=240, on_click=lambda _: al("a", 70)), ft.Button(f"{t['magItem']} - 80", bgcolor="#fdcb6e", color="#121225", width=240, on_click=lambda _: al("2x", 80))], tight=True, spacing=4), actions=[ft.TextButton(t["kapat"], on_click=lambda _: page.pop_dialog())]))

    def oyunu_baslat(e=None):
        t = L()
        d.update({"puan": 0, "svy": 1, "kombo": 0, "dur": False, "dogru": 0, "yanlis": 0, "bos": 0, "top_sure": 0.0, "cift_puan": 0})
        d["sorulanlar"].clear()
        karne_kutu.visible = False
        tekrar_btn.visible = False
        if d["mod"] == "vs":
            d["can"] = 3
            d_btn.visible = s_btn.visible = e_btn.visible = a_btn.visible = mag_btn.visible = False
            vs_banner.content.value = f"{t['vs']} | {prof['isim']} VS {d['rakip_ad']}"
            vs_banner.visible = True
        else:
            d["can"] = 3 + d["jc"]
            d_btn.visible = s_btn.visible = e_btn.visible = a_btn.visible = mag_btn.visible = True
            vs_banner.visible = False
        yeni_soru()

    geri_btn = ft.Button("<-", bgcolor="#ff4757", color="white", width=44, on_click=geri_tikla)
    p_btn = ft.Button("II", bgcolor="#636e72", color="white", width=40, on_click=duraklat_degis)
    mag_btn = ft.Button(t0["magaza"], bgcolor="#ffd32a", color="#121225", width=82, on_click=magaza)
    d_btn = ft.Button(f"{t0['dondur']} (1)", bgcolor="#0984e3", color="white", on_click=lambda _: joker("d"))
    s_btn = ft.Button("+10s (0)", bgcolor="#6c5ce7", color="white", on_click=lambda _: joker("s"))
    e_btn = ft.Button("50/50 (1)", bgcolor="#00b894", color="white", on_click=lambda _: joker("e"))
    a_btn = ft.Button(f"{t0['atla']} (1)", bgcolor="#e17055", color="white", on_click=lambda _: joker("a"))
    tekrar_btn = ft.Button(t0["tekrar"], bgcolor="#ff4757", color="white", width=260, height=46, visible=False, on_click=oyunu_baslat)

    ust_bar = ft.Container(content=ft.Row([geri_btn, p_btn, ust_txt, altin_txt, mag_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=2), bgcolor="#1e1e3f", padding=6, border_radius=10, width=340)
    menu_ekrani = ft.Column([ft.Container(height=20), ft.Container(content=menu_rekor_txt, bgcolor="#1e1e3f", padding=12, border_radius=12), prof_bilgi_txt, ft.Container(height=16), m_baslik_txt, m_alt_txt, ft.Container(height=14), btn_oyna, ft.Container(height=6), btn_magaza, ft.Container(height=6), btn_skor, ft.Container(height=6), btn_dil, prof_degis_btn], horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=True)
    oyun_ekrani = ft.Column([ft.Container(height=18), rakip_bildirim_banner, vs_banner, ust_bar, bar, kart_dis, ft.Row([d_btn, s_btn, e_btn, a_btn], alignment=ft.MainAxisAlignment.CENTER, spacing=4), msg_txt, karne_kutu, sik_kolon, tekrar_btn], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6, visible=False)

    def ekran_degistir(hedef):
        menu_ekrani.visible = (hedef == "menu")
        oyun_ekrani.visible = (hedef == "oyun")
        page.update()

    page.add(ft.Stack([ft.Row([ft.Column([menu_ekrani, oyun_ekrani], horizontal_alignment=ft.CrossAxisAlignment.CENTER)], alignment=ft.MainAxisAlignment.CENTER, expand=True), konfeti_katman], expand=True))

    async def sayac():
        while True:
            await asyncio.sleep(0.05)
            if d["rakip_hazir_bildirim"] > 0:
                d["rakip_hazir_bildirim"] -= 0.05
                if d["rakip_hazir_bildirim"] <= 0:
                    rakip_bildirim_banner.visible = False
                page.update()
            if d["aktif"] and not d["dur"] and d["can"] > 0:
                if d["donma"] > 0:
                    d["donma"] -= 0.05
                    bar.color = "#00cec9"
                else:
                    d["kalan"] -= 0.05
                    o = max(0.0, min(1.0, d["kalan"] / d["max"]))
                    bar.value = o
                    bar.color = "#00b894" if o > 0.5 else ("#ffd32a" if o > 0.25 else "#ff4757")
                    if d["kalan"] <= 0:
                        d["bos"] += 1
                        d["can"] -= 1
                        d["kombo"] = 0
                        if d["can"] == 0:
                            bitti(L()["sureDoldu"])
                        else:
                            yeni_soru()
                page.update()

    page.run_task(sayac)

ft.app(main)
