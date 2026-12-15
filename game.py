
import random

from questions import EXERCISES


class GameSession:
    """
    Manages one complete Touhou English Quiz session.

    This module contains game logic only.
    It does not depend on Pygame or draw anything.
    """

    # Game configuration
    QUESTIONS_PER_GAME = 10
    QUESTION_TIME = 15.0

    BASE_POINTS = 10
    MAX_SPEED_BONUS = 5

    # Difficulty progression
    DIFFICULTY_PLAN = [
        "easy",
        "easy",
        "easy",
        "normal",
        "normal",
        "normal",
        "normal",
        "hard",
        "hard",
        "hard"
    ]

    # Combo thresholds and score multipliers
    COMBO_MULTIPLIERS = {
        0: 1,
        3: 2,
        5: 3,
        10: 5
    }

    def __init__(self):
        self.start()

    # --------------------------------------------------
    # START GAME
    # --------------------------------------------------

    def start(self):
        """Initialize a new game session."""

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

        self.question_pool = self._create_question_pool()

        self.current_exercise = None
        self.current_difficulty = None

        self._load_question()

    # --------------------------------------------------
    # QUESTION POOL
    # --------------------------------------------------

    def _create_question_pool(self):
        """
        Create a shuffled collection of questions
        following the difficulty progression.

        Each exercise can appear only once per game.
        """

        difficulty_groups = {
            "easy": [],
            "normal": [],
            "hard": []
        }

        # Organize questions by difficulty
        for exercise_type, exercises in EXERCISES.items():

            for exercise in exercises:

                question = exercise.copy()

                # Avoid modifying the original answer list
                question["answers"] = exercise["answers"].copy()

                question["type"] = exercise_type

                difficulty = question.get(
                    "difficulty",
                    "normal"
                ).lower()

                if difficulty not in difficulty_groups:
                    difficulty = "normal"

                difficulty_groups[difficulty].append(question)

        # Shuffle questions within each difficulty
        for group in difficulty_groups.values():
            random.shuffle(group)

        # Build the final 10-question sequence
        pool = []

        for difficulty in self.DIFFICULTY_PLAN:

            # Prefer the requested difficulty
            if difficulty_groups[difficulty]:

                question = difficulty_groups[difficulty].pop()

            else:
                # Fallback if that difficulty runs out
                available = [
                    question
                    for group in difficulty_groups.values()
                    for question in group
                ]

                if not available:
                    break

                question = random.choice(available)

                # Remove selected question from its group
                for group in difficulty_groups.values():
                    if question in group:
                        group.remove(question)
                        break

            # Shuffle answer choices
            random.shuffle(question["answers"])

            pool.append(question)

        return pool

    # --------------------------------------------------
    # LOAD QUESTION
    # --------------------------------------------------

    def _load_question(self):
        """Load the current question."""

        if self.question_index >= self.total_questions:

            self.current_exercise = None
            self.current_difficulty = None
            self.finished = True

            return

        self.current_exercise = self.question_pool[
            self.question_index
        ]

        self.question_number = self.question_index + 1

        self.current_difficulty = self.current_exercise.get(
            "difficulty",
            "normal"
        )

        self.time_remaining = self.QUESTION_TIME

        self.selected_answer = None
        self.answer_result = None
        self.timed_out = False

        self.last_points = 0
        self.last_speed_bonus = 0
        self.last_multiplier = 1

    # --------------------------------------------------
    # TIMER
    # --------------------------------------------------

    def update(self, delta_time):
        """Update the question timer."""

        if self.finished:
            return

        if self.answer_result is not None:
            return

        self.time_remaining -= delta_time

        if self.time_remaining <= 0:

            self.time_remaining = 0

            self.submit_answer(
                answer=None,
                timed_out=True
            )

    # --------------------------------------------------
    # SUBMIT ANSWER
    # --------------------------------------------------

    def submit_answer(self, answer, timed_out=False):
        """
        Register the player's answer.

        Returns True if the answer was accepted.
        Returns False if an answer was already registered.
        """

        if self.finished:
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

            self.best_streak = max(
                self.best_streak,
                self.streak
            )

            self._calculate_score()

        else:

            self.wrong_answers += 1

            self.streak = 0

            self.last_points = 0
            self.last_speed_bonus = 0
            self.last_multiplier = 1

        return True

    # --------------------------------------------------
    # SCORE AND COMBOS
    # --------------------------------------------------

    def get_multiplier(self):
        """Return the multiplier for the current combo."""

        multiplier = 1

        for threshold, value in sorted(
            self.COMBO_MULTIPLIERS.items()
        ):

            if self.streak >= threshold:
                multiplier = value

        return multiplier

    def _calculate_score(self):
        """Calculate points for a correct answer."""

        speed_ratio = (
            self.time_remaining / self.QUESTION_TIME
        )

        speed_bonus = int(
            speed_ratio * self.MAX_SPEED_BONUS
        )

        multiplier = self.get_multiplier()

        points = (
            self.BASE_POINTS + speed_bonus
        ) * multiplier

        self.last_speed_bonus = speed_bonus
        self.last_multiplier = multiplier
        self.last_points = points

        self.score += points

    # --------------------------------------------------
    # NEXT QUESTION
    # --------------------------------------------------

    def advance(self):
        """Move to the next question."""

        if self.finished:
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

    # --------------------------------------------------
    # GAME STATISTICS
    # --------------------------------------------------

    @property
    def total_questions(self):
        return min(
            self.QUESTIONS_PER_GAME,
            len(self.question_pool)
        )

    @property
    def accuracy(self):
        if self.answered_count == 0:
            return 0

        return (
            self.correct_answers / self.answered_count
        ) * 100

    @property
    def progress(self):
        if self.total_questions == 0:
            return 0

        return (
            self.answered_count / self.total_questions
        ) * 100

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

    # --------------------------------------------------
    # RESULTS
    # --------------------------------------------------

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
