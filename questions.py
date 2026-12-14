
import random


EXERCISES = {
    "grammar": [
        {
            "question": "She _____ to school every day.",
            "answers": ["GO", "GOES", "GOING", "GONE"],
            "correct": "GOES",
            "explanation": "主語が She のとき、現在形の動詞には -s がつきます。"
        },
        {
            "question": "They _____ playing video games now.",
            "answers": ["IS", "ARE", "AM", "BE"],
            "correct": "ARE",
            "explanation": "They と一緒に使う be動詞は ARE です。"
        },
        {
            "question": "I _____ never been to London.",
            "answers": ["HAS", "HAVE", "HAD", "HAVING"],
            "correct": "HAVE",
            "explanation": "現在完了形では、I と一緒に HAVE を使います。"
        },
        {
            "question": "He _____ coffee every morning.",
            "answers": ["DRINK", "DRINKS", "DRANK", "DRINKING"],
            "correct": "DRINKS",
            "explanation": "主語が He のとき、現在形の動詞には -s がつきます。"
        },
        {
            "question": "We _____ watching TV when she arrived.",
            "answers": ["WAS", "IS", "WERE", "ARE"],
            "correct": "WERE",
            "explanation": "過去進行形では、We と一緒に WERE を使います。"
        }
    ],

    "vocabulary": [
        {
            "question": "What does BEAUTIFUL mean?",
            "answers": ["美しい", "危険な", "うるさい", "退屈な"],
            "correct": "美しい",
            "explanation": "BEAUTIFUL は「美しい」という意味です。"
        },
        {
            "question": "What does ANGRY mean?",
            "answers": ["疲れた", "怒っている", "お腹がすいた", "怖がっている"],
            "correct": "怒っている",
            "explanation": "ANGRY は「怒っている」という意味です。"
        },
        {
            "question": "What does BORROW mean?",
            "answers": ["買う", "貸す", "借りる", "失う"],
            "correct": "借りる",
            "explanation": "BORROW は「借りる」という意味です。"
        },
        {
            "question": "What does THROUGH mean?",
            "answers": ["上に", "〜を通って", "下に", "遠くに"],
            "correct": "〜を通って",
            "explanation": "THROUGH は「〜を通って」「〜を通り抜けて」という意味です。"
        },
        {
            "question": "What does IMPROVE mean?",
            "answers": ["悪化する", "忘れる", "改善する", "壊す"],
            "correct": "改善する",
            "explanation": "IMPROVE は「改善する」「上達する」という意味です。"
        }
    ]
}


def get_random_exercise(previous_type=None):

    available_types = [
        exercise_type
        for exercise_type in EXERCISES
        if exercise_type != previous_type
    ]

    selected_type = random.choice(available_types)
    question = random.choice(EXERCISES[selected_type]).copy()

    question["type"] = selected_type

    random.shuffle(question["answers"])

    return question
