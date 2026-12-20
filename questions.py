
import random


def make_question(question, answers, correct, explanation, difficulty):
    return {
        "question": question,
        "answers": answers,
        "correct": correct,
        "explanation": explanation,
        "difficulty": difficulty
    }


EXERCISES = {

    # ==================================================
    # GRAMMAR - 50 QUESTIONS
    # ==================================================

    "grammar": [

        # EASY

        make_question(
            "She _____ to school every day.",
            ["GO", "GOES", "GOING", "GONE"],
            "GOES",
            "主語が She のとき、現在形の動詞には -s がつきます。",
            "easy"
        ),
        make_question(
            "They _____ playing video games now.",
            ["IS", "ARE", "AM", "BE"],
            "ARE",
            "They と一緒に使う be動詞は ARE です。",
            "easy"
        ),
        make_question(
            "I _____ a student.",
            ["IS", "ARE", "AM", "BE"],
            "AM",
            "I と一緒に使う be動詞は AM です。",
            "easy"
        ),
        make_question(
            "He _____ coffee every morning.",
            ["DRINK", "DRINKS", "DRANK", "DRINKING"],
            "DRINKS",
            "主語が He のとき、現在形の動詞には -s がつきます。",
            "easy"
        ),
        make_question(
            "We _____ happy today.",
            ["IS", "AM", "ARE", "BE"],
            "ARE",
            "We と一緒に使う be動詞は ARE です。",
            "easy"
        ),
        make_question(
            "I have _____ apple.",
            ["A", "AN", "THE", "SOME"],
            "AN",
            "母音の音で始まる単語の前では AN を使います。",
            "easy"
        ),
        make_question(
            "There _____ two cats in the garden.",
            ["IS", "ARE", "AM", "BE"],
            "ARE",
            "複数のものについて話すときは ARE を使います。",
            "easy"
        ),
        make_question(
            "My brother _____ football.",
            ["LIKE", "LIKES", "LIKING", "LIKED"],
            "LIKES",
            "My brother は三人称単数なので、動詞に -s がつきます。",
            "easy"
        ),
        make_question(
            "I _____ swim.",
            ["CAN", "AM", "DO", "HAVE"],
            "CAN",
            "CAN は「〜できる」という能力を表します。",
            "easy"
        ),
        make_question(
            "This is _____ book.",
            ["ME", "MY", "I", "MINE"],
            "MY",
            "名詞の前で「私の」と言うときは MY を使います。",
            "easy"
        ),
        make_question(
            "She _____ not like onions.",
            ["DO", "DOES", "IS", "ARE"],
            "DOES",
            "She の否定文では DOES NOT を使います。",
            "easy"
        ),
        make_question(
            "_____ you like music?",
            ["DO", "DOES", "ARE", "IS"],
            "DO",
            "主語が you の一般動詞の疑問文では DO を使います。",
            "easy"
        ),
        make_question(
            "The dogs _____ very cute.",
            ["IS", "AM", "ARE", "BE"],
            "ARE",
            "複数形の主語には ARE を使います。",
            "easy"
        ),
        make_question(
            "I _____ breakfast at seven.",
            ["EAT", "EATS", "EATING", "ATE"],
            "EAT",
            "主語が I の現在形では動詞の原形を使います。",
            "easy"
        ),
        make_question(
            "This _____ my favorite game.",
            ["ARE", "AM", "IS", "BE"],
            "IS",
            "This は単数なので IS を使います。",
            "easy"
        ),

        # NORMAL

        make_question(
            "I _____ never been to London.",
            ["HAS", "HAVE", "HAD", "HAVING"],
            "HAVE",
            "現在完了形では、I と一緒に HAVE を使います。",
            "normal"
        ),
        make_question(
            "We _____ watching TV when she arrived.",
            ["WAS", "IS", "WERE", "ARE"],
            "WERE",
            "過去進行形では、We と一緒に WERE を使います。",
            "normal"
        ),
        make_question(
            "Yesterday, I _____ a new book.",
            ["BUY", "BUYS", "BOUGHT", "BUYING"],
            "BOUGHT",
            "YESTERDAY は過去を表すので、BUY の過去形 BOUGHT を使います。",
            "normal"
        ),
        make_question(
            "She has _____ finished her homework.",
            ["ALREADY", "YET", "STILL", "EVER"],
            "ALREADY",
            "ALREADY は「すでに」という意味で、現在完了形でよく使われます。",
            "normal"
        ),
        make_question(
            "If it rains, I _____ stay home.",
            ["WILL", "WOULD", "DID", "HAVE"],
            "WILL",
            "現実に起こりうる条件を表す文では、主節に WILL を使えます。",
            "normal"
        ),
        make_question(
            "He is taller _____ his brother.",
            ["AS", "THAN", "THEN", "FROM"],
            "THAN",
            "比較級 TALLER の後には THAN を使います。",
            "normal"
        ),
        make_question(
            "This is the _____ movie I have ever seen.",
            ["GOOD", "BETTER", "BEST", "WELL"],
            "BEST",
            "最上級では BEST を使います。",
            "normal"
        ),
        make_question(
            "I enjoy _____ books.",
            ["READ", "READS", "READING", "TO READING"],
            "READING",
            "ENJOY の後には動名詞（動詞 + ING）を使います。",
            "normal"
        ),
        make_question(
            "She _____ in Kyoto since 2020.",
            ["LIVES", "LIVED", "HAS LIVED", "LIVING"],
            "HAS LIVED",
            "SINCE は過去から現在まで続くことを表すので、現在完了形を使います。",
            "normal"
        ),
        make_question(
            "The window _____ by Tom yesterday.",
            ["BREAKS", "BROKE", "WAS BROKEN", "IS BREAKING"],
            "WAS BROKEN",
            "窓が割られたという受け身の過去形なので WAS BROKEN を使います。",
            "normal"
        ),
        make_question(
            "You _____ wear a seat belt.",
            ["SHOULD", "MIGHT", "WOULD", "CAN TO"],
            "SHOULD",
            "SHOULD は助言や義務に近い意味を表します。",
            "normal"
        ),
        make_question(
            "I was tired, _____ I went to bed early.",
            ["BECAUSE", "SO", "BUT", "ALTHOUGH"],
            "SO",
            "SO は「だから」という結果を表します。",
            "normal"
        ),
        make_question(
            "She speaks English _____ than I do.",
            ["GOOD", "BEST", "BETTER", "WELL"],
            "BETTER",
            "WELL の比較級は BETTER です。",
            "normal"
        ),
        make_question(
            "I have lived here _____ five years.",
            ["SINCE", "FOR", "DURING", "FROM"],
            "FOR",
            "期間を表すときは FOR を使います。SINCE は開始時点に使います。",
            "normal"
        ),
        make_question(
            "He asked me _____ I was okay.",
            ["WHAT", "WHETHER", "WHICH", "WHO"],
            "WHETHER",
            "WHETHER は「〜かどうか」という意味で間接疑問文に使えます。",
            "normal"
        ),
        make_question(
            "When I arrived, they _____ dinner.",
            ["HAVE", "HAD", "WERE HAVING", "ARE HAVING"],
            "WERE HAVING",
            "過去のある時点で進行中だった動作には過去進行形を使います。",
            "normal"
        ),
        make_question(
            "You must _____ your homework.",
            ["FINISH", "FINISHES", "FINISHING", "TO FINISH"],
            "FINISH",
            "助動詞 MUST の後には動詞の原形を使います。",
            "normal"
        ),

        # HARD

        make_question(
            "If I _____ rich, I would travel the world.",
            ["AM", "WAS", "WERE", "BE"],
            "WERE",
            "仮定法では、主語が I でも WERE を使うことがあります。",
            "hard"
        ),
        make_question(
            "By the time we arrived, the train _____.",
            ["LEAVES", "LEFT", "HAD LEFT", "HAS LEFT"],
            "HAD LEFT",
            "過去のある時点より前に起きたことには過去完了形を使います。",
            "hard"
        ),
        make_question(
            "She suggested _____ a taxi.",
            ["TAKE", "TO TAKE", "TAKING", "TO TAKING"],
            "TAKING",
            "SUGGEST の後には動名詞を使います。",
            "hard"
        ),
        make_question(
            "The man _____ lives next door is a doctor.",
            ["WHICH", "WHO", "WHERE", "WHEN"],
            "WHO",
            "人を説明する関係代名詞には WHO を使います。",
            "hard"
        ),
        make_question(
            "I wish I _____ speak Japanese fluently.",
            ["CAN", "COULD", "WILL", "MUST"],
            "COULD",
            "実現していない願望を表す I WISH の後では COULD が使えます。",
            "hard"
        ),
        make_question(
            "This problem is too difficult _____ solve.",
            ["FOR", "TO", "THAT", "OF"],
            "TO",
            "TOO + 形容詞 + TO + 動詞の原形で「〜すぎてできない」を表します。",
            "hard"
        ),
        make_question(
            "Neither Tom nor his friends _____ coming.",
            ["IS", "AM", "ARE", "BE"],
            "ARE",
            "NEITHER A NOR B では、動詞は近い方の主語に合わせます。",
            "hard"
        ),
        make_question(
            "I would rather _____ at home tonight.",
            ["STAY", "TO STAY", "STAYING", "STAYED"],
            "STAY",
            "WOULD RATHER の後には動詞の原形を使います。",
            "hard"
        ),
        make_question(
            "She has her car _____ every year.",
            ["CHECK", "CHECKS", "CHECKED", "CHECKING"],
            "CHECKED",
            "HAVE + 物 + 過去分詞で、誰かに〜してもらう意味になります。",
            "hard"
        ),
        make_question(
            "Not only _____ late, but he also forgot his homework.",
            ["HE WAS", "WAS HE", "HE IS", "IS HE"],
            "WAS HE",
            "NOT ONLY が文頭に来ると、主語と動詞の倒置が起こります。",
            "hard"
        ),
        make_question(
            "I regret _____ him the truth.",
            ["TELL", "TO TELL", "TELLING", "TOLD"],
            "TELLING",
            "REGRET + 動名詞は「〜したことを後悔する」という意味です。",
            "hard"
        ),
        make_question(
            "The book _____ I bought yesterday is interesting.",
            ["WHO", "WHERE", "WHICH", "WHEN"],
            "WHICH",
            "物を説明する関係代名詞には WHICH を使えます。",
            "hard"
        ),
        make_question(
            "Had I known the truth, I _____ differently.",
            ["ACT", "WILL ACT", "WOULD HAVE ACTED", "HAD ACTED"],
            "WOULD HAVE ACTED",
            "過去の事実と異なる仮定では、仮定法過去完了を使います。",
            "hard"
        ),
        make_question(
            "Despite _____ tired, she continued working.",
            ["BE", "BEING", "WAS", "TO BE"],
            "BEING",
            "DESPITE の後には名詞または動名詞を使います。",
            "hard"
        ),
        make_question(
            "He denied _____ the money.",
            ["STEAL", "TO STEAL", "STEALING", "STOLE"],
            "STEALING",
            "DENY の後には動名詞を使います。",
            "hard"
        ),
        make_question(
            "No sooner had I arrived _____ it started raining.",
            ["WHEN", "THAN", "THEN", "THAT"],
            "THAN",
            "NO SOONER ... THAN ... は「〜するとすぐに」という表現です。",
            "hard"
        ),
        make_question(
            "It is essential that he _____ on time.",
            ["IS", "BE", "WAS", "BEING"],
            "BE",
            "提案や必要性を表す表現の後では、仮定法現在の原形を使うことがあります。",
            "hard"
        ),
        make_question(
            "She is used to _____ up early.",
            ["GET", "GETS", "GETTING", "GOT"],
            "GETTING",
            "BE USED TO の TO は前置詞なので、後ろには動名詞を使います。",
            "hard"
        ),
        make_question(
            "The more you practice, the _____ you become.",
            ["GOOD", "BEST", "BETTER", "WELL"],
            "BETTER",
            "THE + 比較級, THE + 比較級で「〜すればするほど」を表します。",
            "hard"
        ),
        make_question(
            "I had my hair _____ yesterday.",
            ["CUT", "CUTTING", "TO CUT", "CUTS"],
            "CUT",
            "HAVE + 物 + 過去分詞で、誰かに何かをしてもらう意味になります。",
            "hard"
        )
    ],

    # ==================================================
    # VOCABULARY - 50 QUESTIONS
    # ==================================================

    "vocabulary": [

        # EASY

        make_question(
            "What does HAPPY mean?",
            ["幸せな", "悲しい", "怒った", "眠い"],
            "幸せな",
            "HAPPY は「幸せな」「うれしい」という意味です。",
            "easy"
        ),
        make_question(
            "What does BIG mean?",
            ["小さい", "大きい", "長い", "短い"],
            "大きい",
            "BIG は「大きい」という意味です。",
            "easy"
        ),
        make_question(
            "What does BEAUTIFUL mean?",
            ["美しい", "危険な", "うるさい", "退屈な"],
            "美しい",
            "BEAUTIFUL は「美しい」という意味です。",
            "easy"
        ),
        make_question(
            "What does ANGRY mean?",
            ["疲れた", "怒っている", "お腹がすいた", "怖がっている"],
            "怒っている",
            "ANGRY は「怒っている」という意味です。",
            "easy"
        ),
        make_question(
            "What does SMALL mean?",
            ["大きい", "重い", "小さい", "速い"],
            "小さい",
            "SMALL は「小さい」という意味です。",
            "easy"
        ),
        make_question(
            "What does FRIEND mean?",
            ["先生", "友達", "家族", "隣人"],
            "友達",
            "FRIEND は「友達」という意味です。",
            "easy"
        ),
        make_question(
            "What does WATER mean?",
            ["火", "水", "風", "土"],
            "水",
            "WATER は「水」という意味です。",
            "easy"
        ),
        make_question(
            "What does FAST mean?",
            ["遅い", "速い", "静かな", "重い"],
            "速い",
            "FAST は「速い」という意味です。",
            "easy"
        ),
        make_question(
            "What does COLD mean?",
            ["暑い", "寒い", "暖かい", "乾いた"],
            "寒い",
            "COLD は「寒い」「冷たい」という意味です。",
            "easy"
        ),
        make_question(
            "What does HUNGRY mean?",
            ["眠い", "怒っている", "お腹がすいた", "忙しい"],
            "お腹がすいた",
            "HUNGRY は「お腹がすいた」という意味です。",
            "easy"
        ),
        make_question(
            "What does HOUSE mean?",
            ["学校", "病院", "家", "駅"],
            "家",
            "HOUSE は「家」という意味です。",
            "easy"
        ),
        make_question(
            "What does RUN mean?",
            ["走る", "泳ぐ", "座る", "眠る"],
            "走る",
            "RUN は「走る」という意味です。",
            "easy"
        ),
        make_question(
            "What does BOOK mean?",
            ["机", "本", "鉛筆", "窓"],
            "本",
            "BOOK は「本」という意味です。",
            "easy"
        ),
        make_question(
            "What does STRONG mean?",
            ["弱い", "強い", "優しい", "遅い"],
            "強い",
            "STRONG は「強い」という意味です。",
            "easy"
        ),
        make_question(
            "What does TIRED mean?",
            ["元気な", "疲れた", "幸せな", "驚いた"],
            "疲れた",
            "TIRED は「疲れた」という意味です。",
            "easy"
        ),

        # NORMAL

        make_question(
            "What does BORROW mean?",
            ["買う", "貸す", "借りる", "失う"],
            "借りる",
            "BORROW は「借りる」という意味です。",
            "normal"
        ),
        make_question(
            "What does THROUGH mean?",
            ["上に", "〜を通って", "下に", "遠くに"],
            "〜を通って",
            "THROUGH は「〜を通って」「〜を通り抜けて」という意味です。",
            "normal"
        ),
        make_question(
            "What does IMPROVE mean?",
            ["悪化する", "忘れる", "改善する", "壊す"],
            "改善する",
            "IMPROVE は「改善する」「上達する」という意味です。",
            "normal"
        ),
        make_question(
            "What does DANGEROUS mean?",
            ["安全な", "危険な", "便利な", "静かな"],
            "危険な",
            "DANGEROUS は「危険な」という意味です。",
            "normal"
        ),
        make_question(
            "What does CHOOSE mean?",
            ["選ぶ", "失う", "見つける", "隠す"],
            "選ぶ",
            "CHOOSE は「選ぶ」という意味です。",
            "normal"
        ),
        make_question(
            "What does RECEIVE mean?",
            ["送る", "受け取る", "返す", "借りる"],
            "受け取る",
            "RECEIVE は「受け取る」という意味です。",
            "normal"
        ),
        make_question(
            "What does EXPLAIN mean?",
            ["説明する", "質問する", "答える", "忘れる"],
            "説明する",
            "EXPLAIN は「説明する」という意味です。",
            "normal"
        ),
        make_question(
            "What does FOREIGN mean?",
            ["国内の", "外国の", "古代の", "未来の"],
            "外国の",
            "FOREIGN は「外国の」という意味です。",
            "normal"
        ),
        make_question(
            "What does INCREASE mean?",
            ["減少する", "増加する", "停止する", "移動する"],
            "増加する",
            "INCREASE は「増加する」「増やす」という意味です。",
            "normal"
        ),
        make_question(
            "What does REPAIR mean?",
            ["修理する", "破壊する", "交換する", "運ぶ"],
            "修理する",
            "REPAIR は「修理する」という意味です。",
            "normal"
        ),
        make_question(
            "What does POLITE mean?",
            ["失礼な", "礼儀正しい", "退屈な", "不公平な"],
            "礼儀正しい",
            "POLITE は「礼儀正しい」という意味です。",
            "normal"
        ),
        make_question(
            "What does SUDDENLY mean?",
            ["ゆっくりと", "突然", "静かに", "いつも"],
            "突然",
            "SUDDENLY は「突然」という意味です。",
            "normal"
        ),
        make_question(
            "What does PERHAPS mean?",
            ["絶対に", "おそらく", "決して〜ない", "すでに"],
            "おそらく",
            "PERHAPS は「おそらく」「たぶん」という意味です。",
            "normal"
        ),
        make_question(
            "What does REFUSE mean?",
            ["受け入れる", "拒否する", "提案する", "許可する"],
            "拒否する",
            "REFUSE は「拒否する」「断る」という意味です。",
            "normal"
        ),
        make_question(
            "What does SUCCESS mean?",
            ["失敗", "成功", "努力", "経験"],
            "成功",
            "SUCCESS は「成功」という意味です。",
            "normal"
        ),
        make_question(
            "What does ENVIRONMENT mean?",
            ["経済", "環境", "文化", "歴史"],
            "環境",
            "ENVIRONMENT は「環境」という意味です。",
            "normal"
        ),
        make_question(
            "What does INVITE mean?",
            ["招待する", "追い出す", "訪問する", "待つ"],
            "招待する",
            "INVITE は「招待する」という意味です。",
            "normal"
        ),
        make_question(
            "What does DISCOVER mean?",
            ["隠す", "発見する", "破壊する", "比較する"],
            "発見する",
            "DISCOVER は「発見する」という意味です。",
            "normal"
        ),

        # HARD

        make_question(
            "What does ACHIEVE mean?",
            ["達成する", "避ける", "失敗する", "疑う"],
            "達成する",
            "ACHIEVE は「達成する」「成し遂げる」という意味です。",
            "hard"
        ),
        make_question(
            "What does RELUCTANT mean?",
            ["積極的な", "気が進まない", "自信がある", "興奮した"],
            "気が進まない",
            "RELUCTANT は「気が進まない」「嫌々の」という意味です。",
            "hard"
        ),
        make_question(
            "What does CONSIDER mean?",
            ["無視する", "考慮する", "拒否する", "説明する"],
            "考慮する",
            "CONSIDER は「考慮する」「よく考える」という意味です。",
            "hard"
        ),
        make_question(
            "What does EVIDENCE mean?",
            ["証拠", "意見", "噂", "予測"],
            "証拠",
            "EVIDENCE は「証拠」という意味です。",
            "hard"
        ),
        make_question(
            "What does SIGNIFICANT mean?",
            ["重要な", "一般的な", "不可能な", "偶然の"],
            "重要な",
            "SIGNIFICANT は「重要な」「かなりの」という意味です。",
            "hard"
        ),
        make_question(
            "What does ACCURATE mean?",
            ["正確な", "複雑な", "危険な", "曖昧な"],
            "正確な",
            "ACCURATE は「正確な」という意味です。",
            "hard"
        ),
        make_question(
            "What does PREVENT mean?",
            ["許可する", "防ぐ", "促進する", "達成する"],
            "防ぐ",
            "PREVENT は「防ぐ」「妨げる」という意味です。",
            "hard"
        ),
        make_question(
            "What does MAINTAIN mean?",
            ["維持する", "破壊する", "発見する", "交換する"],
            "維持する",
            "MAINTAIN は「維持する」「保つ」という意味です。",
            "hard"
        ),
        make_question(
            "What does CONSEQUENCE mean?",
            ["原因", "結果", "方法", "理由"],
            "結果",
            "CONSEQUENCE は「結果」「影響」という意味です。",
            "hard"
        ),
        make_question(
            "What does ASSUME mean?",
            ["証明する", "仮定する", "否定する", "比較する"],
            "仮定する",
            "ASSUME は「仮定する」「当然と思う」という意味です。",
            "hard"
        ),
        make_question(
            "What does APPROACH mean?",
            ["接近する", "逃げる", "拒絶する", "停止する"],
            "接近する",
            "APPROACH は「接近する」という動詞や「方法」という名詞の意味があります。",
            "hard"
        ),
        make_question(
            "What does RELIABLE mean?",
            ["信頼できる", "疑わしい", "危険な", "無関係な"],
            "信頼できる",
            "RELIABLE は「信頼できる」という意味です。",
            "hard"
        ),
        make_question(
            "What does ELIMINATE mean?",
            ["追加する", "取り除く", "保存する", "改善する"],
            "取り除く",
            "ELIMINATE は「取り除く」「排除する」という意味です。",
            "hard"
        ),
        make_question(
            "What does OBTAIN mean?",
            ["失う", "得る", "拒否する", "交換する"],
            "得る",
            "OBTAIN は「得る」「手に入れる」という意味です。",
            "hard"
        ),
        make_question(
            "What does ESSENTIAL mean?",
            ["不要な", "不可欠な", "珍しい", "複雑な"],
            "不可欠な",
            "ESSENTIAL は「不可欠な」「非常に重要な」という意味です。",
            "hard"
        ),
        make_question(
            "What does DISTRIBUTE mean?",
            ["集める", "配布する", "隠す", "比較する"],
            "配布する",
            "DISTRIBUTE は「配布する」「分配する」という意味です。",
            "hard"
        ),
        make_question(
            "What does OUTCOME mean?",
            ["過程", "結果", "原因", "目的"],
            "結果",
            "OUTCOME は「結果」「成果」という意味です。",
            "hard"
        ),
        make_question(
            "What does CONTRIBUTE mean?",
            ["貢献する", "反対する", "拒否する", "破壊する"],
            "貢献する",
            "CONTRIBUTE は「貢献する」「寄付する」という意味です。",
            "hard"
        ),
        make_question(
            "What does DISTINGUISH mean?",
            ["区別する", "混ぜる", "忘れる", "繰り返す"],
            "区別する",
            "DISTINGUISH は「区別する」「見分ける」という意味です。",
            "hard"
        ),
        make_question(
            "What does ACQUIRE mean?",
            ["獲得する", "放棄する", "破壊する", "隠す"],
            "獲得する",
            "ACQUIRE は「獲得する」「習得する」という意味です。",
            "hard"
        )
    ]
}


