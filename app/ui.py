from __future__ import annotations

import os
from dataclasses import replace
from time import sleep

from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.prompt import IntPrompt, Prompt
from rich.table import Table
from rich.text import Text

from app.config import DEFAULT_CONFIG
from app.engine import AdaptiveAssessmentEngine
from app.localization import Localization
from app.question_loader import load_questions
from app.reporting import save_assessment_report
from app.session import AssessmentSession
from app.task_repository import load_tasks_for_level


class AssessmentApp:
    def __init__(self) -> None:
        self.console = Console()
        self.config = DEFAULT_CONFIG

    def run(self) -> None:
        self.clear_screen()
        language = self.select_language()
        i18n = Localization(language)
        self.clear_screen()
        name = self.ask_name(i18n)
        questions = load_questions(language)
        engine = AdaptiveAssessmentEngine(questions, self.config)
        session = AssessmentSession(student_name=name, language=language, current_level=self.config.start_level)

        while not engine.should_stop(session):
            question = engine.next_question(session)
            if question is None:
                break
            self.render_question(session, question, i18n)
            answer = self.ask_question_answer(question, i18n)
            correct = engine.register_answer(session, question, answer)
            self.show_feedback(correct, i18n)

        session.mark_completed()
        estimated_level = engine.estimate_level(session)
        result = engine.build_result(session, i18n, load_tasks_for_level(estimated_level))
        report_path, csv_path = save_assessment_report(session, result)
        result = replace(result, report_path=report_path, report_csv_path=csv_path)
        self.render_result(result, i18n)

    def clear_screen(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    def select_language(self) -> str:
        banner = Panel(
            Align.center(Text("Adaptive Python Assessment", style="bold cyan"), vertical="middle"),
            title="Welcome",
            border_style="bright_blue",
            padding=(1, 4),
        )
        self.console.print(banner)
        table = Table.grid(expand=False)
        table.add_row("[bold]1[/bold]", "English")
        table.add_row("[bold]2[/bold]", "Русский")
        self.console.print(Align.center(table))
        choice = IntPrompt.ask("Select language / Выберите язык", choices=["1", "2"], default=1)
        return Localization.available_languages()[str(choice)]

    def ask_name(self, i18n: Localization) -> str:
        panel = Panel(
            Align.center(i18n.t("welcome.subtitle")),
            title=i18n.t("welcome.title"),
            border_style="magenta",
            padding=(1, 4),
        )
        self.console.print(panel)
        return Prompt.ask(i18n.t("welcome.ask_name")).strip() or i18n.t("welcome.default_name")

    def render_question(self, session: AssessmentSession, question, i18n: Localization) -> None:
        self.clear_screen()
        progress = i18n.t(
            "quiz.progress",
            answered=session.total_answered + 1,
            mistakes=session.total_incorrect,
            max_mistakes=self.config.max_mistakes,
            level=i18n.format_level_label(question.level),
        )
        body = Group(Text(progress, style="bold yellow"), Text(""), Text(question.prompt, style="bold white"))
        self.console.print(Panel(Align.center(body), title=i18n.t("quiz.title"), border_style="cyan", padding=(1, 3)))
        if question.options:
            options = Table.grid(padding=(0, 3))
            for idx, option in enumerate(question.options, start=1):
                options.add_row(f"[bold]{idx}[/bold]", option)
            self.console.print(Align.center(options))

    def ask_question_answer(self, question, i18n: Localization) -> str:
        if question.options:
            choices = [str(index) for index in range(1, len(question.options) + 1)]
            selected = IntPrompt.ask(i18n.t("quiz.answer_prompt"), choices=choices)
            return question.options[int(selected) - 1]
        return Prompt.ask(i18n.t("quiz.answer_prompt"))

    def show_feedback(self, correct: bool, i18n: Localization) -> None:
        if correct:
            panel = Panel(i18n.t("quiz.correct"), border_style="green")
        else:
            panel = Panel(i18n.t("quiz.incorrect"), border_style="red")
        self.console.print(Align.center(panel))
        sleep(self.config.pause_seconds)

    def render_result(self, result, i18n: Localization) -> None:
        self.clear_screen()
        summary = Table.grid(padding=(0, 1))
        summary.add_row(i18n.t("summary.name", name=result.student_name))
        summary.add_row(i18n.t("summary.language", language=Localization.language_label(result.language)))
        summary.add_row(i18n.t("summary.questions", count=result.questions_answered))
        summary.add_row(i18n.t("summary.correct", count=result.correct_answers))
        summary.add_row(i18n.t("summary.mistakes", count=result.mistakes))
        summary.add_row(i18n.t("summary.level", level=i18n.format_level_label(result.estimated_level)))
        summary.add_row(result.interpretation)
        self.console.print(Panel(Align.center(summary), title=i18n.t("result.title"), border_style="bright_green"))

        actions = Table.grid(padding=(0, 1))
        for action in result.next_actions:
            actions.add_row(f"• {action}")
        self.console.print(Panel(actions, title=i18n.t("result.next_steps"), border_style="blue"))

        task_table = Table(title=i18n.t("result.tasks_title"), header_style="bold magenta")
        task_table.add_column("#", justify="right")
        task_table.add_column(i18n.t("result.task_column.title"))
        task_table.add_column(i18n.t("result.task_column.description"))
        for index, task in enumerate(result.recommended_tasks, start=1):
            task_table.add_row(str(index), task.title, task.description)
        self.console.print(task_table)
        self.console.print(Panel(i18n.t("result.level_folder", level=result.estimated_level), border_style="yellow"))
        if result.report_path is not None:
            self.console.print(Panel(i18n.t("result.report_saved", path=str(result.report_path)), border_style="cyan"))
        if result.report_csv_path is not None:
            self.console.print(Panel(i18n.t("result.report_csv_saved", path=str(result.report_csv_path)), border_style="blue"))
