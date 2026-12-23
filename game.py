import random

from questions import EXERCISES, READING_PASSAGES


class GameSession:
    """
    Manages one complete Touhou English Quiz session.
    Game logic only; no Pygame dependencies.
    """

    QUESTIONS_PER_GAME = 20
    QUESTION_TIME = 15.0

    BASE_POINTS = 10
    MAX_SPEED_BONUS = 5

    DIFFICULTY_PLAN = [
        "easy", "easy", "easy",
        "normal", "normal", "normal", "normal",
        "hard", "hard", "hard"
    ]

    COMBO_MULTIPLIERS = {
        0: 1,
        3: 2,
        5: 3,
        10: 5
    }

    def __init__(self):
        self.start()

    def start(self):
        """Initialize a new 20-question game session."""
        self.score = 0
        self.streak = 0
        self.best_streak = 0

        self.correct_answers = 0
        self.wrong_answers = 0
        self.answered_count = 0

        self.question_index = 0
        self.question_number = 1
        self.time_remaining = self.QUESTION_TIME

        self.selected_answer = None
        self.answer_result = None
        self.timed_out = False

        self.last_points = 0
        self.last_speed_bonus = 0
        self.last_multiplier = 1

        self.finished = False
        self.reading_intro = False
        # AQUÍ QUEDÓ BUENO: mobile browsers can emit a second input event for
        # the tap that
        # leaves the reading intro. Keep the first question answer-locked
        # briefly so that event can never select an answer.
        self.reading_input_lock = 0.0

        self.question_pool = self._create_question_pool()
        self.current_exercise = None
        self.current_difficulty = None

        self._load_question()

    def _create_question_pool(self):
        """Build 10 regular questions followed by all 10 reading questions."""
        difficulty_groups = {
            "easy": [],
            "normal": [],
            "hard": []
        }

        # Prepare the regular grammar and vocabulary questions.
        for exercise_type, exercises in EXERCISES.items():
            for exercise in exercises:
                question = exercise.copy()
                question["answers"] = exercise["answers"].copy()
                question["type"] = exercise_type

                difficulty = question.get("difficulty", "normal").lower()
                if difficulty not in difficulty_groups:
                    difficulty = "normal"

                difficulty_groups[difficulty].append(question)

        for group in difficulty_groups.values():
            random.shuffle(group)

        regular_questions = []

        for difficulty in self.DIFFICULTY_PLAN:
            if difficulty_groups[difficulty]:
                question = difficulty_groups[difficulty].pop()
            else:
                available = [
                    item
                    for group in difficulty_groups.values()
                    for item in group
                ]
                if not available:
                    break

                question = random.choice(available)
                for group in difficulty_groups.values():
                    if question in group:
                        group.remove(question)
                        break

            random.shuffle(question["answers"])
            regular_questions.append(question)

        # Append every reading passage in its declared order.
        reading_questions = []

        for passage in READING_PASSAGES:
            for exercise in passage["questions"]:
                question = exercise.copy()
                question["answers"] = exercise["answers"].copy()
                question["type"] = "reading"

                question["passage_id"] = passage["id"]
                question["passage_title"] = passage["title"]
                question["passage_text"] = passage["text"]
                question["passage_character"] = passage["character"]
                question["passage_image"] = passage.get("image")

                random.shuffle(question["answers"])
                reading_questions.append(question)

        pool = regular_questions + reading_questions

        if len(regular_questions) != 10:
            raise ValueError(
                f"Expected 10 regular questions, got {len(regular_questions)}."
            )

        if len(reading_questions) != 10:
            raise ValueError(
                f"Expected 10 reading questions, got {len(reading_questions)}."
            )

        return pool

    def _load_question(self):
        """Load the current question, or pause for a new reading passage."""
        if self.question_index >= self.total_questions:
            self.current_exercise = None
            self.current_difficulty = None
            self.reading_intro = False
            self.finished = True
            return

        previous_passage_id = None
        if self.current_exercise is not None:
            previous_passage_id = self.current_exercise.get("passage_id")

        self.current_exercise = self.question_pool[self.question_index]
        self.question_number = self.question_index + 1

        self.current_difficulty = self.current_exercise.get(
            "difficulty", "normal"
        )

        current_passage_id = self.current_exercise.get("passage_id")
        self.reading_intro = (
            current_passage_id is not None
            and current_passage_id != previous_passage_id
        )

        self._reset_question_state()

    def _reset_question_state(self):
        """Reset answer feedback and timer for the current question."""
        self.time_remaining = self.QUESTION_TIME
        self.selected_answer = None
        self.answer_result = None
        self.timed_out = False

        self.last_points = 0
        self.last_speed_bonus = 0
        self.last_multiplier = 1

    def continue_reading(self):
        """Leave the passage introduction and start its first question."""
        if not self.reading_intro or self.finished:
            return False

        self.reading_intro = False
        self.reading_input_lock = 0.6
        self._reset_question_state()
        return True

    def update(self, delta_time):
        """Update the question timer. It remains paused on reading intros."""
        if self.finished or self.reading_intro:
            return

        if self.reading_input_lock > 0:
            self.reading_input_lock = max(
                0.0, self.reading_input_lock - delta_time
            )

        if self.answer_result is not None:
            return

        self.time_remaining -= delta_time

        if self.time_remaining <= 0:
            self.time_remaining = 0
            self.submit_answer(answer=None, timed_out=True)

    def submit_answer(self, answer, timed_out=False):
        """
        Register the player's answer.
        Returns True if accepted, otherwise False.
        """
        if (
            self.finished
            or self.reading_intro
            or self.reading_input_lock > 0
        ):
            return False

        if self.answer_result is not None:
            return False

        self.selected_answer = answer
        self.timed_out = timed_out

        correct_answer = self.current_exercise["correct"]
        self.answer_result = (
            answer == correct_answer and not timed_out
        )

        self.answered_count += 1

        if self.answer_result:
            self.correct_answers += 1
            self.streak += 1
            self.best_streak = max(self.best_streak, self.streak)
            self._calculate_score()
        else:
            self.wrong_answers += 1
            self.streak = 0
            self.last_points = 0
            self.last_speed_bonus = 0
            self.last_multiplier = 1

        return True

    def get_multiplier(self):
        """Return the multiplier for the current combo."""
        multiplier = 1
        for threshold, value in sorted(self.COMBO_MULTIPLIERS.items()):
            if self.streak >= threshold:
                multiplier = value
        return multiplier

    def _calculate_score(self):
        """Calculate points for a correct answer."""
        speed_ratio = self.time_remaining / self.QUESTION_TIME
        speed_bonus = int(speed_ratio * self.MAX_SPEED_BONUS)
        multiplier = self.get_multiplier()

        points = (self.BASE_POINTS + speed_bonus) * multiplier

        self.last_speed_bonus = speed_bonus
        self.last_multiplier = multiplier
        self.last_points = points
        self.score += points

    def advance(self):
        """Move to the next question after the current answer."""
        if self.finished or self.reading_intro:
            return False

        if self.answer_result is None:
            return False

        self.question_index += 1

        if self.question_index >= self.total_questions:
            self.current_exercise = None
            self.current_difficulty = None
            self.finished = True
            return True

        self._load_question()
        return True

    @property
    def total_questions(self):
        return min(self.QUESTIONS_PER_GAME, len(self.question_pool))

    @property
    def accuracy(self):
        if self.answered_count == 0:
            return 0
        return (self.correct_answers / self.answered_count) * 100

    @property
    def progress(self):
        if self.total_questions == 0:
            return 0
        return (self.answered_count / self.total_questions) * 100

    @property
    def current_multiplier(self):
        return self.get_multiplier()

    @property
    def correct_answer(self):
        if self.current_exercise is None:
            return None
        return self.current_exercise["correct"]

    @property
    def question(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise["question"]

    @property
    def answers(self):
        if self.current_exercise is None:
            return []
        return self.current_exercise["answers"]

    @property
    def explanation(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise.get("explanation", "")

    @property
    def exercise_type(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise["type"]

    @property
    def passage_title(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise.get("passage_title", "")

    @property
    def passage_text(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise.get("passage_text", "")

    @property
    def passage_character(self):
        if self.current_exercise is None:
            return ""
        return self.current_exercise.get("passage_character", "")

    @property
    def passage_image(self):
        if self.current_exercise is None:
            return None
        return self.current_exercise.get("passage_image")

    @property
    def is_reading(self):
        return (
            self.current_exercise is not None
            and self.current_exercise.get("type") == "reading"
        )

    def get_results(self):
        """Return a summary of the completed game."""
        return {
            "score": self.score,
            "correct": self.correct_answers,
            "wrong": self.wrong_answers,
            "total": self.total_questions,
            "accuracy": self.accuracy,
            "best_streak": self.best_streak
        }