# ==================================================
# READING COMPREHENSION
# ==================================================

READING_PASSAGES = [

    # ==================================================
    # REIMU HAKUREI - THE MISSING OFFERING
    # ==================================================

    {
        "id": "missing_offering",
        "title": "The Missing Offering",
        "character": "Reimu Hakurei",
        "image": "assets/images/characters/reading_reimu.png",

        "text": (
            "One sunny morning, Reimu Hakurei was cleaning "
            "the Hakurei Shrine. She noticed that the offering "
            "box was almost empty. Usually, visitors left coins "
            "and small gifts there, but today something strange "
            "had happened.\n\n"

            "Reimu found a few rice crumbs near the stairs. "
            "She followed them into the forest and discovered "
            "three little fairies having a picnic. The fairies "
            "had taken some rice from the shrine because they "
            "were hungry.\n\n"

            "Reimu was angry at first, but the fairies apologized. "
            "They promised to bring food from the forest next time. "
            "Reimu returned to the shrine and decided to prepare "
            "some tea. After all, even shrine maidens need a break!"
        ),

        "questions": [

            make_question(
                "Why was Reimu cleaning the shrine?",
                [
                    "Because she wanted to find a fairy.",
                    "Because she was doing her usual work.",
                    "Because she was looking for treasure.",
                    "Because the shrine was going to close."
                ],
                "Because she was doing her usual work.",
                "神社を掃除するのは霊夢の日課です。",
                "easy"
            ),

            make_question(
                "What did Reimu find near the stairs?",
                [
                    "Some gold coins.",
                    "A lost book.",
                    "Rice crumbs.",
                    "A broken umbrella."
                ],
                "Rice crumbs.",
                "階段の近くにお米の食べかすがありました。",
                "normal"
            ),

            make_question(
                "Why did the fairies take the rice?",
                [
                    "They wanted to sell it.",
                    "They were hungry.",
                    "Reimu had given it to them.",
                    "They wanted to trick the villagers."
                ],
                "They were hungry.",
                "妖精たちはお腹が空いていたので、お米を持っていきました。",
                "hard"
            )
        ]
    },

    # ==================================================
    # MARISA KIRISAME - THE STOLEN GRIMOIRE
    # ==================================================

    {
        "id": "stolen_grimoire",
        "title": "The Stolen Grimoire",
        "character": "Marisa Kirisame",
        "image": "assets/images/characters/reading_marisa.png",

        "text": (
            "Marisa Kirisame loved collecting magical books. "
            "Her house was full of strange objects, potions, "
            "and old grimoires. One afternoon, she discovered "
            "that her favorite spellbook was missing.\n\n"

            "She searched under her bed, inside her closet, "
            "and even behind a pile of mushrooms. The book "
            "was nowhere to be found.\n\n"

            "Suddenly, she noticed a small trail of purple "
            "feathers on the floor. The feathers led outside "
            "and ended near a large tree. There, a crow was "
            "sitting on a branch with the spellbook in its beak.\n\n"

            "Marisa laughed and flew toward the bird on her broom. "
            "The crow dropped the book and escaped. Marisa caught "
            "it just in time.\n\n"

            "\"Next time, I'll keep my books in a safer place!\" "
            "she said."
        ),

        "questions": [

            make_question(
                "What does Marisa love collecting?",
                [
                    "Magical books.",
                    "Colorful flowers.",
                    "Small animals.",
                    "Old clothes."
                ],
                "Magical books.",
                "魔理沙は魔法の本を集めるのが大好きです。",
                "easy"
            ),

            make_question(
                "What did Marisa find near the large tree?",
                [
                    "A group of fairies.",
                    "A magical potion.",
                    "A crow holding her spellbook.",
                    "A lost broom."
                ],
                "A crow holding her spellbook.",
                "大きな木の枝に、本をくわえたカラスがいました。",
                "normal"
            ),

            make_question(
                "How did Marisa discover where her book was?",
                [
                    "She asked Reimu for help.",
                    "She followed a trail of purple feathers.",
                    "She used a magic spell to find it.",
                    "The crow brought it back to her house."
                ],
                "She followed a trail of purple feathers.",
                "床に落ちていた紫色の羽をたどって、本の場所を見つけました。",
                "hard"
            )
        ]
    },

    # ==================================================
    # SAKUYA IZAYOI - A BUSY DAY AT THE MANSION
    # ==================================================

    {
        "id": "busy_day_mansion",
        "title": "A Busy Day at the Scarlet Devil Mansion",
        "character": "Sakuya Izayoi",
        "image": "assets/images/characters/reading_sakuya.png",

        "text": (
            "Sakuya Izayoi was preparing for an important tea "
            "party at the Scarlet Devil Mansion. Remilia Scarlet "
            "had invited several guests, so everything had to "
            "be perfect.\n\n"

            "Sakuya cleaned the dining room, prepared the tea, "
            "and arranged the cakes on a silver plate. She was "
            "very busy, but she never complained.\n\n"

            "Just before the guests arrived, she noticed that "
            "one of the cakes was missing. She looked around "
            "the room and found a few crumbs near the window.\n\n"

            "Then she heard a strange sound from the garden. "
            "It was Flandre, Remilia's younger sister, eating "
            "the missing cake.\n\n"

            "Sakuya smiled politely and brought another cake "
            "from the kitchen. The tea party started on time, "
            "and nobody noticed the little incident."
        ),

        "questions": [

            make_question(
                "Who invited the guests to the tea party?",
                [
                    "Sakuya.",
                    "Reimu.",
                    "Marisa.",
                    "Remilia."
                ],
                "Remilia.",
                "レミリアがゲストをお茶会に招待しました。",
                "easy"
            ),

            make_question(
                "Where did Sakuya find the missing cake?",
                [
                    "In the kitchen.",
                    "In the garden.",
                    "Under the table.",
                    "Near the front door."
                ],
                "In the garden.",
                "庭でフランドールがケーキを食べていました。",
                "normal"
            ),

            make_question(
                "Why did nobody notice the missing cake?",
                [
                    "Sakuya prepared another one before the party started.",
                    "Flandre returned the cake to the table.",
                    "Remilia canceled the tea party.",
                    "The guests arrived late."
                ],
                "Sakuya prepared another one before the party started.",
                "咲夜が新しいケーキを用意したので、誰も気づきませんでした。",
                "hard"
            )
,

            make_question(
                "What was Sakuya arranging on a silver plate?",
                [
                    "The cups.",
                    "The flowers.",
                    "The cakes.",
                    "The invitations."
                ],
                "The cakes.",
                "咲夜は銀の皿にケーキを並べていました。",
                "easy"
            )
        ]
    }
]


# ==================================================
# QUESTION SELECTION
# ==================================================

def get_random_exercise(previous_type=None):

    available_types = [
        exercise_type
        for exercise_type in EXERCISES
        if exercise_type != previous_type
    ]

    # 選択可能なカテゴリーがない場合は全カテゴリーから選ぶ
    if not available_types:
        available_types = list(EXERCISES.keys())

    selected_type = random.choice(available_types)

    # 元データを変更しないようにコピーする
    question = random.choice(EXERCISES[selected_type]).copy()
    question["answers"] = question["answers"].copy()

    question["type"] = selected_type

    random.shuffle(question["answers"])

    return question